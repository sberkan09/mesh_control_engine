#!/usr/bin/env python3
"""One-command ship v1 (ROADMAP M4): build, cook, package and zip a shippable artifact.

    python3 scripts/ship.py diorama              # Artifact B -> dist/MCE-Diorama-<version>-<os>.zip
    python3 scripts/ship.py platformer           # Artifact A -> dist/Ember-Step-<version>-<os>.zip
    python3 scripts/ship.py all --version 0.1.0  # both
    python3 scripts/ship.py --project projects/MyGame   # a project from scripts/new_project.py
    python3 scripts/ship.py platformer --target android # dist/Ember-Step-<version>-android.apk (M-MOBILE,
                                                        # cmake/mobile/android_app.py; --aab, --smoke)
    python3 scripts/ship.py platformer --target ios     # dist/Ember-Step-<version>-ios-sim.zip; --preset ios-arm64
                                                        # signs an .ipa (cmake/mobile/ios_app.py; --smoke)
    python3 scripts/ship.py shop --target ios           # M-MONETIZE's shop demo (stock player + .mcstore), phones only
    python3 scripts/ship.py platformer --target android --store [--dry-run]   # ... then the Play internal track,
                                                        # or TestFlight for an .ipa (cmake/mobile/store.py)
    python3 scripts/ship.py --project projects/Undelivered --target android   # a project on phones too: the
                                                        # host build's <game>_cook cooks its pack
    python3 scripts/ship.py platformer --target web     # dist/Ember-Step-<version>-web.zip (M-WEB): index.html,
                                                        # the .js/.wasm and the pack, ready for itch.io;
                                                        # `mce serve <zip>` plays it (scripts/web/web_package.py;
                                                        # needs the Emscripten SDK: source emsdk_env.sh)
    python3 scripts/ship.py platformer --steam 480      # ... and dist/Ember-Step-steam/: the Steam depot for
                                                        # this OS (steam_api beside the executable) and the
                                                        # steamcmd build scripts (tools/mce_cli/mce_steam.py;
                                                        # --steam-library or STEAMWORKS_SDK; uploads nothing)

Phone builds take the app icon from <game>/ship/icon.png (1024x1024; cmake/mobile/app_icon.py), the name
under it per language from the app.name key of <game>/assets/loc/<locale>.csv (cmake/mobile/app_names.py)
and, on iOS, privacy-manifest additions from <game>/ship/PrivacyInfo.xcprivacy. Their store build number
(CFBundleVersion, versionCode) is --build-number, by default the commit count of HEAD.

What a zip holds (one folder, double-click the executable; macOS: <Name>.app, see
cmake/macos/macos_bundle.py):
    <Name>[.exe]        the sample executable, renamed (Windows: icon + VERSIONINFO resource)
    <module>            the game module next to it, when the artifact has one
    assets.mce          the cooked shipping pack (mce_cook --pack; CRC-verified once at mount)
    CREDITS.md          content attribution (CC0 Kenney packs)
    VERSION.txt         version, engine commit, build preset, file hashes, build ids
    README.txt          how to run it

Beside the zip, never inside it: <stem>-symbols.zip, the debug info of every shipped binary
(Linux: objcopy --only-keep-debug files under .build-id/, the shipped copies stripped; Windows:
the PDBs). A crash report from the field (mce/crash.h) resolves against it with
scripts/symbolicate.py <report> --symbols <unzipped symbols folder>.

The build uses the given CMake preset (default: the platform's release preset); the cook runs as
part of the build (mce_sample_pack in samples/CMakeLists.txt). Exit code 0 = zip written.
"""

import argparse
import datetime
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXE = ".exe" if os.name == "nt" else ""
MODULE_PREFIX, MODULE_SUFFIX = ("", ".dll") if os.name == "nt" else ("lib", ".so")
ENGINE_SUFFIX = ".dylib" if sys.platform == "darwin" else MODULE_SUFFIX  # SHARED, not MODULE
MACOS = sys.platform == "darwin"
sys.path.insert(0, os.path.join(ROOT, "cmake", "mobile"))
sys.path.insert(0, os.path.join(ROOT, "scripts", "web"))
sys.path.insert(0, os.path.join(ROOT, "tools", "mce_cli"))
import mce_steam  # Steam depots and steamcmd build scripts (M-STEAM step 5), shared with `mce ship --steam`
if MACOS:
    sys.path.insert(0, os.path.join(ROOT, "cmake", "macos"))
    import macos_bundle  # dSYMs, strip + ad-hoc signing, the .app bundle (Mac-owned)

ARTIFACTS = {
    "diorama": {
        "name": "MCE-Diorama",
        "title": "MCE Diorama (Artifact B)",
        "display_title": "MCE Diorama",  # what a player sees (the web page)
        "sample": "04_diorama",
        "target": "sample_04_diorama",
        "module": None,
        "controls": "Drag with the left mouse button (or use the arrow keys) to orbit, mouse wheel or Z/X to zoom,\n"
                    "Space toggles the slow automatic orbit, F toggles fog, Esc quits.",
    },
    "platformer": {
        "name": "Ember-Step",
        "title": "Ember Step (Artifact A)",
        "display_title": "Ember Step",
        "sample": "03_platformer",
        "target": "sample_03_platformer",
        "module": "platformer",
        "controls": "Arrows or A/D run, Space jumps, Esc pauses. Collect the coins and reach the flag.",
    },
    # M-MONETIZE's demo on the phones (samples/shop_demo/phone.cpp): the stock player with purchases and
    # ads on and the sample's .mcstore, so packaging stamps Play Billing and Google Mobile Ads into it.
    "shop": {
        "name": "Shop-Demo",
        "title": "MCE Shop Demo",
        "sample": "shop_demo",
        "target": "sample_shop_demo",
        "module": None,
        "phone_only": True,
        "controls": "No controls: launch it with a -monetize_test script (user guide 22.6).",
    },
}


def run(cmd):
    print("+ " + " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=ROOT, check=True)


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def default_preset():
    return "msvc-release" if os.name == "nt" else "macos-release" if MACOS else "linux-gcc-release"


def os_tag():
    return {"Windows": "win64", "Linux": "linux-x64", "Darwin": "macos"}.get(platform.system(), platform.system().lower())


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def sample_outputs(key, args):
    """A sample artifact: its target, module and cooked pack under build/<preset>/samples/<sample>."""
    art = dict(ARTIFACTS[key])
    sample_dir = os.path.join(ROOT, "build", args.preset, "samples", art["sample"])
    art["targets"] = [art["target"]] + ([art["module"]] if art["module"] and os.name != "nt" else [])
    art["exe"] = os.path.join(sample_dir, art["target"] + EXE)
    art["pack"] = os.path.join(sample_dir, "project", "assets.mce")
    art["module_file"] = os.path.join(sample_dir, MODULE_PREFIX + art["module"] + MODULE_SUFFIX) if art["module"] else None
    art["credits"] = os.path.join(ROOT, "samples", art["sample"], "CREDITS.md")
    art["source"] = os.path.join(ROOT, "samples", art["sample"])
    art["android_lib"] = os.path.join(sample_dir, "lib" + art["target"] + ".so")
    art["ios_app"] = os.path.join(sample_dir, art["target"] + ".app")
    art["autoplay"] = bool(art["module"])
    ship_dir = os.path.join(ROOT, "samples", art["sample"], "ship")
    art["icon"] = os.path.join(ship_dir, "icon.png")
    art["privacy"] = os.path.join(ship_dir, "PrivacyInfo.xcprivacy")
    art["loc_dir"] = os.path.join(ROOT, "samples", art["sample"], "assets", "loc")
    return art


def project_outputs(project, args):
    """A project made from the template (mce_add_project): <game> host, <game>_game module, the pack."""
    proj_dir = os.path.abspath(project)
    files = [f for f in os.listdir(proj_dir) if f.endswith(".mceproj")] if os.path.isdir(proj_dir) else []
    if len(files) != 1:
        sys.exit(f"ship: {project} is not a project directory (expected one <name>.mceproj)")
    with open(os.path.join(proj_dir, files[0]), encoding="utf-8") as f:
        meta = json.load(f)
    script_project = not meta.get("games")  # Luau scripts and data (mce new --template script): the stock player, no module
    if script_project:
        # The game id mce_add_script_project gives it: MyGame -> my_game.
        game = re.sub(r"[^A-Za-z0-9]+", "_", re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", meta["name"])).lower()
    else:
        game = meta["games"][0]
    rel = os.path.relpath(proj_dir, ROOT)
    if rel.startswith(".."):
        sys.exit("ship: --project must be inside the engine checkout (projects/<name>)")
    out_dir = os.path.join(ROOT, "build", args.preset, rel)
    title = meta.get("title") or meta["name"]
    credits = os.path.join(proj_dir, "CREDITS.md")
    return {
        "name": re.sub(r"[^A-Za-z0-9_.-]+", "-", title).strip("-") or meta["name"],
        "title": title,
        "source": proj_dir,
        "target": game,
        # --target android/ios: the project's cook runs on the host (a script project cooks with mce_cook)
        "host_targets": [] if script_project else [game + "_cook"],
        "android_lib": os.path.join(out_dir, "lib" + game + ".so"),
        "ios_app": os.path.join(out_dir, game + ".app"),
        "targets": [game] + ([game + "_game"] if os.name != "nt" and not script_project else []),
        "exe": os.path.join(out_dir, game + EXE),
        "pack": os.path.join(out_dir, "project", "assets.mce"),
        "module": None if script_project else game,
        "module_file": None if script_project else os.path.join(out_dir, MODULE_PREFIX + game + MODULE_SUFFIX),
        "credits": credits if os.path.isfile(credits) else None,
        "controls": "Esc pauses, ` or F1 opens the developer console.",
        "autoplay": False,
        "icon": os.path.join(proj_dir, "ship", "icon.png"),
        "privacy": os.path.join(proj_dir, "ship", "PrivacyInfo.xcprivacy"),
        "loc_dir": os.path.join(proj_dir, "assets", "loc"),
    }


def cap_define(args):
    """The cmake cache entry that makes the build's pack cook cap PNG/JPG textures (mce_cook --max-texture-size);
    always passed, empty for no limit, so a cap from an earlier ship does not stick in the build tree."""
    return "-DMCE_COOK_MAX_TEXTURE_SIZE=" + (str(args.max_texture_size) if args.max_texture_size else "")


def textures_define(args):
    """The cmake cache entry for the pack's texture storage (mce_cook --textures; M-CONTENT 1b): desktop rgba8 or bc,
    phones always astc, the web rgba8. Always passed, so a value from an earlier ship does not stick in the build tree."""
    mode = {"android": "astc", "ios": "astc", "web": "rgba8"}.get(args.target) or args.textures or "rgba8"
    return "-DMCE_COOK_TEXTURES=" + mode


def build_mobile(art, args, env=None):
    """A cross build (phones, the web): the host's mce_cook (and a project's <game>_cook) first, they
    cook the packs; then the game on the cross preset."""
    run(["cmake", "--preset", args.host_preset])
    run(["cmake", "--build", "--preset", args.host_preset, "--target", "mce_cook", *art.get("host_targets", [])])
    host_dir = os.path.join(ROOT, "build", args.host_preset)
    cook = os.path.join(host_dir, "tools", "cook", "mce_cook" + EXE)
    configure = ["cmake", "--preset", args.preset, f"-DMCE_HOST_COOK={cook}", f"-DMCE_HOST_BUILD_DIR={host_dir}", cap_define(args), textures_define(args),
                 # The phone presets add no projects: a project brings in just itself (a sample clears it).
                 f"-DMCE_ONLY_PROJECT={os.path.abspath(args.project) if args.project else ''}"]
    print("+ " + " ".join(configure), flush=True)
    subprocess.run(configure, cwd=ROOT, env=env, check=True)
    run(["cmake", "--build", "--preset", args.preset, "--target", art["target"]])


def ship_android(art, args):
    """The APK: the game's library from the android preset, then Gradle."""
    import android_app
    if not args.no_build:
        build_mobile(art, args, dict(os.environ, ANDROID_NDK_HOME=android_app.ndk_root()))
    apk = android_app.package(art, args, ROOT)
    if args.store:
        import store
        store.android(apk[:-len(".apk")] + ".aab", android_app.app_id(art["name"]), args.build_number, args.dry_run)
    return apk


def ship_ios(art, args):
    """The signed app bundle: zipped for the Simulator, an .ipa for devices."""
    import ios_app
    if not MACOS:
        sys.exit("ship: --target ios builds on a Mac (Xcode)")
    if not args.no_build:
        build_mobile(art, args)
    out = ios_app.package(art, args, ROOT)
    if args.store:
        import store
        store.ios(out, args.dry_run)
    return out


def ship_web(art, args):
    """The browser build (ADR-0039): the web preset, then the shell page and the itch.io zip."""
    import web_package
    if not args.no_build:
        if not os.environ.get("EMSDK"):
            sys.exit("ship: --target web needs the Emscripten SDK in the environment: source <emsdk>/emsdk_env.sh")
        build_mobile(art, args)
    commit = git("rev-parse", "HEAD") or "unknown"
    dirty = bool(git("status", "--porcelain", "--untracked-files=no"))
    zip_path, stage = web_package.package(art, args, commit, dirty)
    if args.smoke:
        # Headless Chromium on the staged folder (WebGPU on SwiftShader): the page loads, fetches its
        # pack, runs and draws.
        cmd = ["node", os.path.join(ROOT, "scripts", "web", "browser_smoke.cjs"), stage, "index",
               os.path.join(args.out, art["name"] + "-web-smoke.png"), "3000"]
        if args.smoke_ticks:  # a player-based game: N ticks drawn, the hash checked against a headless run
            cmd += ["--ticks", str(args.smoke_ticks)]
        env = dict(os.environ)
        if "NODE_PATH" not in env and shutil.which("npm"):  # Playwright installed with npm -g
            env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        print("+ " + " ".join(cmd), flush=True)
        if subprocess.run(cmd, cwd=ROOT, env=env).returncode != 0:
            sys.exit("ship: the web smoke run failed")
        print("ship: smoke run OK")
    return zip_path


def ship(art, args):
    if args.target == "web":
        return ship_web(art, args)
    if args.target == "android":
        return ship_android(art, args)
    if args.target == "ios":
        return ship_ios(art, args)
    build_dir = os.path.join(ROOT, "build", args.preset)
    if not args.no_build:
        run(["cmake", "--preset", args.preset, cap_define(args), textures_define(args)])
        run(["cmake", "--build", "--preset", args.preset, "--target", *art["targets"]])

    exe = art["exe"]
    pack = art["pack"]
    module = art["module_file"]
    if module and not os.path.isfile(module) and os.name == "nt":
        module = None  # no game modules on Windows until the export ledger: the game is linked in
    for p in [exe, pack] + ([module] if module else []):
        if not os.path.isfile(p):
            sys.exit(f"ship: missing build output {p} (build the '{args.preset}' preset first)")

    stem = f"{art['name']}-{args.version}-{os_tag()}"
    stage = os.path.join(args.out, stem)
    shutil.rmtree(stage, ignore_errors=True)
    os.makedirs(stage)
    files = {art["name"] + EXE: exe, "assets.mce": pack}
    if art["credits"]:
        files["CREDITS.md"] = art["credits"]
    if module:
        files[os.path.basename(module)] = module
    # The engine umbrella shared library, when the build has one (game-module platforms).
    engine = os.path.join(build_dir, "src", "module", MODULE_PREFIX + "mce_engine" + ENGINE_SUFFIX)
    if module and os.path.isfile(engine):
        files[os.path.basename(engine)] = engine
    for name, src in files.items():
        shutil.copy2(src, os.path.join(stage, name))
    binaries = [art["name"] + EXE] + [n for n in files if n.endswith((MODULE_SUFFIX, ENGINE_SUFFIX))]
    symbols = os.path.join(args.out, stem + "-symbols")
    shutil.rmtree(symbols, ignore_errors=True)
    build_ids = {}
    if MACOS:
        for name in binaries:
            bid = macos_bundle.macho_uuid(os.path.join(stage, name))
            if bid:
                build_ids[name] = bid
        macos_bundle.archive_and_strip(stage, binaries, symbols, args.keep_symbols)
    elif os.name != "nt":
        os.chmod(os.path.join(stage, art["name"] + EXE), 0o755)
        for name in binaries:
            bid = elf_build_id(os.path.join(stage, name))
            if bid:
                build_ids[name] = bid
        if not args.keep_symbols:
            archive_symbols_elf(stage, binaries, build_ids, symbols)
            strip = shutil.which("strip")
            if strip:
                for name in binaries:
                    subprocess.run([strip, "--strip-unneeded", os.path.join(stage, name)], check=True)
    else:
        archive_symbols_pdb(files, binaries, symbols)
    check_self_contained(stage)

    commit = git("rev-parse", "HEAD") or "unknown"
    dirty = bool(git("status", "--porcelain", "--untracked-files=no"))
    with open(os.path.join(stage, "README.txt"), "w", newline="\n") as f:
        f.write(f"{art['title']} {args.version}\nBuilt with Mesh Control Engine.\n\n")
        if MACOS:
            f.write(macos_bundle.readme_run_line(art))
        else:
            f.write(f"Run: double-click {art['name'] + EXE} (it needs an OpenGL 4.5 driver).\n")
        f.write(f"Controls: {art['controls']}\n\n")
        f.write("Keep every file of this folder together: the executable loads assets.mce and its libraries from here.\n")
        if art["credits"]:
            f.write("Content credits: CREDITS.md.\n")
    hashes = {name: sha256(os.path.join(stage, name)) for name in sorted(os.listdir(stage))}
    with open(os.path.join(stage, "VERSION.txt"), "w", newline="\n") as f:
        f.write(f"version {args.version}\nengine_commit {commit}{' (dirty)' if dirty else ''}\n")
        f.write(f"preset {args.preset}\nplatform {os_tag()}\nbuilt {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}\n")
        for name, h in hashes.items():
            f.write(f"sha256 {h}  {name}\n")
        for name, bid in sorted(build_ids.items()):
            f.write(f"build_id {bid}  {name}\n")

    if MACOS:
        art = dict(art, exe_staged=macos_bundle.make_app(stage, art, args.version))

    zip_path = os.path.join(args.out, stem + ".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for root, dirs, names in os.walk(stage):
            dirs.sort()
            for name in sorted(names + [d for d in dirs if os.path.islink(os.path.join(root, d))]):
                full = os.path.join(root, name)
                arc = f"{stem}/{os.path.relpath(full, stage)}"
                if os.path.islink(full):  # bundle symlinks stay links (unzip / Finder restore them)
                    info = zipfile.ZipInfo(arc)
                    info.external_attr = (0o120777 << 16)
                    z.writestr(info, os.readlink(full))
                    continue
                info = zipfile.ZipInfo.from_file(full, arcname=arc)
                info.compress_type = zipfile.ZIP_DEFLATED
                with open(full, "rb") as src:
                    z.writestr(info, src.read())
    size = os.path.getsize(zip_path)
    print(f"ship: {zip_path} ({size / 1024:.0f} KiB, sha256 {sha256(zip_path)[:16]}...)")
    if os.path.isdir(symbols):
        sym_zip = symbols + ".zip"
        with zipfile.ZipFile(sym_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for root, _, names in os.walk(symbols):
                for name in sorted(names):
                    full = os.path.join(root, name)
                    z.write(full, arcname=os.path.join(stem + "-symbols", os.path.relpath(full, symbols)))
        print(f"ship: {sym_zip} (symbols, keep it; never ship it)")
    if args.smoke:
        smoke(stage, art, args)
    if args.steam:
        mce_steam.make_depot(stage, os.path.join(args.out, art["name"] + "-steam"), args.steam, os_tag(),
                             mce_steam.find_library(os_tag(), args.steam_library), args.version, art["title"],
                             args.steam_depot, args.steam_branch)
    return zip_path


def elf_build_id(path):
    """The GNU build id of an ELF file (readelf -n), or None."""
    readelf = shutil.which("readelf")
    if not readelf:
        return None
    out = subprocess.run([readelf, "-n", path], capture_output=True, text=True).stdout
    m = re.search(r"Build ID: ([0-9a-f]+)", out)
    return m.group(1) if m else None


def archive_symbols_elf(stage, binaries, build_ids, symbols):
    """Linux: the debug info of each shipped binary, as .build-id/ab/cdef....debug (gdb's layout)."""
    objcopy = shutil.which("objcopy")
    if not objcopy:
        print("ship: objcopy not found, no symbol archive", flush=True)
        return
    for name in binaries:
        bid = build_ids.get(name)
        if not bid:
            print(f"ship: {name} has no build id, its symbols are not archived", flush=True)
            continue
        dest = os.path.join(symbols, ".build-id", bid[:2], bid[2:] + ".debug")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        subprocess.run([objcopy, "--only-keep-debug", os.path.join(stage, name), dest], check=True)
    with open(os.path.join(symbols, "INDEX.txt"), "w", newline="\n") as f:
        for name, bid in sorted(build_ids.items()):
            f.write(f"{bid}  {name}\n")


def archive_symbols_pdb(files, binaries, symbols):
    """Windows: the PDB next to each shipped binary's build output, renamed with it."""
    for name in binaries:
        pdb = os.path.splitext(files.get(name, ""))[0] + ".pdb"
        if os.path.isfile(pdb):
            os.makedirs(symbols, exist_ok=True)
            shutil.copy2(pdb, os.path.join(symbols, os.path.basename(pdb)))


def check_self_contained(stage):
    """Linux: every non-system library a shipped binary needs must resolve inside the folder."""
    if platform.system() != "Linux" or not shutil.which("ldd"):
        return
    system = ("/lib/", "/lib64/", "/usr/lib/", "/usr/lib64/")
    for name in sorted(os.listdir(stage)):
        path = os.path.join(stage, name)
        with open(path, "rb") as f:
            if f.read(4) != b"\x7fELF":
                continue
        out = subprocess.run(["ldd", path], capture_output=True, text=True).stdout
        for line in out.splitlines():
            if "=>" not in line:
                continue
            lib, _, where = line.partition("=>")
            where = where.strip().split(" (")[0]
            if where == "not found":
                sys.exit(f"ship: {name} needs {lib.strip()}, which is not in the folder")
            if not where.startswith(system) and os.path.dirname(os.path.realpath(where)) != os.path.realpath(stage):
                sys.exit(f"ship: {name} loads {lib.strip()} from {where}, outside the shipped folder")


def smoke(stage, art, args):
    """Runs the staged artifact from a copy outside the build tree: proves it finds its own pack."""
    exe = art.get("exe_staged") or os.path.join(stage, art["name"] + EXE)
    cmd = [exe, "-frames", "60", "-r.vsync", "0", "-platform.error_box", "0"]
    if art["autoplay"]:
        cmd += ["-autoplay", "1"]
    if args.smoke_headless:
        cmd = [exe, "-headless", "1", "-ticks", "300"]
    print("+ " + " ".join(cmd), flush=True)
    out = subprocess.run(cmd, cwd=stage, capture_output=True, text=True, timeout=300)
    sys.stdout.write(out.stdout)
    if out.returncode != 0:
        sys.stderr.write(out.stderr)
        sys.exit(f"ship: smoke run failed with exit code {out.returncode}")
    mounted = [l for l in out.stderr.splitlines() + out.stdout.splitlines() if "mounted" in l or "SFX pack" in l]
    if any("project" + os.sep + "assets.mce" in l for l in mounted):
        sys.exit("ship: the staged build mounted the build tree's pack, not its own")
    print("ship: smoke run OK")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("artifact", nargs="?", choices=[*ARTIFACTS, "all"])
    ap.add_argument("--project", help="ship a project directory made by scripts/new_project.py instead")
    ap.add_argument("--target", choices=["desktop", "android", "ios", "web"], default="desktop",
                    help="android: an APK for arm64 phones (M-MOBILE; needs the Android SDK/NDK and JDK 17); "
                         "ios: an app for the Simulator, or with --preset ios-arm64 a signed .ipa (needs Xcode); "
                         "web: a page for browsers with WebGPU, zipped for itch.io (M-WEB; needs the Emscripten SDK)")
    ap.add_argument("--preset", default=None,
                    help="default: the platform's release preset (android: android-arm64-release, ios: ios-sim-arm64, "
                         "web: web-release)")
    ap.add_argument("--host-preset", default=default_preset(), help="--target android/ios/web: the host build whose mce_cook cooks the pack")
    ap.add_argument("--max-texture-size", type=int, default=0, metavar="N",
                    help="cap PNG/JPG textures in the pack at N pixels on the longest side (a power of two, 1..16384; a "
                         "sidecar's smaller max_size wins) so the ship is smaller; default: no limit")
    ap.add_argument("--textures", choices=["rgba8", "bc"], default=None,
                    help="desktop: texture storage of the pack: rgba8 (default) or bc (BC7/BC5/BC4/BC1 blocks, about a "
                         "quarter of the size; needs a GPU with BC textures). android/ios always cook astc and web "
                         "stays rgba8, so they refuse bc")
    ap.add_argument("--aab", action="store_true", help="--target android: also build the Play Store bundle (.aab)")
    ap.add_argument("--version", default=None, help="default: <engine version>+<short commit> (the engine's CMake project VERSION)")
    ap.add_argument("--build-number", type=int, default=None,
                    help="android/ios: the store build number (versionCode, CFBundleVersion); default: the commit count of HEAD")
    ap.add_argument("--store", action="store_true",
                    help="android/ios: upload after packaging (Play internal track / TestFlight; credentials from the "
                         "environment, see cmake/mobile/store.py)")
    ap.add_argument("--dry-run", action="store_true", help="with --store: validate the package, upload nothing")
    ap.add_argument("--out", default=os.path.join(ROOT, "dist"))
    ap.add_argument("--no-build", action="store_true", help="package the existing build outputs")
    ap.add_argument("--keep-symbols", action="store_true", help="do not strip (Linux)")
    ap.add_argument("--smoke", action="store_true", help="run the staged executable once after packaging "
                                                       "(web: in headless Chromium, needs Playwright)")
    ap.add_argument("--smoke-headless", action="store_true", help="with --smoke: headless run (no display needed)")
    ap.add_argument("--smoke-ticks", type=int, default=0,
                    help="web, with --smoke: run a project (mce_player) N ticks in the browser and check its state hash "
                         "against a headless browser run")
    ap.add_argument("--steam", type=int, metavar="APP_ID", default=0,
                    help="desktop: also lay out the Steam depot for this OS and the steamcmd build scripts in "
                         "<out>/<Name>-steam (M-STEAM; nothing is uploaded)")
    ap.add_argument("--steam-depot", type=int, default=0,
                    help="with --steam: this OS's depot id (default: app + 1 Windows, + 2 Linux, + 3 macOS)")
    ap.add_argument("--steam-library", help="with --steam: the steam_api to ship (default: from STEAMWORKS_SDK)")
    ap.add_argument("--steam-branch", default="", help="with --steam: the branch the build is set live on (default: none)")
    args = ap.parse_args()
    if args.max_texture_size and not (1 <= args.max_texture_size <= 16384 and args.max_texture_size & (args.max_texture_size - 1) == 0):
        ap.error("--max-texture-size must be a power of two from 1 to 16384 (for example 1024)")
    if args.max_texture_size < 0:
        ap.error("--max-texture-size must be a power of two from 1 to 16384 (for example 1024)")
    if args.textures == "bc" and args.target != "desktop":
        ap.error({"android": "--textures bc is for desktop packs: android ships astc textures (phones have no BC)",
                  "ios": "--textures bc is for desktop packs: ios ships astc textures (phones have no BC)",
                  "web": "--textures bc is for desktop packs: a web pack serves every browser, phones included, so it "
                         "stays rgba8"}[args.target])
    if args.steam and args.target != "desktop":
        ap.error("--steam ships the desktop build (--target desktop)")
    if (args.steam_depot or args.steam_library or args.steam_branch) and not args.steam:
        ap.error("--steam-depot, --steam-library and --steam-branch go with --steam <app id>")
    if args.preset is None:
        args.preset = {"android": "android-arm64-release", "ios": "ios-sim-arm64",
                       "web": "web-release"}.get(args.target, default_preset())
    if (args.store or args.dry_run) and args.target == "desktop":
        ap.error("--store and --dry-run apply to --target android/ios")
    if args.dry_run and not args.store:
        ap.error("--dry-run goes with --store")
    if args.store and args.target == "android":
        args.aab = True
    if args.build_number is None:
        count = git("rev-list", "--count", "HEAD")
        args.build_number = max(1, int(count)) if count.isdigit() else 1
    if args.version is None:
        base = "0.0.0"
        with open(os.path.join(ROOT, "CMakeLists.txt")) as f:
            for line in f:
                line = line.strip()
                if line.startswith("VERSION "):
                    base = line.split()[1]
                    break
        short = git("rev-parse", "--short=8", "HEAD")
        args.version = f"{base}+{short}" if short else base
    args.out = os.path.abspath(args.out)
    os.makedirs(args.out, exist_ok=True)
    if args.project:
        ship(project_outputs(args.project, args), args)
        return
    if not args.artifact:
        ap.error("name an artifact or pass --project <dir>")
    if args.target == "desktop" and ARTIFACTS.get(args.artifact, {}).get("phone_only"):
        ap.error(f"{args.artifact} ships to the phones only (--target android or ios)")
    keys = [k for k in ARTIFACTS if args.target != "desktop" or not ARTIFACTS[k].get("phone_only")]
    for key in (keys if args.artifact == "all" else [args.artifact]):
        ship(sample_outputs(key, args), args)


if __name__ == "__main__":
    main()
