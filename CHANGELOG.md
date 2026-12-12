# Changelog

Engine versions and what each one added. How and when the version moves: [docs/VERSIONING.md](docs/VERSIONING.md).
Every PR that changes what a user of the engine sees adds a fragment file `changelog.d/<ticket>.md` instead of editing
this file ([changelog.d/README.md](changelog.d/README.md)); `scripts/changelog.py` appends the fragments under **Unreleased**
when a version is cut.

## Unreleased

## 0.10.0 (2026-12-12)

- Procedural levels, M-PROCGEN step 5 (SBA-175): `projects/Dungeon`, a script-only top-down crawl over seeded levels (rooms,
  caves, walk) with an autopilot that follows the new `ProcLevel.path_markers`, and a `.mctest` per generator that clears ten
  seeds. Luau gets `mce.teleport2d(e, position)`: writing `LocalTransform.position` never moved a 2D body (the physics step
  writes it back), so scripts could not respawn one; EmberScript's respawn now works. M-PROCGEN is done.
- Captures without a display, M-WORKFLOW step 4 (SBA-183, #380): `-capture`, `-capture_tick` and `-capture_ticks` on a machine with
  no display switch the player to the offscreen driver and software GL by themselves (one line says so; an explicit
  `-platform.video_driver` is kept), the player logs its save folder at start, and user guide 16.8 and 2.5 give the container
  screenshot recipe, what `-frames` vs `-capture_tick` capture and the save folder per OS with `XDG_DATA_HOME` and `-save_dir`.
- Windowed arena sample, M-NET3 step 5 (SBA-127): `samples/net_arena` is a 2–4 player top-down arena built from
  scene data (`NetReplicated` walls and pads, a server-made `NetOwner` player with `Replicated` health fields), with a
  predicted local player, interpolated others, lag-compensated shots and quick play through `mce_relay`. It runs
  windowed (local play against bots, `-serve` plus `-connect` per player) and headless; the headless match hashes the
  same across runs and Debug/Release in `local_ci.sh`. User guide 20.11.
- Procedural levels, M-PROCGEN step 3 (SBA-173): a `ProcLevel` component builds a seeded level in the game (merged wall
  colliders, floor, Start/Exit markers) and rebuilds it when the seed changes or `reroll` is set, also from Luau; user guide 28.5.
- Procedural levels, M-PROCGEN step 4 (SBA-174): MCP `procgen_run` shows a seeded level as text (and checks a run of seeds, or
  bakes it into a `.mctilemap`), a `.mctest` can assert `{"reachable": {kind, width, height, seed, count}}`, and user guide
  chapter 28 explains both.
- Mutation tests for the chunk readers, M-FUZZ step 1 (SBA-185): `tests/fuzz` has a deterministic byte mutator and
  runs the asset module's 19 chunk readers over 22,000 mutated payloads of every chunk the samples cook
  (`ctest -R test_fuzz`); none crashes, hangs or asserts. `docs/milestones/M-FUZZ.md` lists every parser of
  untrusted bytes and what covers it.
- Walked views and more decoders, M-FUZZ step 2 (SBA-186): `test_fuzz` follows every offset and range a consumer
  follows over what the 19 readers accept (so the ASan stage sees an out-of-bounds read), and covers the sprite
  sheet, string table, input map, store, remote config and game services catalogs, UI theme and document (with
  `build_document`) and the nav mesh header check: 48,000 mutants over 25 chunk types. It found that
  `NavMesh3D::load` crashes on a bake with damaged layer bytes; the fix follows in step 2b.
- Docs checks in the guide, M-DOCCHECK step 4 (SBA-179): user guide 1.8 describes what the walls stage checks in the
  documents and where the accepted misses live. M-DOCCHECK is done.
- Cook errors name the fix, M-WORKFLOW step 3 (SBA-182, #379): the error for a file without a sidecar says
  `cook_run {"adopt": true}` or `mce cook <project> --adopt`; `cook_run` takes `paths` (cook only those assets and what
  they depend on, into `cooked/`, never the pack) and `skip_errors` (returns `failed_files`); `mce_cook` has `--only`
  and `--skip-errors`; `mce play` and `mce headless` warn when the pack is older than `assets/`; an unknown component or
  field says to rebuild the module and restart the MCP server. User guide 5.4, 14, 16 and 17.
- Several agents on one scene, M-WORKFLOW step 2 (SBA-181, #378): `scene_open` always re-reads the file and
  replaces a copy `scene_switch` parked; a `scene_save` that cannot merge a teammate's save is refused naming
  the entities on disk it lacks, and `overwrite: true` saves anyway; `entity_delete` reports the entity
  references that become null (`nulled_links`: entity, component, field).
- Tested-sample check, M-DOCCHECK step 3 (SBA-178): `check_docs.py` also fails for a `samples/` or `projects/`
  directory that no test runs. Every one has a test today except `samples/common` (shared headers).
- Flag check, M-DOCCHECK step 2 (SBA-177): `check_docs.py` also fails for a `-flag` after `mce_player` in a
  document that no source declares as a console variable. Every documented flag passes today.
- Docs checks, M-DOCCHECK step 1 (SBA-176): the walls stage runs `scripts/ci/check_docs.py`, which fails for a
  relative link or `#anchor` in a document that points nowhere and for an `#include` line of an `mce/` header that names no
  header (`scripts/ci/docs.allow` lists the four accepted sketches). The guide index's broken platform-notes link
  is fixed.
- Spine and DragonBones import, M-ANIM2D (SBA-146): `mce import spine <file.json>` and `mce import dragonbones <file>`
  convert Spine 3.8/4.x JSON and DragonBones 5.x JSON rigs into a `.mcskel2d` (bones, slots, region and weighted mesh
  attachments, rotate / translate / scale / color / attachment / deform keys with bezier curves, events, IK with keyed
  mix). Path, transform and physics constraints, shear, other skins and the like are dropped with a warning
  (`--strict` fails on one); only the open JSON is read and no Spine runtime code is used. User guide 7.13.
- Accessibility checks on themed UI documents, M-UI-DATA2 step 3 (SBA-155): `project_check` judges the Text,
  Button and Toggle labels of a `.mcui` document with the kind's default look and its theme applied (before,
  themed colors were skipped and unstated sizes unseen), and names the widget by its path. User guide 24.5.
- Wave function collapse, M-PROCGEN step 2 (SBA-172): `kit::procgen::generate_wfc` fills a grid with tiles from adjacency rules written by hand or learned from an example map, with pinned cells, weights and bounded restarts.
- Procedural levels, M-PROCGEN step 1 (SBA-171): `mce/kit/procgen.h` makes a connected level from a seed, deterministically: BSP rooms, cellular caves, a drunkard's walk and thresholded noise, each with a start and a farthest exit.
- Planned: M-PROCGEN (SBA-171 … SBA-175), deterministic procedural levels as data (docs/milestones/M-PROCGEN.md).
- Luau recipes (a countdown, a state machine, spawning, physics events), user guide 27.9; M-SCRIPT is done.
- Script games for agents, M-SCRIPT step 6b (SBA-152): the `start_game` prompt offers a script-only game, `docs_search`
  finds chapter 27, `script_check` takes `assets/scripts/x.luau` as well as `scripts/x.luau`, and the guide lists the
  gotchas a blind agent hit (27.8).
- A platformer in Luau, M-SCRIPT step 6a (SBA-152): `projects/EmberScript` is a side-view game of scripts and
  data (player controller, enemy state machine, goal) with `.mctest` scenarios, and `ScriptVars` gives a
  script-only game 16 saved numbers per entity to remember things in. User guide 27.8.
- 2D skeleton demo and gates, M-ANIM2D step 6 (SBA-145): `samples/skel2d_demo` is a cut-out courier with no code: a
  15-bone `.mcskel2d` on one generated atlas, idle, walk and jump clips under a `.mcanim` graph that a timeline
  drives, a weighted cape mesh with deform keys, a face attachment swap, IK legs that keep the feet on `IKTarget2D`
  entities, and a lantern on a hand bone. It plays headless twice for the same hash (`ctest -R skel2d_demo`) and
  `test_kit` checks its poses. The six 2D skeleton components leave `scripts/ci/sample_coverage.allow`. User
  guide 7.13.
- Systems tour sample, M-COVER step 4 (SBA-160): `samples/systems_tour` shows `NetReplicated`, `NetOwner`, `Dialogue`
  and `DialogueInput` on one NPC with a compiled story and runs the conversation to its end
  (`ctest -R sample_systems_tour`). The sample coverage list now holds only `Blackboard` and `SceneChunkStatus`.
  M-COVER is done.
- Behavior tree MCP tools, the squad demo and the gates, M-AI step 6 (SBA-133): `bt_create`, `bt_add_node` and
  `bt_set` write a `.mcbt` the cook checks before anything is written, and `bt_trace` plays a saved scene
  headless and reports one brain's running path and blackboard over time and when each node started.
  `samples/ai_demo` gains `scenes/yard_squad.mcscene`: two guards investigate a thrown stone, take turns
  attacking through one attack token and fall back when hurt. A 500-brain tick stays within 2 ms in optimized
  builds. User guide 13.8 and 14. M-AI is done.
- A game with no C++, M-SCRIPT step 5 (SBA-151): `mce new MyGame --template script` makes a project of Luau
  scripts and data with no `CMakeLists.txt`; `mce build` cooks and checks it, `mce play` / `headless` run it on
  the stock player, `mce ship` zips the player, the engine library, the pack and a launcher, and the editor and
  MCP server open it without a module. The engine checkout builds such a project for phones and the browser
  (`scripts/ship.py --project`), and the android, ios and web presets build the Luau runtime. User guide 27.7.
- 2D and gameplay tour sample, M-COVER step 3 (SBA-159): `samples/kit2d_tour` shows 14 more components with no code: a
  cut-out puppet with animator, slots, IK goal and a bone follower, a sensor gate that counts events and fires a
  burst, a camera shake and a captioned sound, a path agent over a collider-built nav grid, and a token pool. It
  plays headless twice for the same hash (`ctest -R kit2d_tour`).
- Scripts while you work, M-SCRIPT step 4b (SBA-150): a `.luau` file recooked while the game plays in the
  editor takes effect on the next tick; each script's `update()` has a Tracy zone; a crash report names the
  running script and its Luau stack (`crash::add_context` lets other subsystems add sections too); the
  Console and Cook panels open the script an error line names. User guide 27.6.
- 3D tour sample, M-COVER step 2 (SBA-158): `samples/kit3d_tour` shows 18 more 3D components in one scene with no
  code: look-at IK, bone attachment, locomotion, camera shake and blends, a reflection probe, a GI volume, foliage,
  a decal, a 3D fire, a terrain collider, navigation areas, obstacles and links, a ray sensor, and a car on a
  waypoint circuit. It plays headless twice for the same hash (`ctest -R kit3d_tour`).
- Sample coverage gate, M-COVER step 1 (SBA-157): `local_ci.sh`'s walls stage now fails for a component that no
  sample, project or template names, unless `scripts/ci/sample_coverage.allow` lists it with a reason. 39
  components start on the list; the next steps show them in three tour samples. The capability table gains a
  "Shown in" column.
- Resetting a themed value in UI documents, M-UI-DATA2 step 2 (SBA-154): a `.mcui` widget's
  `"own_style": ["tint", ...]` keeps those style fields at the kind's default look over a theme, where an
  equal value used to read as unset and the theme's won. Old documents cook and draw the same. The editor's
  inspector and MCP's `ui_widget_set` reach it. User guide 12.
- Luau scripts are checked before they run, M-SCRIPT step 4a (SBA-150): the cook reports every unknown
  component, event or field a script names, with the closest name (`unknown component 'Movr' (did you mean
  'Mover'?)`), removed globals with what to use instead, and Luau type errors against the `mce` API, each at
  `file:line:col`. It writes `cooked/mce.d.luau` for editors (luau-lsp). The MCP tool `script_check` runs the
  same checks without cooking, and `run_headless` / `test_run` report failed scene scripts as
  `script_errors`. User guide 27.5.
- The Skeleton panel and `skel2d_*` MCP tools, M-ANIM2D step 5 (SBA-144): rig and animate a 2D character
  without writing the `.mcskel2d` text. The editor panel shows the bone tree, slots and IK constraints, edits a
  bone's rest pose, scrubs an animation to preview the pose, aims IK constraints at points, keys bones at the
  current time, and the viewport draws the bones of selected entities. MCP gets `skel2d_create`,
  `skel2d_add_bone`, `skel2d_add_slot`, `skel2d_add_ik`, `skel2d_key` and `skel2d_preview` (the bone
  transforms from the runtime's pose functions, plus a line drawing). Both write through the same code and the
  importer checks every edit, so a bad one names `file:line` and changes nothing. User guide 7.13 and 14.
- The editor's Behavior Tree panel, M-AI step 5 (SBA-132): open a `.mcbt` from Assets and edit it as an outline
  (add, wrap, unwrap, move and remove nodes, edit values and members as JSON, blackboard keys), with every edit
  cooked before it is kept, undo, and the cook's problems listed. While playing it colours each node by its
  status, shows utility scores and live blackboard values, runs unsaved edits in the play world, and the viewport
  draws perceivers' sight cones. User guide 13.8.
- Text alignment in UI documents, M-UI-DATA2 step 1 (SBA-153): a `.mcui` Text widget takes
  `"text_align": "Center"` (or `Right`) to place its text across its own rect, so a centered title no
  longer needs a wrapping Stack. The editor's inspector and MCP's `ui_widget_set` reach it. User guide 12.
- 2D IK as data, M-ANIM2D step 4 (SBA-143): a `.mcskel2d` lists `"ik"` constraints. Two-bone chains solve
  exactly (law of cosines, a bend side, a straight arm at an out-of-reach target); longer chains use CCD for a
  fixed number of passes, so every run gives the same bits. A target is a bone, or any entity with an
  `IKTarget2D` (a cursor, a raycast hit). Animations key a constraint's mix and cross-fades blend it; an
  optional `Skeleton2DIK` component holds the mix in use and a gameplay override. IK runs every tick after
  the pose and before `Bone2DFollow`, and the sprite extract draws the same solve. Skeletons without IK cook
  byte for byte as before. User guide 7.13.
- No hidden state in Luau scripts, M-SCRIPT step 3 (SBA-149): the cook rejects, at `file:line:col`, a function
  that assigns a top-level local or changes a table one holds, and table or function keys the source shows;
  `pairs` and `next` raise on such keys at run time. A script's memory is its components, so a reload between
  two ticks keeps the state hash. User guide 27.4.
- Utility AI, attack tokens and point queries, M-AI step 4 (SBA-131): a `utility` node runs the child whose
  `score` (a base plus weighted linear, power, logistic or step curves of blackboard keys) is highest, and
  keeps a running child until another beats it by `hysteresis`. An `AiTokenPool` hands out a few tokens and a
  `token` node takes one or fails, so only some enemies attack at once. The stock task `find_point` stores the
  best point on rings around the entity: on the navmesh or grid, visible or hidden from a key, near, far or
  close. `.mcbt` cooks to `CHNK_BT` v3. User guide 13.8.
- M-VISUAL2 is done (step 5, SBA-105). `Environment3D` gains `ssr_steps`, `ssr_edge_fade` and
  `contact_steps`, and MCP's Material schema lists the clear coat, sheen, anisotropy, transmission and ior
  keys. `samples/06_showcase` shows reflections, contact shadows, sharpening, glass, lacquer and brushed
  metal on its High profile, and `-profile highbase` draws High without them for the on/off sheet in the
  milestone record.
- Occlusion and Doppler, M-AUDIO2 step 5 (SBA-122): `AudioOcclusion` on a 3D source fades it down and closes
  a low-pass while a physics ray from the listener hits a wall, and `AudioDoppler` bends its pitch with how fast
  it and the listener close. `mce_player -headless 1 -audio_record run.wav` renders a run's mix offline and
  prints a hash of its samples. The stock player now applies the `audio.*_db` and `audio.reverb` options; before,
  they did nothing there. New sample `audio_rooms` walks a listener through every M-AUDIO2 feature. User guide
  10.4 and 10.6.
- AI perception, M-AI step 3 (SBA-130): a `Perceiver` sees every `Stimulus` of another team inside its cone and
  range with a clear line of sight (rays through the 3D or the 2D physics world), remembers a lost target for
  `forget` seconds and hears `kit::Noise` events (the tree's `make_noise` task makes one). It writes `target`,
  `sees`, `last_seen` and `heard_at` into its tree's blackboard. `interval` staggers a crowd's checks over the
  ticks. In `ai_demo` the guard now spots the thief. User guide 13.8.
- The Luau script API, M-SCRIPT step 2 (SBA-148): scripts spawn, change and destroy entities (through
  `Commands`), instantiate prefabs, read and emit events by name (`MCE_EVENT` reflects an event type; the
  physics trigger and contact events have it), send and hear the kit's named signals, play sounds, read input
  actions, change scene, quit, and query 2D and 3D physics. `mce.field` handles and multi-field `get` / `set`
  halve the per-entity cost: the 2,000-entity bench runs in about 0.35 ms per tick. User guide 27.3 lists it all.
- Ducking and mixer snapshots, M-AUDIO2 step 4 (SBA-121): `AudioDuck` turns Music, SFX or UI down while
  another bus plays (the music under a voice line). `AudioSnapshot` fades a gain offset and a low-pass or
  high-pass onto a bus while it is active, or while the game is paused (`while_paused`: the stock player's
  pause overlay muffles the world). The new `Voice` bus is for dialogue, with a saved `audio.voice_db`.
  `AudioDevice::set_bus_duck`, `set_bus_trim` and `audio::update_mix` do the same from code. User guide 10.5.
- 2D meshes and slot keys, M-ANIM2D step 3 (SBA-142): a `.mcskel2d` slot can list several `"attachments"` and
  show one at a time, quads or meshes. A mesh is textured triangles whose vertices sit on the slot's bone or are
  weighted to up to 4 bones (skinned on the CPU, the same bits everywhere). Animations key slot colors (alpha 0
  hides), attachment swaps (stepped) and per-vertex mesh deforms. Slot state lives in an optional
  `Skeleton2DSlots` component, saved and hashed. Meshes draw through the sprite batch as triangles
  (`SpriteBatch::add_triangle`) on every backend. Old skeletons read and draw as before. User guide 7.13.
- Luau scripts as assets, M-SCRIPT step 1 (SBA-147, ADR-0041): `.luau` files under `assets/` cook (importer
  `script`) to a `Script` asset of Luau bytecode, with syntax errors at `file:line:col`. A `ScriptSystem`
  component names a script, its phase (`Pre` or `Post`) and its order; `mce_player`, play-in-editor and MCP
  `run_headless` run the scene's scripts from bytecode where `MCE_WITH_SCRIPT` is on, and the player links no
  Luau compiler. Scenes without scripts run and hash as before. New user guide chapter 27 (Scripting in Luau).
- 2D bone animation, M-ANIM2D step 2 (SBA-141): a `.mcskel2d` holds `"animations"`, clips of per-bone rotate,
  translate and scale keys (offsets from the rest pose) with linear, stepped or bezier curves and timed events.
  A `Skeleton2DAnimator` plays them on the entity's `Skeleton2D`, cross-fades on a clip change and writes only
  the channels the clips key, so gameplay keeps the rest. An `.mcanim` graph drives it with the same state
  machine as the 3D `Animator`. Events raise `AnimEvent3D`. State is saved and hashed. User guide 7.13.
- Behavior tree stock tasks and aborts, M-AI step 2 (SBA-129): trees reach the kit with no code. `move_to` walks
  a `NavAgent3D` or a `PathAgent` to a vec3 key or after an entity key, `look_at` turns the entity, `animate`
  plays a sprite or Animator clip (and can wait for it), `play_sound`, `spawn`, `raise` and `wait_event` (which
  sequences hear too) and `log`. A guard's `abort` ("self", "lower", "both") re-checks its condition every tick
  and stops its own branch or a selector's lower-priority branch. `samples/ai_demo`: the stock player runs a
  guard that patrols, hears an alarm and catches a thief (`ctest -R ai_demo_player`). User guide 13.8.
- Bus effects, M-AUDIO2 step 3 (SBA-120): `AudioBusEffects` gives a bus a low-pass and high-pass (gliding, no
  clicks) and a send into one of two Freeverb reverb units, `AudioReverb` sets a unit up, and `AudioLimiter`
  turns on the master limiter, all from the scene and keyable in timelines. `AudioDevice::set_bus_filter`,
  `set_bus_send` and `set_reverb` do the same from code. `audio.reverb 0` turns reverb off. User guide 10.5.
- Behavior trees, M-AI step 1 (SBA-128, ADR-0045): `.mcbt` files describe an AI's decisions as data (sequence,
  selector, parallel, invert, succeed, fail, repeat, retry, cooldown, timeout, guard, check, wait, set, emit and
  task nodes) over typed blackboard keys, and cook to `CHNK_BT` with errors at file:line:col. An `AiBrain`
  component runs one per entity every fixed tick, and a `Blackboard` component holds the keys. All run state is in
  the two components, so trees are deterministic, hashed, replayed and saved. Games register tasks by name
  (`kit::BtRegistry::register_task`) and read and write keys by name (`kit::bb_*`). User guide 13.8.
- Sound sets and pitch, M-AUDIO2 step 2 (SBA-119). A `.mcsound` names several clips and picks one per play (random
  with no immediate repeat, or in sequence) with a pitch and gain range; it is an Sfx asset, so `AudioSource`,
  `SfxTrigger`, `PlaySfx`, sequences and timelines take it as they are. Picks come from the tick, so replays repeat.
  `PlayParams::pitch` and `AudioDevice::set_handle_pitch` play any clip at a rate (0.25..4). MCP `asset_create`
  makes a `SoundSet`. User guide 10.3 is new; the audio chapter's later sections move up one number.
- 2D skeletons, M-ANIM2D step 1 (SBA-140): `.mcskel2d` assets (bones with a rest pose, textured slots in draw
  order) cook to `CHNK_SKEL2D`. A `Skeleton2D` component poses one on its entity every fixed tick from the rest
  pose and its per-bone `pose` offsets (up to 64 bones), and the sprite extraction draws its slots with the
  component's tint, flips, layer and order. `Bone2DFollow` keeps an entity on a named bone. Poses are in the
  state hash and in saves. MCP `asset_create` makes `.mcskel2d` files. User guide 7.13.
- Material extensions, M-VISUAL2 step 4 (SBA-104): clear coat, sheen, anisotropy and transmission. `.mcmat`
  gains `clearcoat`, `clearcoat_roughness`, `sheen_color`, `sheen_roughness`, `anisotropy`,
  `anisotropy_rotation`, `transmission` and `ior`; glTF files bring the same from `KHR_materials_clearcoat`,
  `_sheen`, `_anisotropy`, `_transmission` and `_ior` (factors only). Transmissive materials show the opaque
  scene behind them, tinted and slightly refracted. Materials without them draw exactly as before. User guide
  5.7 and 8.5.
- Steam demo and guide, M-STEAM step 6 (SBA-111): `samples/steam_demo` plays on Steam through the stock player;
  `ctest -R sample_steam_demo` runs it against the stand-in `steam_api` (Steam Input, the overlay, rich presence,
  achievements, a leaderboard, Steam Cloud, the same state hash with and without Steam, the depot started like
  Steam starts it). New user guide chapter 26 (Steam) with a release checklist.
- `ship --steam`, M-STEAM step 5 (SBA-110): `scripts/ship.py --steam <app id>` and `mce ship --steam` lay out the
  desktop build's Steam depot (`steam_api` beside the executable, no `steam_appid.txt`) and the steamcmd app and
  depot build scripts in `dist/<Name>-steam/`; shipping on each OS into the same folder adds its depot. Nothing is
  uploaded. The MCP tool `ship_build` takes `steam_app_id`. A game started by Steam signs in from `SteamAppId`
  without `-steam.app_id` (`-1` keeps Steam off). Covered by ctest `steam_depot`. User guide 15.7.
- Compressed audio clips, M-AUDIO2 step 1 (SBA-118, ADR-0044). `.ogg` files import (importer `ogg`), and a
  `.wav` sidecar's `"compress": "vorbis"` stores the clip as Ogg Vorbis, about a tenth of float PCM
  (`"quality"`, default 0.4). A compressed clip decodes when it loads; on the Music bus its stream pages decode
  as they fill. libvorbis encodes in the cook, stb_vorbis decodes at run time. The WAV importer's version is
  now 2, so clips re-cook once.
- Timelines over MCP and the cinema demo, M-CINEMA step 6 (SBA-81): `timeline_create`, `timeline_add_track` and
  `timeline_add_key` write `.mctimeline` files checked by the cook, and `timeline_preview` draws the scene with every
  timeline held at a given second (the player's `-timeline.scrub`). `samples/cinema_demo` opens on a splash film and
  plays a cutscene with a camera dolly, a rising gate, music, subtitles and a blended cut, all as data.
  Undelivered opens on a ferry cutscene. A `Cutscene` no longer hashes three undefined padding bytes, and the
  fullscreen video is no longer drawn upside down.
- Sprite-sheet UI skins, M-UI-DATA: a `.mcui` document's or `.mcuitheme`'s `"sprites"` sheet is now drawn by the
  stock player, `ui_preview` and the editor's UI Document panel (style `sprite_region` and 9-slice `slice` index
  the sheet's regions; a sheet that does not load falls back to the built-in skin with a warning). The `pixel`,
  `clean` and `story` starter themes of `mce new` carry a skin each (bevelled, rounded, paper with an ink rule).
  User guide 12.2. `ui_preview`'s `"scene"` result no longer reads freed memory.
- WebRTC data channels, M-NET3 step 4 (SBA-126): `net::RtcHost` is a relay room whose members also connect directly
  over WebRTC, signalled through the relay, so a pair that connects stops paying the relay hop and one that cannot
  stays on the relay. Native builds use libdatachannel (Linux with OpenSSL; `MCE_WITH_RTC`), a web build the
  browser's `RTCPeerConnection`, so a browser and a native player connect directly. `mce_relay -echo_mode` runs a
  native echo member for the headless Chromium probe. User guide 20.8.
- Matchmaking and host migration, M-NET3 step 3 (SBA-125): `RelayClient::quick_play(mode, size)` puts a player in
  an open room of that mode or makes one, and `list_rooms` fetches listed rooms for a lobby. A room made with
  `host_migration` survives its host: the relay hands it to the lowest member, `on_host_change` tells every member,
  and `ReplicationServer::adopt` turns the new host's mirror into the server world. `sample_net_headless -relay 1
  -host_leaves 300` loses its host halfway and every client keeps matching the new one. The relay protocol is now
  version 2. User guide 20.8.
- Spectators and clock sync, M-NET3 step 2 (SBA-124): a `RollbackSession` with `.spectator = true` watches
  without playing, fed confirmed inputs by one player (`write_spectator_packet`), and checks its hashes. With
  `time_sync` (on by default) a rollback peer whose clock runs ahead skips a tick now and then instead of
  stalling in bursts: in `sample_net_rollback -drift 30` the fast peer stalls 10 times instead of 40. Rollback
  packets are now version 2. `ReplicationServer::set_view` / `set_sees_all` give replication spectators a
  camera or every entity. User guide 20.7 and 20.10.
- Per-client delta snapshots, M-NET3 step 1 (SBA-123): `ReplicationServer::write_snapshot_for` writes each client
  only the entities relevant to it (`NetRelevance { radius }` around the entities it owns) and codes them against
  the newest snapshot it acknowledged (`write_ack` / `read_ack`): a still entity costs two bytes. `apply` reads
  both forms. `sample_net_headless` now sends about a third of the bytes it did. User guide 20.10.
- Replication as data, M-NET2 step 7 (SBA-88): mark entities `NetReplicated` in a scene and
  `ReplicationServer::assign_tagged` gives them their `NetId` with no code. Component fields flagged
  `Replicated` (`MCE_COMPONENT(Health, (hp, Replicated))`) travel in every snapshot and land in the client's
  copy; other fields keep the client's value, and `Entity` fields come back as the client's own entities.
  `NetOwner` names the player that controls an entity. A component built with other flagged fields on the
  client is skipped and counted, never misread. `refl_describe_component` marks the fields `"replicated"`.
  Snapshot version 2. User guide 20.9.
- Performance counter gate and guide, M-PERF step 5 (SBA-117). `scripts/ci/perf_gate.py` runs `perf_run` on
  a copy of a project and fails when draws, passes, dispatches, triangles, meshes, sprites or sprite batches
  grow past the project's `perf/counters.json` (`--update` writes new ones). Glowmoth and Marble Garden run it
  in `local_ci.sh` (`*_perf_counters`), and `glowmoth_perf_counters_seeded` proves it catches a planted draw
  regression. New user guide chapter 25, "Performance". M-PERF is done on the desktop.
- Steam Input, M-STEAM step 4 (SBA-109): while Steam runs, Steam reads every controller as the input map's actions
  and the player feeds them in by name next to the map's own bindings (`InputSystem::set_action_feeds`). The options
  screen names gamepad bindings by Steam's own names. `mce_player -steam.write_input_config <dir>` writes the action
  manifest and the Steam Deck, Xbox, PlayStation and Switch Pro default configurations from the pack's input map;
  `-steam.input 0` turns it off. Headless hashes are unchanged. Covered on the stand-in by `test_input`,
  `test_platform` and `player_steam_input`. User guide 23.10.
- Contact shadows, M-VISUAL2 step 3 (SBA-103): `Environment3D.contact_shadows` (or `Scene3D::set_contact_shadows`)
  marches a short screen-space ray toward the sun so creases, feet and small details get the shadows the cascades
  miss (`contact_length`, `contact_thickness`, `contact_intensity`). Sun only for now; off on the Low tier;
  `r.contact_shadows 0` turns it off. User guide 8.
- The editor's Profiler reads captures, M-PERF step 4 (SBA-116). A new **Capture** tab opens a `.mcperf` from
  the player or `perf_run`: the budget verdict for a target, a strip of every frame (spikes red, over-budget
  amber; click one), the chosen frame's phases, GPU stages and counters, the spikes and the slowest systems.
  **Compare with** adds a second capture's before/after tables. `mce_editor -editor.perf_capture <file>` opens
  one at start-up. The comparison is now shared editor code (`mce/editor/perf_compare.h`) that MCP's
  `perf_compare` uses too. User guide 3 and 14.
- Steam overlay and rich presence, M-STEAM step 3 (SBA-108): the Steam overlay holds the game like a lost focus
  (pause, mute, the focus-loss save). A `RichPresence` component says what friends see (status, a localization
  token and two substitutions), sent only when it changes. The `OpenOverlay` event opens the friends,
  achievements, stats, community, settings, store or web page (`mce/kit/presence.h`). Neither changes the state
  hash. Covered on the stand-in by `test_kit`, `test_platform` and `player_steam_overlay`.
- `perf_run` and `perf_compare` over MCP, M-PERF step 3 (SBA-115). `perf_run` measures a scene with the real player,
  one sim tick per frame, so its counters repeat run to run. It judges the result against a target's budget, with
  advice for each limit it is over. It also returns frame, sim, render and GPU times, draws, triangles and sprites,
  the slowest systems, the GPU stages and spike frames, and it keeps the `.mcperf` capture. `perf_compare` compares
  two captures (by default the last two runs) and says what got better or worse. User guide 14.
- Steam game services, M-STEAM step 2 (SBA-107): while Steam runs, it is the desktop game services backend, so
  `GameServices` unlocks, progress, scores and cloud saves reach Steam achievements, leaderboards (found once,
  uploaded keep-best) and Steam Cloud files. `.mcservices` entries take an optional `steam` name (the catalog id
  otherwise); the catalog chunk is v2, so packs re-cook. `steam::await_call` waits for Steam's asynchronous call
  results. The stand-in `steam_api` covers it all in CI (`test_platform`, `player_game_services_steam`).
- Performance budgets per target, M-PERF step 2 (SBA-114). The `.mceproj` takes `"budgets"` for desktop, mobile
  and web: frame, sim, render and GPU milliseconds, draws, triangles, sprites, upload bytes, heap allocations,
  sprite textures per scene and the largest texture edge. Fields left out keep the engine defaults. `project_set`
  checks the limits, and `project_get` shows each target's budget in force. `project_check` takes a `target` and
  flags images over its `texture_size` and scenes over its `sprite_textures`, with the target's `sim_ms` as the
  per-tick budget. `perf::judge` gives a capture's verdict against a budget. User guide 2.2 and 14.
- Steam, M-STEAM step 1 (SBA-106, ADR-0042): `mce/platform/steam.h` opens Valve's `steam_api` at run time and
  talks to it through the Steamworks flat API, so neither the repository nor the build needs the SDK and a game
  without Steam loads nothing. The stock player signs in with `-steam.app_id <id>` (`-steam.library`,
  `-steam.restart` for release builds Steam relaunches) and pumps Steam's callbacks every frame; the sim hash is
  unchanged. User guide 23.10.
- Performance captures, M-PERF step 1 (SBA-113): `mce_player -perf_capture <file>` writes a `.mcperf` JSON capture
  of the run. Each frame gets its wall, sim, render CPU and GPU time, its GPU stages (3D), sim time per ECS phase and
  its draws, passes, triangles, sprites, upload bytes and live heap allocations. The run adds per-system totals, p50/p95/p99/max
  and the spike frames with their likely cause ("sim: FixedUpdate_Post", "gpu: shadow"). `-perf_warmup N` skips
  loading frames. A capture never changes the state hash. User guide 16.
- A spatial upscaler and sharpening, M-VISUAL2 step 2 (SBA-102): frames drawn below the output size (Low and
  Medium tiers without TAA) now reach it through an edge-adaptive upsample by default in kit games
  (`Environment3D.upscaler`), and `Environment3D.sharpen` sharpens the final frame. Players override both with the
  saved `r.upscaler` (`scene`, `bilinear`, `spatial`) and `r.sharpen`. User guide 8.
- Screen-space reflections, M-VISUAL2 step 1 (SBA-101): `Environment3D.ssr` (or `Scene3D::set_reflections`) makes
  smooth surfaces mirror what is on screen over the probes and the sky (`ssr_max_distance`, `ssr_thickness`,
  `ssr_max_roughness`, `ssr_roughness_fade`, `ssr_intensity`). It reads the previous frame, so it shows from the
  second frame; off on the Low quality tier, `r.ssr 0` turns it off. User guide 8.
- Rooms through a relay, and WebSocket (SBA-87, M-NET2 step 6): `mce_relay` serves rooms with six-letter codes
  over UDP and WebSocket at once, so players behind home routers and browsers can play together without opening
  a port. `net::RelayClient` is a Transport whose peers are the room's members, so replication, prediction and
  rollback run through it unchanged; `net::WebSocketHost` is a Transport over WebSocket (native TCP, or the
  browser's in a web build). `sample_net_headless -sim 1 -relay 1` plays a session through a room. User guide 20.8.
- Accessibility checks and guide, M-ACCESS step 5 (SBA-99). `project_check` now flags small and low-contrast
  `.mcui` text, timelines with sound but no subtitles, and uncaptioned sounds. The novel stage speaks its pages and
  rows through the screen reader, and a control in a labelled row says the label first ("Move Right, D, button").
  The player takes `-access_log <file>` and no longer drops menu presses when it draws fewer frames than it runs
  ticks. Kindle and Undelivered get the stock options screen, and Kindle captions its sounds. User guide chapter 24.
- Video, M-CINEMA step 5 (SBA-80, ADR-0043): `.mpg` files (MPEG-1 with MP2 sound; ffmpeg converts anything)
  import as videos, and a `VideoPlayer` plays one on its entity's `Sprite` or over the whole screen as a splash,
  with its sound in step (play, pause, loop, restart, seek, `finished` at the end). A timeline `video` track plays
  a film as a cutscene beat. User guide 13.7.
- Round-3 friction fixes (SBA-61): reloading a game module drops its old convars; an input script's `=0`
  presses an action with value 0; a Text in a horizontal Stack no longer wraps below UI scale 1; game code can
  quit the app (`scene::request_quit`, `UiFlow::quit_on` for a Quit button); `render_frame`, `render_sheet` and
  `run_headless` take `convars` for one run; a `walk_to` waypoint `{at, wait}` stands still there; a smooth
  `Decal3D` fills the normal map's bumps under it (puddles no longer light every bump as a dotted pattern);
  `asset_delete` removes the file's `CREDITS.md` row and a font's license text with the family's last font.
- Screen reader support, M-ACCESS step 4 (SBA-98): the stock player speaks the focused menu item and a
  focused slider's new value through TalkBack on Android (and, built with `MCE_SCREEN_READER_NATIVE`, VoiceOver on
  iOS and macOS and Narrator, NVDA or JAWS on Windows), while the OS reports a reader on (`access.screen_reader`).
  `ui::build_access_tree` gives each widget a role, a name and a value. User guide 12.5.
- Rollback netcode (SBA-86, M-NET2 step 5): `net::RollbackSession` runs the whole game on every peer and
  exchanges only inputs. It guesses late remote inputs, rolls back and replays when a guess was wrong, waits only
  past `max_prediction` (0 is lockstep), and compares state hashes of confirmed frames so a desync is reported at
  the frame it happened. `samples/net_rollback` keeps four peers in sync at 100 ms with 5% loss. User guide 20.7.
- Subtitles and sound captions, M-ACCESS step 1 (SBA-95): the stock player draws timeline subtitle lines,
  `kit::SoundCaption` tags on sounds and `kit::ShowCaption` lines at the bottom of the screen
  (`ui::SubtitleView`), with `access.subtitles`, `access.captions`, `access.subtitle_speaker`, `access.subtitle_size`
  and `access.subtitle_background` on the stock options screen. The NPC dialogue box follows the speaker and
  background settings. User guide 10.7.
- Cutscenes, M-CINEMA step 4 (SBA-79): a `Cutscene` next to a `TimelinePlayer` holds gameplay while the timeline
  plays (timelines, animators, cameras, particles and audio play on; `World::run_during_cutscenes` adds your own
  systems), and the player draws letterbox bars under the timeline's subtitles and a hold-to-skip prompt (Esc / B);
  skipping still fires the remaining event keys. Cinematic cameras: `CameraRail3D` (a dolly on a curve through up
  to 8 points), `CameraLookAt3D`, `CameraShake3D` (`ShakeTrigger` shakes it; Reduce motion tones it down) and
  `CameraBlend3D`; a timeline camera cut with `"blend": seconds` eases between cameras. Novels: `"timelines"` in
  story.json and `@cutscene <id>`. User guide 13.6.
- The editor's Animation panel, M-CINEMA step 3 (SBA-78): an `.mcanim` animation graph drawn as boxes and arrows
  (drag states, add transitions from a right-click, any-state transitions, the start state), an inspector for
  parameters, states (clip or 1D blend points, loop, speed, events) and transitions (conditions, fade, on finish),
  and a viewport preview that poses any clip of an entity's mesh at a scrubbed time or runs its graph with typed
  parameter values, without touching the scene. A state may carry `pos` (where the editor draws it; the cook ignores
  it). Double-click an `.mcanim` in Assets, or `mce_editor -editor.open <file>`. User guide 8.9.
- Fair hits over lag (SBA-85, M-NET2 step 4): `net::LagCompensator` keeps a short history of `net::HitBox`es on
  the server and checks a shot against the tick its client was drawing (`ReplicationClient::drawn_tick`), within
  `max_rewind_s`. Over a 100 ms link every shot at the drawn target hits when rewound and none at the server's
  present. `sample_net_headless` fires at a drifter from every client. User guide 20.4.
- A stock options and remap screen, M-ACCESS step 3 (SBA-97): `mce new` projects get `assets/ui/options.mcui`
  (display, audio and controls tabs, shown by Pause). The controls tab lists the game's actions by name with a
  button per binding that captures the next press, a hold-to-toggle switch per button action, left- and
  right-hand keyboard presets and a look sensitivity slider. The player now keeps every Saved convar and the key
  bindings in `settings.cfg` / `<app>.bindings` in the save folder (`-settings 0` turns that off). Cooked input
  maps carry their action names (chunk v2; v1 still loads).
- Predict the local player (SBA-84, M-NET2 step 3): `net::Predictor` runs the player's inputs through the same
  step function as the server and draws the result at once; `net::InputReceiver` runs each input once on the
  server, in order, across lost packets. On each snapshot the client reconciles with the server's ack, replays
  what the server has not seen yet and glides to any correction instead of jumping.
  `ReplicationClient::set_predicted` keeps snapshots from drawing that entity. In `sample_net_headless` at 75 ms
  the player is drawn about 10 ms behind its input, against 200 ms without prediction. User guide 20.4.
- The editor's Timeline panel, M-CINEMA step 2 (SBA-77, FR-EDT-130): tracks and keys on a time ruler with
  scrubbing, snapping, key drags and a key inspector, a curve view of transform and property tracks, a viewport
  preview that plays the scene paused at the playhead (the scene document never changes), and record mode, which
  keys inspector and gizmo edits at the playhead and binds new entities. Double-click a `.mctimeline` in Assets,
  or `mce_editor -editor.open <file>`. User guide 13.5 "Editing timelines in the editor".
- Accessibility options, M-ACCESS step 2 (SBA-96): `access.colorblind` (protanopia, deuteranopia, tritanopia
  correction in the 2D post and 3D tonemap passes) with `access.colorblind_strength`, `access.text_scale` for UI
  text, `access.high_contrast` (a high-contrast palette over every UI document) and `access.motion_scale` (camera
  shake, chromatic aberration, motion blur). All are saved convars outside the state hash.
- Smooth remote entities (SBA-83, M-NET2 step 2): `ReplicationClient::set_interpolation` draws replicated entities a
  little in the past through a jitter buffer that adapts to the measured snapshot interval and arrival jitter,
  blending the snapshots around the render time. Past the newest snapshot an entity moves on for at most 0.1 s, then
  holds. Over a 60 ms ± 40 link with 10% loss, motion is more than 10× smoother than raw snapshots.
  `sample_net_headless` interpolates by default (`-interp 0` for raw). User guide 20.4.
- Timelines, M-CINEMA step 1 (SBA-76, FR-ENT-110): a `.mctimeline` asset of keyed tracks (transform, property by
  reflected path, activation, animation clip, audio, camera cut, event, subtitle) and a `TimelinePlayer` component
  that plays one on its entity and up to eight bound entities, with play, pause, speed, loop, restart and a
  finished flag. Keys fire on tick math, the state lives in the component (state hash, replays, saves), and
  `kit::timeline_scrub` moves the playhead without firing cues. Event keys also push `SeqSignal`, so sequences
  can wait on a timeline beat. MCP `asset_create` makes `.mctimeline` files; user guide 13.5.
- Multiplayer test harness (SBA-82, M-NET2 step 1): `net::SimNetwork` is an in-memory network on a virtual clock
  with per-link latency, jitter and loss from a seed, so a server and several clients in one process give the same
  hash on every run and build. `net::Transport` is the interface both it and `net::Host` implement, so game code
  runs over either. `Host::set_conditions` plays a real build over a simulated bad network.
  `sample_net_headless -sim 1 -clients N` is the headless multi-client runner, and `local_ci.sh`'s determinism stage
  runs it. `net::NetStatsMeter` adds a `NET` line (RTT, loss, bandwidth, drops) to the player's stats overlay (F3)
  through the new `DevStatsLines` world resource. User guide 20.6.
- Phone fixes from the Simulator and emulator checks (SBA-30): a language the player chooses no longer falls back
  to the device's other languages (English chosen on a Turkish phone showed the kit's words in Turkish); SDL GPU's
  debug mode is off in the iOS Simulator, whose Metal validation aborted on the first indirect draw; MSL for iOS
  supports base vertex and base instance, so instanced PBR (Solstice Reach) opens on iOS.
  `ship.py --project <dir> --target android|ios` builds the project (`MCE_ONLY_PROJECT`; the phone presets add
  none), saves on phones go to the app's sandbox (`crash::user_data_root()`), and the novel stage draws the box
  with `story.json`'s `text.font` instead of the pack's first font. The novel template's and Undelivered's camera
  fit the stage to the screen, so a phone no longer shows it as a 1280×720 box in the middle.
- Screens that open and close themselves, M-UI-DATA demo (SBA-38): `kit::UiFlow` shows, hides and holds a
  `UiScreen` on input actions (`show_on`, `hide_on`, `load_on` a scene, `pause`), and a paused screen holds the
  world (`World::set_held`: fixed-step systems stop, the tick count goes on, the hash replays). Undertow gets a
  title, a pause menu, options with music and effects volume and a bound HUD, authored only through its MCP
  server (`tools/author_ui_mcp.py`), in two themes on two scenes; library fonts Pixelify Sans, Press Start 2P,
  Atkinson Hyperlegible Next and Karla; `mce://docs` serves `templates/`.
- Remote config builds for iOS and Android again: a float value is read with `strtod` instead of `std::from_chars`,
  which iOS before 26 and the NDK's libc++ do not have. The values it accepts are unchanged. The Game Center
  backend (`-DMCE_GAMEKIT=ON`) now compiles for the iOS Simulator and a `ship --target android` build with Play
  Games produces its APK on a Mac (SBA-23).
- The editor's UI Document panel (SBA-36, M-UI-DATA step 6): a `.mcui` document's widget tree (add, remove,
  reorder, undo), an inspector for the selected widget (anchors, per-state or every-state styles, layouts, nav,
  action, bind) and a live preview at phone, tablet and desktop sizes with the theme applied. Edits are read back by
  the cook before they are kept and saved in the canonical form the MCP `ui_*` tools write, so a document goes
  between the panel and MCP unchanged. Double-clicking a `.mcui` in Assets opens it.
- `ui_theme_set` (SBA-57, M-UI-DATA step 5): an MCP tool sets the `.mcuitheme` a UI document is drawn with (by path
  or GUID, `null` for the default look) through the same read-back and canonical write as the widget tools, and
  `ui_list` with a document names its theme. There is no project-wide default theme: each document names its own.
- Starter UI themes, M-UI-DATA step 7 (SBA-37): `mce new` projects carry `assets/ui/themes/pixel.mcuitheme`
  (Pixelify Sans, Press Start 2P), `clean.mcuitheme` (Atkinson Hyperlegible Next, Karla) and `story.mcuitheme`
  (Crimson Pro), whose OFL fonts bake Latin-1 and Latin Extended-A, with `CREDITS.md` rows and license texts.
  User guide 14 and the MCP `start_game` prompt tell agents to pick or make a theme for each game.
- Game services run on Game Center and Play Games Services v2 (SBA-23): `liveops::PlatformGameServices` sends
  achievements and scores under the catalog's `"ios"` / `"android"` ids and keeps cloud-save versions inside
  Game Center saved games and Play Games snapshots, so a second device gets a conflict as on the local stand-in;
  a saved game the engine did not write is never overwritten. iOS builds it with `-DMCE_GAMEKIT=ON`; `ship`
  stamps Play Games into a game with a `.mcservices` when `MCE_PLAY_GAMES_APP_ID` is set. Not yet run on a device.
- Novel kit words in the player's language (SBA-59, M-MOBILE 11e follow-up): the title menu, checkpoint, ending
  card and extras page read `novel.*` keys from the string tables (English when no table has one; a `.touch` row
  after a finger read on, "Tap" for "Enter"), and the story's title, extras row and ending titles read
  `story.title`, `story.extras` and `story.ending.<id>`, which `mce story compile` now writes to the base table.
  `novel::kit_text` / `kit_count` serve a game's own panel hook. The English checkpoint line says "1 page read".
- Remote config fetches from Firebase Remote Config on phone builds shipped with Firebase (SBA-24): each
  console value is read as the type of its `.mcconfig` default (`liveops::parse_config_value`), and one the
  defaults lack or that does not read as its type is skipped. `ship` adds `firebase-config` on Android, and
  iOS links `FirebaseRemoteConfig` from `MCE_FIREBASE_SDK_DIR`. Not yet run on a device.
- UI themes, M-UI-DATA step 3 (SBA-33): a `.mcuitheme` asset holds a palette (`UiPalette`), a font per role
  (body, title, button) and per-kind `UiStyle` looks. A `.mcui` document names its theme with `"theme"`, a
  `UiScreen` may override it, and every style field a document leaves at its kind's default look takes the theme's
  value. Widgets pick a font with `"font_role"` (`ui::Skin` gains `title_font` / `button_font`). The engine's own
  look is now `ui::default_theme()`. `samples/ui_screens` has a day and a night scene. MCP's `asset_create`
  handles `.mcuitheme`.
- Scene changes at run time (SBA-56, from the M-AGENT demo's friction notes): a game system calls
  `scene::request_change(world, "scenes/level2.mcscene")` and `mce_player`, the editor's play mode and every
  MCP run swap every entity for the target scene after the tick, keeping resources and running Startup again.
  Scenes may now reference each other in a loop (a scene's `AssetRef<Scene>` is a link, not a cook dependency),
  and a `.mctest` checks `{"scene": "scenes/win.mcscene"}`. Also from the demo: `module_build` really loads the
  rebuilt module (each load maps a fresh copy); `asset_schema` and `docs_search` no longer break the MCP stream
  with raw newlines; `gen_pixels` draws exactly the sprite an agent describes and `gen_mesh` makes a box, plane, sphere, cylinder,
  cone, disc or ramp as a `.glb`; `docs_search` cuts snippets on character boundaries; `project_check` counts every
  `.mc*` document as a referrer, skips a drop shadow behind a readable copy of its text in the contrast check
  and says when the performance check could not run; `project_set` keeps
  `start_scene` when the patch does not name it; `engine_capabilities` lists the components that already do
  what it called code; an SDK project's `ctest` runs its 300-tick smoke test.
- From the M-AGENT demo's second round (SBA-56): `module_build` reloads a component whose fields changed (the
  host drops the old module's reflection even when the loader keeps its image mapped); `render_sheet` and
  `render_frame` play a long input script exactly as `run_headless` does (the player reads `-input` by sim tick);
  a free camera left of the origin renders (a negative number on the command line is a value); `walk_to` takes
  `through` waypoints and `air_jumps`, and runs half a second past the arrival; a scene change ends a bot's level
  instead of counting a death; `.mctest` event checks accept the name without its namespace and fail on an
  unknown one; entity references in values take the entity's name; `run_headless` `inspect` names the played
  scene's entities; `project_check` measures text contrast against the sprite panel behind it, flags
  `CREDITS.md` rows for files that are gone and treats input maps as entry points; `RigidBody3D.stop_spin`
  zeroes a body's spin; a music source of the next scene waits for the same streamed clip to fade out instead
  of staying silent; `MCE_LOG_*` with a printf format does not compile.
- UI documents as data, M-UI-DATA step 1 (SBA-31): a `.mcui` asset (JSON) describes a `mce_ui` widget tree
  (anchors, per-state styles, stack and grid layouts, tabs, modals, nav edges, convar bindings, the skin's font and
  sprite sheet by reference) and cooks to a `UiDocument` chunk; `ui::build_document` builds it and
  `ui::extract_document` / `cook::write_ui_document` write a document back, byte-identical after a re-cook. A widget
  starts from the look `ui::Builder` gives its kind. Mistakes fail the cook with `file:line:col`. MCP's
  `asset_create` / `asset_write` handle `.mcui`; the stock player does not load documents yet (step 2).
- UI tools over MCP, M-UI-DATA step 5 (SBA-35): `ui_list`, `ui_create`, `ui_widget_add`, `ui_widget_set` and
  `ui_widget_remove` edit `.mcui` documents by widget path through the cook's reader and writer (a bad edit fails with
  the cook's message and writes nothing; documents are saved canonically and round-trip unchanged), and `ui_preview`
  returns the real player's frame of one document at a viewport, safe area and UI scale (`mce_player -ui_preview
  <guid>`: the document alone over the clear color). `ui_theme_set` follows the themes (SBA-33).
- UI screens in the stock player, M-UI-DATA step 2 (SBA-32): a `UiScreen` component names a `.mcui` document a scene
  shows (HUD, title, pause, win); `mce_player` builds it, draws it over the game, feeds it the pointer and, while a
  modal screen is up, the `"UI"` action map. Gameplay stays behind the UI wall: it toggles `UiScreen::visible`,
  widgets show fields through `"bind": "Component/field"` (+ `"format"`), and a widget's `"action"` raises that
  input action in the next tick's `InputState` exactly as an `-input` script line would, so scripts replay runs
  with the same hash (`ui::ActionRelay`, `ui::bind_document` in `mce/ui/screen_link.h`). With screens in a scene,
  Esc and the corner tap are the game's `Pause`. `samples/ui_screens` is a HUD and a pause menu with no host code.
  The `UiDocument` chunk is version 2 (re-cook `.mcui` assets).
- Text with a look (M-UI-DATA step 4, SBA-34): `TextLabel` gains `letter_spacing`, `line_height`,
  `outline_width`/`outline_color` and `shadow_offset`/`shadow_color` (fractions of the label's height, editable
  through MCP `component_set`), and `ui::Style` gains `letter_spacing`, `text_outline`/`text_outline_color` and
  `text_shadow`/`text_shadow_color`. `render::TextLayoutDesc::letter_spacing` and the outline and shadow fields of
  `render::TextPlacement` do the work for both. A font sidecar with `"sdf": true` (and an optional `"spread"`)
  bakes a signed distance field instead of coverage, so text drawn far above its baked size keeps a sharp edge on
  every backend.
- Friction notes, M-AGENT step 8 (SBA-55): `report_friction` lets an agent write down what the engine made hard
  (summary, area, severity, expected, actual, workaround) as a line in the project's `friction.jsonl`, and
  `mce friction <projects...>` collects the notes into one Markdown backlog (or JSON), blocking ones first.
- Several agents on one project, M-AGENT step 7 (SBA-54): each agent runs its own MCP server (`--agent <name>`)
  on the same folder. `project_watch` reads the event feed (`.mce/events.jsonl`), `asset_lock` refuses other
  agents' writes to a file, `task_add` / `task_claim` / `task_update` share `tasks.mctasks`, and `scene_switch`
  keeps several scenes open. `scene_save` merges another agent's save of the same scene by entity and refuses
  with the conflicts (or settles them with `resolve`) instead of overwriting.
- Quality gates for agents, M-AGENT step 6 (SBA-53): `project_check` returns findings with a fix for cook
  errors, broken and unused references, missing credits, sRGB on data textures, each scene's sim time per tick
  against a budget, and 2D text size and contrast; `ship_build` runs the full build, a headless smoke run of the
  host and `mce ship`, and returns the zip's path. `mce ship` now puts the project's `CREDITS.md` in the zip.
- Projects on phones (M-MOBILE, SBA-30): `scripts/ship.py --project <dir> --target android|ios` builds a project
  made from the templates for phones. Its pack is cooked by the host build's `<game>_cook`
  (`MCE_HOST_BUILD_DIR`, which `ship.py` passes after building it on `--host-preset`); a cross build no longer
  defines a project cook it cannot run.
- Live services vendor, Firebase (M-LIVEOPS step 1): `mce/platform/firebase.h` with Crashlytics for native crashes
  and Analytics for `analytics::event`. `ship` stamps it into a phone build only when `MCE_FIREBASE_ANDROID_CONFIG` or
  `MCE_FIREBASE_IOS_CONFIG` names the project's config file (never committed), uploads symbols to Crashlytics, starts
  both SDKs with collection off and adds the privacy manifest entries; the player turns collection on with consent.
  iOS builds it with `-DMCE_FIREBASE=ON -DMCE_FIREBASE_SDK_DIR=...`. The engine's crash handler now hands each crash on
  to a handler installed before it (Crashlytics' NDK handler) after writing its own report. `-liveops.provider
  firebase` picks it explicitly. Not yet run on a device.
- Content without a human, M-AGENT step 5 (SBA-52): the MCP server generates palettes, pixel sprites, tile sets,
  noise textures and skies, sfxr sound effects and music loops (`gen_palette`, `gen_sprite`, `gen_tileset`,
  `gen_texture`, `gen_sfx`, `gen_music`), each with a preview image and a `save` that writes the asset, its sidecar
  and a `CREDITS.md` row; `library_search` and `library_add` serve a bundled CC0/OFL/MIT library (Kenney models
  and sounds, three fonts, generator recipes) installed at `share/mce/library`, with credits written on copy.
- Self-contained knowledge, M-AGENT step 4 (SBA-51): the MCP server serves the shipped user guide, engine and
  architecture docs, the worked samples and the example projects as `mce://docs/...` resources (index, folders,
  `mce://docs/components/<Type>` schemas), searches them with `docs_search`, offers the prompts `start_game`,
  `add_level` and `polish_pass`, and `engine_capabilities` lists how each feature is reached (data, asset, MCP,
  console or code). The SDK now installs the samples' sources (`share/mce/samples`); `mce_mcp --docs <dir>` picks
  another docs folder. New user-guide recipes: a level a bot can finish, screens that stay right, a component live.
- Playtesting without a person, M-AGENT step 3 (SBA-50): `test_run` runs `.mctest` scenarios (JSON under the
  project's `tests/`: a saved scene, scripted input or a built-in bot, `until`, `death`, and checks on component
  fields at the end or at a tick, entities alive, event counts, the log and feel metrics) and `playtest` lets a
  kit bot play: `walk_to` (heads for a point or entity, jumps or sidesteps when stuck), `explore` (seeded wandering)
  and `masher` (random chords), all through the game's input actions with no game code. Bot runs return a feel
  report: time to finish, deaths, stuck spots, idle time, distance and coverage. `run_headless` gains `trace`
  (chosen fields every N ticks) and `InputScript::clear_segments` lets a per-tick planner keep the edge rules.
- Code loop for agents, M-AGENT step 2 (SBA-49): `module_build` rebuilds the game module with the project's CMake
  tree and maps the new build into the running MCP server (new components and systems live on the next call, the
  open scene kept), returning compiler errors as file, line, column JSON; `module_test` runs the project's ctest
  tests and reports each result.
- Eyes for agents, M-AGENT step 1 (SBA-48): the MCP server gains `render_frame` (the saved scene drawn by the
  real player at sim tick N, with scripted input, from its own camera, another camera entity or a free 2D/3D camera,
  at a chosen size and safe area, returned as an MCP image), `render_sheet` (several ticks and cameras in one
  labelled contact sheet) and `image_diff` (score, changed fraction and a heat map against a golden PNG; a missing
  golden is written). Without a display the player draws on SDL's offscreen driver with Mesa's software GL, so a
  GPU-less cloud box works. The player gains `-capture_ticks`, `-view.entity`, `-view.free` and `-safe_area`, and a
  capture frame is drawn without interpolation so captures repeat exactly. The GL backend now clears the default
  framebuffer with `glClear` (Mesa ignored the DSA clear on an offscreen surface, so frames piled up).
- Compute on Metal, M-VISUAL step 1 (SBA-6): `mce_rhi_metal` and SDL GPU's Metal driver (iOS, `MCE_RHI=sdlgpu` on
  macOS) report `DeviceCaps::compute` and run compute pipelines, `dispatch`/`dispatch_indirect`, storage images and
  `read_buffer`, so `Forward3D` assigns Forward+ lights on the GPU on Macs and iPhones too (`-r.gpu_light_clusters 0`
  keeps the CPU path).
- Phones on the Mac (M-MOBILE, SBA-5): StoreKit's review prompt and UIKit haptics are now built into iOS by
  default (`MCE_STORE_REVIEW`, `MCE_UIKIT_HAPTICS` ON; the iOS presets set the Swift target), Android games build
  again with Play In-App Review (`android.useAndroidX=true`), and Ember Step taps the phone on coins, stomps, hurts
  and wins and asks for a review once per run after a won level.
- Battery and thermal probe (M-MOBILE step 8): `platform::power_info()` (`mce/platform/power.h`) reports the
  battery (SDL, every platform) and the thermal state (iOS and macOS); `-platform.power_log <seconds>` logs it
  during a run, which is how device soaks record drain and heat.
- Fixes found on Xcode 27 (SBA-5): Ember Step no longer crashes on quit when audio is playing (its clips are released
  before the app goes), 3D scenes with IBL off pass Metal validation again, and `mce_player -capture_tick N`
  holds the sim on tick N for the capture instead of running past it on slow frames.
- Live services, the demo (M-LIVEOPS): `samples/liveops_demo`, a headless level runner wired to game services,
  remote config and analytics against local stand-ins. Its ctest covers achievements and scores reaching the
  platform, a reinstall restoring progress from the cloud save, an offline outbox that drains on the next launch, a
  fetched value that changes the game after relaunch and survives airplane mode, no analytics written with consent
  denied, and a recorded run replayed to the same hash; its hash is checked across runs and Debug/Release in
  `local_ci.sh`. User guide 23.7 covers the demo and vendor setup (keys from the environment, test accounts).
- Taps and clicks on dialogue, step 11f (M-MOBILE): a tap or click on a choice row picks it on the novel stage
  and the dialogue box, and a tap elsewhere reads on, through the input snapshot (replays and headless runs see
  it) with a `Selection` haptic. The stock map gains `Point` (left mouse), input scripts take `Touch=x,y` and
  `Mouse=x,y`, and `kit::ViewInfo` carries the UI scale. The box's text size and height moved from
  `DialogueBoxStyle` to `novel::DialogueLayout` (`set_dialogue_layout`).
- Story translation, step 11e (M-MOBILE): with `"localize"` in `story/story.json`, `mce story compile` writes the
  story's lines, options and speaker names into `assets/loc/<base>.csv` and reads translations from the other
  tables; the novel stage, backlog and dialogue box show the player's language and switch with it, with the same
  run and state hash in every language. A translation that does not fit its line's pages falls back to the base.
- Haptics, step 11d (M-MOBILE, #150): `platform::haptics::play(preset)` (`mce/platform/haptics.h`) taps the phone
  (UIKit feedback generators on iOS with `-DMCE_UIKIT_HAPTICS=ON`, the vibrator's effects on Android) and rumbles
  every connected gamepad; the player's saved `haptics` convar turns it off, and it never enters the state hash.
- Review prompt, step 11c (M-MOBILE, #147): `platform::request_review()` (`mce/platform/review.h`) asks for the
  store's rating prompt: Play In-App Review on Android (stamped into every game), StoreKit's `AppStore.requestReview`
  on iOS (`-DMCE_STORE_REVIEW=ON`), a logged no-op on desktop.
- Runtime UI on phones, step 11b (M-MOBILE, #151): `mce_ui` anchors to the parent, the safe area or the whole
  screen; `ui::compute_ui_scale` and the player's `-ui_scale` size the UI from the display's DPI; scroll views
  (drag with inertia, wheel, clipping, focus into view), 9-slice images, modals, tabs and fit-width grids. The
  authoring values (`mce/ui/types.h`) are reflected, and the MCP server's `refl_describe_component` describes them.
- Languages, step 11a (M-MOBILE, #146): string tables in `assets/loc/<locale>.csv` cook to one `CHNK_STR` each,
  and the player installs a `loc::Localization` resource (`mce/loc/loc.h`) that picks the language from the
  player's saved choice, the device languages and `-default_language`, with plural rules, `{name}` placeholders
  and Turkish-aware upper and lower case. `-language tr` plays in Turkish for one run; the cook warns about keys
  a locale lacks. A font sidecar's `"strings": true` bakes every glyph the tables use (with Turkish case forms),
  and `ship.py` names the phone app per language from each table's `app.name`.
- Game services (M-LIVEOPS step 2, vendor-neutral part): a `.mcservices` file cooks to `CHNK_GSVC` with the
  project's achievements (one-shot or incremental), leaderboards and cloud saves. Game code uses the
  `liveops::GameServices` resource. Unlocks and scores count on the device at once and wait in a saved outbox until
  the platform takes them. Cloud saves are versioned, and a two-device conflict goes to the game (`CloudConflict`,
  `resolve_conflict`) or to a policy. Events enter at a tick start and replays record them.
  `-liveops.provider local` plays the platform with a folder, and `-game_services_test` rehearses it. Game Center
  and Play Games need the Mac and test accounts.
- Remote config (M-LIVEOPS step 3, vendor-neutral part): a `.mcconfig` file cooks to `CHNK_RCFG`, the project's
  defaults and schema. Game code reads `liveops::RemoteConfig` (`get<i64>`, `get<f64>`, `get<bool>`, strings) as a
  world resource. Fetched values are saved and used from the next launch, or at the start of a tick after
  `apply_fetched()`, never mid-tick; replays record every apply. `-remote_config.file <pack>` fetches from a cooked
  pack and `-remote_config.dump 1` prints the values in force. A server fetcher waits for the vendor choice.
- Live services, step 1 (M-LIVEOPS, vendor-neutral part): `mce_liveops`, off unless the host sets
  `PlayerDesc::liveops` (or `-liveops 1`). Crash reports that earlier runs left are sent on the next launch through an
  uploader, `analytics::event(name, params)` (from `mce/gameplay.h`) goes to a backend, and both wait for the
  player's consent (`liveops::set_consent`, the ad network's consent form, or `-liveops.consent`). `-liveops.provider
  local` writes `analytics.jsonl` and `crash_outbox/` in the save folder. New user guide chapter 23, *Live services*.
  The vendor SDK is not wired in yet.
- Purchases and ads, the demo (M-MONETIZE): `samples/shop_demo`, a headless runner with a shop against the fake
  store and ad network (gems and "remove ads" bought, a rewarded continue, interstitials between levels), whose ctest
  covers purchase, cancel, restore, a relaunch that keeps the entitlement and requests no ad, and a recorded run
  replayed to the same hash; its hash is checked across runs and Debug/Release in `local_ci.sh`. New user guide
  chapter 22, *Purchases and ads*: the catalog, game code, consent, the fakes, store declarations and where
  server-side receipt validation plugs in.
- Purchases and ads, step 5 (M-MONETIZE): a non-consumable marked `"removes_ads": true` in the `.mcstore` turns every
  ad off once owned: `Ads::load` / `show` / `show_banner` return 0 without reaching the network, `Ads::removed()`
  says so, a banner on screen is hidden, and a relaunch with it owned never starts the ad network (no consent form).
- Purchases and ads, step 4 (M-MONETIZE): Google Mobile Ads with Google's consent form (UMP) and, on iOS, the
  App Tracking Transparency prompt, behind `mce/platform/ads.h`; `monetize::PlatformAds` is the player's default ad
  network, with Google's test units in debug builds (`-monetize.ads.test`) and real units only from the `.mcstore`,
  whose new `"admob"` object holds the app ids. `Ads::privacy_options_required` / `show_privacy_options` reopen the
  consent form. Games with ad placements get the SDKs stamped into their Android build, and their iOS privacy
  manifest and Info.plist extended; the iOS SDK is linked with `-DMCE_ADMOB=ON`. Not yet run on a device.
- Purchases and ads, step 3 (M-MONETIZE): the phone's own store, Play Billing on Android and StoreKit 2 on iOS,
  behind `mce/platform/store.h`; `monetize::PlatformStore` is the player's default store. `ship.py --target
  android` stamps Play Billing in for games with a `.mcstore`; StoreKit 2 is built with `-DMCE_STOREKIT=ON`. Both
  still wait on a check on a real device or emulator.
- Purchases and ads, step 2 (M-MONETIZE): a fake store and ad network (`mce/monetize/fake.h`, `-monetize.provider
  fake`, outcomes set with `-monetize.fake.*`), `-monetize 1` and `-monetize_test` on `mce_player`, and a
  `player_monetize` test running every outcome in `local_ci.sh`.
- Purchases and ads, step 1 (M-MONETIZE): `mce/monetize/monetize.h` gives games a Store (products, purchase, restore,
  entitlements kept across relaunches) and Ads (rewarded, interstitial, banner) over provider interfaces, with the
  catalog in a cooked `.mcstore`; off unless the host sets `PlayerDesc::monetize`. Real stores and ad networks come
  in later steps; until then purchases fail and ads never fill.
- editor: Align, Distribute and Snap to grid place parents before children, so a selected child no longer ends off its target when its parent moves too (found by new fuzz, M-ALIGN2).
- editor: Batch rename pads a run of more than 16 `#` to its full length (found by a new fuzz, M-BATCHRENAME2).
- editor: loading camera bookmarks skips a line whose number overflows a float instead of storing infinity (found by a new fuzz, M-BOOKMARK2).
- Docs: M-EDITUX2 plan (multi-entity editor commands fuzzed under undo).
- Editor: new fuzz over the multi-entity commands (group, ungroup, align, distribute, flip, snap, match, reset, duplicate-offset) and undo/redo; it found no defect (M-EDITUX2 step 1).
- Docs: M-EDITUX2 record closed (fuzz found no defect).
- editor tests: the multi-entity command fuzz also runs mixed with create, delete, reparent and paste (M-EDITUX3); no defect found.
- editor tests: the multi-entity command fuzz also covers component add/remove, inspector passes, entity moves and gizmo drags (M-EDITUX4); no defect found.
- editor tests: the undo fuzz also reloads the scene file over the history (M-EDITUX5); no defect found.
- editor: `entity_path` (Copy path) no longer repeats entity names when the parent links loop (found by a new fuzz, M-ENTITYPATH2).
- editor: Flip no longer leaves a child in place when it is selected before its parent (found by a new fuzz, M-FLIP2).
- M-GI2 plan (docs only): `docs/milestones/M-GI2.md` plans the irradiance volume's second pass: each probe records how far
  it sees in six directions (a geometry-only capture pass that also draws back faces) and how much of what it sees is the
  inside of something, so `gi_irradiance2` weighs probes by a Chebyshev visibility test and switches off probes buried in
  geometry (no more light leaking through walls thinner than the probe spacing, no more darkening from buried probes);
  probes a little way inside a solid can be moved out of it, and a volume can follow the camera in whole cells, keeping
  the probes it already captured. Opt-in through a kit `GiVisibility3D` component, cvar `r.gi.visibility`; scenes
  without it render as today. `samples/09_openworld` switches over. Steps 50a to 50i. Follow-up of M-VISUAL step 6 and
  M-OPENWORLD-LIGHT.
- M-GI2 50b: `render::GiVolume` carries `visibility`, `relocate`, `max_offset` and `follow` (nothing reads them yet), `gi_texels_per_probe` / `gi_volume_size` widen a probe to 10 texels when one is set, `Forward3DStats` gains four GI stats and `Forward3D` a `GiProbeState` pointer and a defaulted `draw_meshes` parameter. Seam PR, no frame changes.
- M-GI2 50c + 50d: the irradiance volume's per-probe record. New narrow header `mce/render/gi_probes.h` (pure helpers
  `gi_record_at`, `gi_chebyshev`, `gi_lobe_weight`, `gi_dmax`, `gi_relocate`, `gi_follow_origin`, the slot packing, the
  record's constants and `GiProbeState`). A volume with `GiVolume::visibility` stores 10 texels a probe: its fill runs a
  geometry-only vis pass per face (`kGiVisFS`, signed distances, back faces drawn) and `kGiProjectFS` writes the six-lobe
  distance record and the back-face share into texels 4..9; rolling updates leave them bit for bit. Nothing reads the
  record yet (50e), so frames do not change; volumes without the new fields render byte-identically. `kMeshFS` is 3.6 KB
  shorter (GLSL comments moved into C++ comments), leaving room for the visibility lookup.
- M-GI2 50e: the irradiance volume's visibility lookup. A volume with `GiVolume::visibility` now weighs each of a
  point's 8 probes by what the probe can see: per axis, the point's distance along it against the probe's record on
  that side (Chebyshev's bound, cubed, crushed below 0.2), the smallest of the three; a probe that sees mostly back faces
  (a share of 25 % or more: inside a solid or a closed shell) weighs nothing, and a point no probe sees takes the sky's
  ambient. A thin wall no longer leaks a sunlit room's light into a dark one (new golden `gi_thin_wall`), a probe
  buried in a solid or under a street slab no longer darkens what is near it. The record's distances are now taken
  along each lobe's axis (a plane across the axis reads its own distance). Limits: sound for walls across an axis
  (oblique thin walls still leak), openings such as doorways are read as their whole wall, no occlusion in the fade
  band outside the box. New cvar `r.gi.visibility` (default 1; 0 = the plain lookup, the layout and a bake kept, the
  volume refills once) and `Forward3DStats::gi_visibility`. Volumes without the field render byte-identically.
- M-GI2 50f + 50g: probe relocation and the camera-following irradiance volume. With `GiVolume::relocate` a probe
  found inside a large rigid draw's box is captured just outside it (0.1 m past the nearest face, at most `max_offset`
  of a cell, never into another solid; one deeper stays and is classified off), the offset stored in the probe's record
  and read by the lookup; computed on the CPU when the volume fills and for each scrolled-in slab
  (`Forward3DStats::gi_relocated`). Off by default: a hollow mesh (a room) counts as solid at its box. A relocating
  volume with rolling updates fills at runtime (its bake is loaded only without updates, the Low tier). With
  `GiVolume::follow` the volume's box follows the frame's first camera on x and z in whole cells, in world coordinates
  (a floating-origin rebase moves nothing), moving once the camera strays 0.75 cell from its centre (a camera swaying
  across a cell edge does not scroll back and forth): each probe keeps its texture slot (toroidal addressing), a step
  invalidates only the slab that scrolled in (those probes weigh nothing until captured, nearest the camera first,
  sharing the frame's capture budget with the rolling update; `Forward3DStats::gi_scrolled`), a jump of the whole box
  refills. A following volume is filled at runtime (its bake is used only where it does not follow, the Low tier; the
  editor's bake clears `follow`); a later view of the frame neither moves it nor draws with it. `r.gi.visibility 0`
  switches relocation off with the visibility; following stays. Volumes without the fields render byte-identically.
- M-GI2 50h: the irradiance volume's new features are authorable. A new opt-in kit component `GiVisibility3D`
  (`mce/kit/gi_visibility.h`: `enabled`, `relocate`, `max_offset` 0..0.45, `follow_camera`, `bake_format`) on the
  `GiVolume3D`'s entity turns on probe visibility (the 10-texel record), relocation and the camera-following box;
  `Kit3DExtract` copies it onto `render::GiVolume` and widens the off-screen capture reach to the following box. The
  editor's GI bake stamps the record format into the component and a volume ignores a bake of another format. A scene
  without the component hashes, saves and draws exactly as before (`GiVolume3D` is unchanged).
- M-GI2 50i: the `09_openworld` city now carries its irradiance volume. `gen_assets.py` added the volume after the scene file was
  written, so it never reached `city.mcscene`; it is added before the write (still the last entity, no other order moves) with
  `GiVisibility3D` (`relocate`, `follow_camera`): 16 x 3 x 16 probes over 256 x 16 x 256 m, floor 0.5 m above the street, following the
  player in whole cells. The counts come from the capture budget measured in the city (about one probe a frame on a fill or a scrolled-in
  slab). The user guide says what the component does and where it stops (hollow meshes, moving occluders, oblique thin walls, doorways,
  the bake's width and stamp). M-GI2 is done; real-GPU rows A28 to A30 are proposed. The Low tier of the city stays without GI (no bake).
- Editor, M-HARDEN2: the Strings panel no longer reads past the end of a locale row that has a key and no text; a mutation test now covers the recent-files list, camera bookmarks, `.mceproj` and locale tables.
- Editor, M-HARDEN2: a tilemap whose `tile_size` does not fit a float (such as 1e300) keeps the default instead of saving as `inf`; mutation tests now cover the tilemap and terrain document readers.
- Tests, M-HARDEN2: the behaviour-tree, animation-graph and UI-document editors are now fuzzed with mutated files and random edit, save, undo and redo runs (no new bug found).
- Tests: the mixer model's reverb, limiter and duck clears and the timeline editor's set_key_at and remove_track now have their own cases.
- input: `read_bindings` now refuses a number that does not fit its field (a u8 over 255, a u32 over 4294967295, a negative unsigned value, a value of 64 bytes or more) as a bad value, instead of wrapping it to another binding.
- input: `InputScript::parse` and `read_bindings` now refuse a value that is not a finite number (`nan`, `inf`, `1e999`) instead of feeding it to the game as an axis, a scale or a dead zone.
- core: a float convar now refuses `nan`, `inf` and an overflowing number (`1e999`) from the console, the command line and the settings file, and keeps its value.
- tests(liveops): a damaged game services state file (wrong magic, newer version, every cut length, empty) starts empty or keeps what was read.
- Tests: render's `shake_offset` (zero without trauma, trauma² bound, determinism, seed and time sensitivity) and `quality_tier_name` get direct tests.
- Tests: ecs's `to_world` (pose copy, matching matrix, identity compose) and `save::default_root` (per-game MCE folder) get direct tests.
- Tests: core's `StateStack::has_pending`, `mat4_identity`, `Color::to_vec4` and `RingBuffer::size_approx` get direct tests.
- Tests: core's `ConVar::mark_command_line`/`from_command_line` and `crash::add_context`/`remove_context` (the four-writer limit) get direct tests.
- Tests: core's `Application::quit`, `want_quit`, `exit_code` and `on_shutdown` get a direct test (run returns the quit code after one shutdown).
- Tests: input's `write_bindings`/`read_bindings` (round trip, unknown and missing fields, malformed files) and `InputScript::clear_segments` get direct tests.
- Tests: `source_editable` and the tilemap editor's `tile_rect` and `unbind` now have cases.
- Tests: input's `InputSystem::cancel_rebind` and `clear_toggles` get direct tests.
- Tests: the kit's `Rng::next_u32`, `WfcRules::allow_mask` and `camera_blend_weight` have tests of their own (the high half of `next_u64`, the mask against `allows`, the smoothstep and its two edge cases).
- Tests: `bt_key_position` has a test of its own (a vec3 key, an entity key with its entity, and the refusals: unset, number key, bad index, no transform).
- Tests: the name helpers of monetize and liveops (`product_type_name`, `ad_format_name`, their parsers, `store_event_name`, `ad_event_name`, `null_store`/`null_ads`, `config_type_name`, `consent_name`, `game_services_event_name`) have tests of their own.
- Tests: `plural_form_name`, `valid_key`, `valid_utf8` (loc) and `access_role_name` (ui) have tests of their own.
- Tests: `mouse_button_name`, `gamepad_button_name`, `gamepad_axis_name` (input), `rtc_path_name` and `relay_refusal_name` (net) have tests of their own.
- Tests: `seq_after`, `same_transform` and the input packet header (net), `tick_newer` (ecs) and `chunk_version` / `chunk_version_major` (asset) have tests of their own.
- Tests: `skeleton2d_slot_interval` (asset), `bone2d_local` and `bone2d_inverse` (kit) have tests of their own.
- Tests: `utf8_points` and `utf8_prefix` (kit_novel) have tests of their own.
- Tests: asset `submesh_lod_count` and `submesh_lod_first` read the first two reserved words of a submesh.
- Tests: `asset_path_valid`, `relative_asset_path` and `move_asset` (GUID and extension kept, paths leaving assets/ refused) now have cases.
- Tests: kit `equip_slot_tag` names every equipment slot and returns null past the end.
- Tests: physics3d `NavGeometry3D::add_mesh`, `NavMesh3D::set_origin_offset` and `set_agent_params`.
- Tests: physics3d `World3D::set_character_height` and `shift_origin`.
- Tests: scene `SceneStreaming::unload_all` and `update_floating_origin`.
- Tests: platform `Process::read_some`, `base_path` and `preferred_locales`.
- Tests: physics2d `World2D::set_awake`, `each_body` and `set_motor_speed`.
- Tests: audio `set_listeners`, `reverb_allowed` and `stream_busy`.
- Tests: input `touch_held`, `touch_pos`, `mouse_held` and `set_tick_origin_us`.
- Tests: loc `try_text` (hit and miss) and `set_default_locale` as the last fallback.
- Tests: game services catalog `find_achievement`, `find_leaderboard` and `find_cloud_save` (hit, miss, empty).
- Tests: the prefab override field masks, the entity-reference walk, the perf stage names and values, and the 2D editor camera's drag-pan now have cases.
- Tests: ui `find_child`, `first_child`, `next_sibling`, `set_font_role` and `set_blocks_pointer`.
- Tests: net `ByteWriter::append` and `clear`, `ByteReader::read_raw`, `position` and `remaining`.
- Tests: `SimNetwork` `endpoint_count`, `now_ms`, `in_flight`, `conditions` and `SimEndpoint` `index`, `channel_count`.
- Tests: `WebSocketHost::pending_bytes` (queued by send, drained by flush, zero when closed or for an unknown peer).
- Tests: `NavGrid::cell_bounds` and `cell_of_index` (row-major inverse of `index`, bounds on the lattice, outside cells blocked).
- Docs: M-HARDEN3 milestone record (error paths and encode/decode pairs that no test exercises) and its ROADMAP row.
- Tests: `encode_png` / `decode_png` round trip, `image_size`, `decode_png_grey16` and their refusals (M-HARDEN3 step 2).
- Tests: `encode_ui_theme` / `decode_ui_theme` round trip and refusals (M-HARDEN3 step 2).
- Tests: `save_mcperf` / `load_mcperf` round trip through a file and their refusals (M-HARDEN3 step 2).
- Tests: `WebSocketHost` bad description, full client slot, closed host, `broadcast`, ping / pong and the silent-peer timeout (M-HARDEN3 step 4).
- Tests: the animation graph editor's transition selection and `set_transition`, and the UI document editor's `subtree_end` and `is_inside`, now have cases.
- Tests: `Host` unresolvable names, full client slot, Sequenced / Unreliable delivery, `broadcast`, `flush`, `disconnect_now` and simulated latency (M-HARDEN3 step 4).
- Tests: `FileConfigFetcher` with no readable config and a damaged remote config cache (M-HARDEN3 step 4).
- Tests: `GameServices::sign_in`, `show_achievements`, `show_leaderboard` and the no-provider handle (M-HARDEN3 step 4).
- Tests: `to_upper` / `to_lower` for Cyrillic, Greek, Latin Extended-A and malformed UTF-8, and `plural_form` for more languages (M-HARDEN3 step 4).
- Tests: the full input map stack, 3- and 4-byte text input, quadratic / cubic stick curves, `gamepad_axis` on an unknown slot (M-HARDEN3 step 4).
- Tests: `mce_ui` property binding over every numeric width, int and string convar bindings, slider drag and toggle click by pointer, orphan / stray-tab builders, `Builder` style / text_size / nav, `set_scroll` before layout (M-HARDEN3 step 4).
- Tests: `game_services` upload with no local save fails without reaching the provider, `shutdown` stops the provider exactly once (M-HARDEN3 step 4).
- Tests: `remote_config` replay refuses a stream that is not a recording, stops at a cut recording, and an unbound handle answers with the default (M-HARDEN3 step 4).
- Tests: `input_system` mouse-only rebind capture and `cancel_rebind`, `touch_zone` binding held from the touch origin, `Resized` event and the refused zero view size (M-HARDEN3 step 4).
- input: an event with a NaN or infinite coordinate (a bad driver report) is dropped by `InputSystem::push_event` instead of sticking in the pad axes, the mouse delta and the view size; the dropped ones count in `events_ignored`.
- Tests: `EditorSession::autosave_path_for` now has a case for a project path, an absolute path under assets/, an untitled scene, and no project.
- player: `-view.free`, `-safe_area` and `-capture_ticks` refuse a number list that holds nan or inf instead of taking it as a camera or inset value.
- Tests: a relay client that is sent forged or damaged messages (bad member numbers, wrong sizes, unknown channels, torn room lists) keeps its state and its room; no code change.
- Tests: a damaged purchase entitlements file (every cut length, a wrong magic, a count past the data) starts the service with what was read and never grants a product it does not name or a consumable; no code change.
- Tests: the project file picker, the budgets check, the per-target budget overlay, the world-settings entity, gizmo mode labels and `.mcperf` loading now have cases.
- Tests: the 2D skeleton editor's `new_text`, bone selection range, preview time clamp and `animation_length` now have a case.
- Tests: the status effect slot lookup (`status_find`) and the timeline easing curves (`timeline_eased`) now have cases.
- Tests: `SubtitleView` caps `max_lines` at `kMaxSubtitleLines`, shows nothing for 0, and cuts a 400-byte line at its display buffer; new milestone M-HARDEN4 (capacity limits at N-1, N, N+1).
- Steam holds exactly `kMaxCalls` asynchronous calls waiting and refuses the next one (`tests/platform/test_steam.cpp`).
- The audio bridge blends exactly `kMaxSnapshots` mixer snapshots (-15, -16 and -16 dB for 15, 16 and 17 snapshots of -1 dB) (`tests/audio/test_duck_snapshots.cpp`).
- Input action feeds keep exactly `kMaxFeeds` entries (the first ones, in order) and an empty set clears them (`tests/input/test_steam_config.cpp`).
- Test-only: save slot names that overflow the 512-byte path are refused (HARDEN4-13).
- Fix: `save::exists` returns false for a slot name whose path does not fit 512 bytes instead of testing a cut path (HARDEN4-14).
- Fix: `scene::request_load` with a save slot name longer than 63 bytes loads nothing instead of loading the slot its cut name matches (HARDEN4-15).
- Test-only: widget names keep 31 bytes, longer ones are cut (HARDEN4-16).
- Test-only: item id and name at the 63-byte limit cook, one byte more is a cook error (HARDEN4-17).
- Tests: `kMaxTextBytes`, `kMaxTouchPoints` and `kMaxActionLabel` at the limit and one past it (M-HARDEN4 step 2).
- Analytics holds exactly `kMaxParams` params and refuses one more; a crash report of exactly `kMaxReportBytes` is uploaded and one byte more is skipped and kept (`tests/liveops/test_liveops.cpp`).
- The net predictor keeps at most 256 pending inputs (the newest) and clamps `redundancy` to 1..32 per packet (`tests/net/test_prediction.cpp`).
- The audio device accepts exactly `kMaxClips` registered clips and `kMaxHandles` plays in one tick, refusing the next of each; a released clip slot is reusable (`tests/audio/test_device.cpp`).
- The mod resolver loads exactly `kMaxMods` packs and skips the next one with "too many mods", with and without a `load_order.txt` (`tests/asset/test_mods.cpp`).
- The input script parser accepts exactly `kMaxActions` actions on a line and refuses one more; at most `kMaxActions` distinct actions are live on one tick (`tests/input/test_script.cpp`).
- A convex collider holds exactly `kMaxPolygonVertices` points and builds a full hull from 15, 16 or 17 ring points; the 17th is cut, never read (`tests/physics2d/test_collision.cpp`).
- A UI document chunk with exactly `kMaxDocumentWidgets` widgets loads and one more is refused as out of bounds, leaving nothing half loaded (`tests/ui/test_ui_screen_link.cpp`).
- Fix: the items cooker refuses a stat name longer than 31 bytes instead of cutting it, so two long names can no longer merge into one stat (HARDEN5-1).
- Test-only: a scene change to a target past 255 bytes is NotFound and keeps the world (HARDEN5-2).
- Test-only: an input script action name of 31 bytes is kept, 32 is refused (HARDEN5-5).
- ui: `Document::set_action` now refuses an action name of 32 bytes or more and keeps the old one, instead of cutting it to a different action.
- tests(asset): the shader cook at the `kMaxShaderDefines` limit: six defines cook 64 variants, a 24-byte define name is refused.
- tests(asset): the mesh LOD cook at the `kMaxMeshLods` limit: `lod_levels` 3 cooks, 4 and -1 are refused.
- tests(asset): the glTF skin cook at the `kMaxSkinJoints` limit: 0 and 257 joints are refused, 256 passes the count check.
- Test: MeshView::read refuses a forged skin table (257 joints, joints past the table, bad node, bad skin index, vertex joint out of range, cut payloads); no code change.
- Test: editor soak for asset hot reload, 200 edits of a mounted material keep the live allocation count flat; no code change.
- Test: editor soak for play-in-editor start and stop, 100 rounds keep the live allocation count flat; no code change.
- editor: the Hierarchy search filter is fuzzed against a plain model on any parent links, loops included (M-HIERFILTER2).
- Docs, M-JOINT2D: new milestone record and ROADMAP row for 2D joints as components (assessments gap: motor-erisim-bosluklari section 5).
- Physics, M-JOINT2D: new `Joint2D` component (rod, rope, spring, hinge with limit and motor) built on World2D's distance and revolute joints; works from the Inspector, MCP and scene files.
- Physics, M-JOINT2D: the `physics2d_headless` sample gains a hinged plank bridge and a swinging door built from `Joint2D` components; the Inspector ranges for `lower` and `upper` now match the -180..180 the engine accepts.
- Physics, M-JOINT2D: the `Joint2D` header comments for `lower` and `upper` state the -180..180 range.
- Determinism: `Environment3D`, `Foliage3D`, `TerrainFoliage3D` and `ParticleEmitter3D` in `kit3d.h` had 4 bytes of compiler padding each that `World::state_hash` read; a component built as a local and set on an entity could give a flaky hash. They now carry explicit pad fields (sizes and offsets unchanged), and `tests/kit/test_padding.cpp` audits every `kit3d.h` component so a new hole fails the build's tests.
- editor: Match transform (position) no longer leaves a child off the anchor when its parent is matched too (found by a new fuzz, M-MATCH2).
- Movement demo, M-MOVE3D step 6 (SBA-139): `samples/08_movement`, built over MCP alone. `scenes/course` has a humanoid ride a lift, jump a gap inside coyote time and crouch through a tunnel under a spring-arm camera; `scenes/race` has a cart race two AI karts around a nine-waypoint loop with skid reactions. Both replay to the same hash in Debug and Release. `tests/kit/test_move3d_budget.cpp` states the movement budget: 64 characters and 8 vehicles step within 4 ms per tick in optimized builds (0.9 ms measured).
- Docs, M-PHYSDRIVE2D: milestone record for pushing 2D bodies from components (launch velocity, impulse, constant force).
- Physics, M-PHYSDRIVE2D: new `LaunchVelocity2D`, `Impulse2D` and `ConstantForce2D` components push 2D bodies (thrown ball, one-shot push, wind or conveyor force) from the Inspector, MCP and scene files.
- Physics, M-PHYSDRIVE2D: `LaunchVelocity2D` does not fire again after a save is loaded, and a zero `ConstantForce2D` no longer keeps a sleeping body awake.
- editor: the Open Recent list is fuzzed against a plain model, including cap 0 and the save-load round trip (M-RECENT2).
- M-REFLECT2 plan (docs only): follow-up of the screen-space reflections (`docs/milestones/M-REFLECT2.md`, steps 48a to 48f): a roughness-driven cone gather so rough reflections blur instead of fading to the probes, normal-mapped surfaces widened by the map's tilt (the full perturbed-normal prepass is judged too costly and recorded), and the velocity buffer at the hit for moving objects when TAA, motion blur or depth of field already draw it; no new setting, no wide header beyond `forward3d.h` stats.
- M-REFLECT2 48a seam: `Forward3DStats::ssr_blur` and `ssr_motion` (both false, unused until 48c and 48e); the only wide-header edit of the milestone, shipped alone as CLAUDE.md asks.
- SSR roughness blur, M-REFLECT2 steps 48a to 48c: a rough reflecting surface now shows a blurred copy of what the
  screen saw instead of a razor-sharp one. The lit pass gathers 8 taps on a rotated disc of the half-size SSR trace,
  radius `24 * (roughness^2 - 0.01)` half-size texels capped at 8 (`mce/render/ssr_blur.h`, the CPU twin); a missed tap
  lowers the confidence, so a blurred edge fades into the probes, not into black. Roughness at or below 0.1 keeps the
  single sharp tap bit for bit (the `ssr_room` golden is unchanged), as do `r.ssr.blur 0` (new, default 1) and every
  scene with SSR off. Defaults (`ssr_max_roughness` 0.5) are unchanged; a scene that raises it to 0.7 or 0.8 now gets a
  usable rough reflection. `Forward3DStats::ssr_blur` and `ssr_motion` (the latter for step 48e) report what ran.
- SSR on bumpy surfaces and moving hits, M-REFLECT2 steps 48d and 48e. A normal-mapped (or terrain-layer-mapped)
  rough surface now blurs its reflection more where the map tilts the normal: the gather radius adds
  `3 * (1 - dot(mapped, geometric))` to the GGX alpha (`ssr_bump_term`), scaled down under decals, puddles and snow;
  the blend weight keeps the material roughness, so a bumpy floor still reflects, and a surface at or below roughness
  0.1 keeps its single sharp tap. The reflection still follows the geometric normal for where it looks; the bump only
  widens it. Scenes without normal maps are byte-identical. When TAA, motion blur or depth of field already draws the
  velocity buffer, the SSR trace reads it at each hit, so a moving object's reflection shows where the object is
  instead of trailing a frame behind (the velocity pass then records before the trace; its GPU time moves from the
  TAA bucket to the SSR one). `r.ssr.motion 0` (new, default 1) returns the camera-only reprojection;
  `Forward3DStats::ssr_motion` reports when the velocity was read.
- Sample and docs for the second screen-space reflections pass, M-REFLECT2 step 48f. `kit3d_tour` has a `tour_reflect` scene
  (`-scene scenes/tour_reflect.mcscene`, made by `samples/kit3d_tour/gen_reflect.py`): five floor strips from roughness 0.0
  to 0.7 with a pillar behind each, a normal-mapped strip and a mirror strip with a sphere sliding over it, under
  `Environment3D.ssr` with `ssr_max_roughness` 0.8; `-r.quality high` adds TAA, `-r.ssr.blur 0` and `-r.ssr.motion 0` draw it
  without the blur or the velocity read. The user guide (chapter 8.3 cvar table, 8.6 paragraph) documents `r.ssr`,
  `r.ssr.blur` and `r.ssr.motion` and the limits; the milestone is closed.
- editor tests: a fuzz checks diff_scenes against the document bytes, its reversed diff and undo (M-SCENEDIFF2); no defect found.
- editor tests: a fuzz checks find_entities against a plain scan on scenes with missing, self and looping parents (M-SCENEFIND2); no defect found.
- editor: `fix_scene_lint` renames the duplicate names that dropping a missing parent link creates, so one run leaves the scene clean (found by a new fuzz over random broken scenes, M-SCENELINT2).
- editor: `scene_stats` no longer reports a depth above the longest possible chain for a scene whose parents loop (found by a new fuzz, M-SCENESTATS2).
- Luau rotation, M-SCRIPT3 step 1: `mce.rotation3d`, `mce.set_rotation3d` and `mce.look_rotation3d` read, set and aim a 3D body's rotation as
  Euler degrees (pitch, yaw, roll; forward -Z, up +Y), and `mce.teleport3d` takes an optional rotation. No quaternion type is added.
- Named `ScriptVars` slots, M-SCRIPT3 step 10: `mce.field("ScriptVars", "v", 3)` makes a handle to one slot (1-based element of any array field), so a script reads and writes `mce.get(e, COINS)` instead of `v[3]`.
- `mce.near(center, radius, component?, exclude?)`, M-SCRIPT3 step 11: the entities within a radius of a point, nearest first, with no physics world, for pickups, aggro ranges and touch tests.
- `mce inspect <project> --component Type`, M-SCRIPT3 step 12: the live component values of entities after a headless run, as JSON, with no agent (the MCP `run_headless` inspect from a terminal).
- Luau scripts: hidden state is caught at run time, M-SCRIPT3 step 2a. After a script's top level runs, every table its
  `update()` and globals reach is frozen (a write fails at its line, also through an alias, a helper's parameter, a global
  table or a `newproxy` metatable), and the upvalues and buffers it reaches are compared after each `update()`: a change
  disables the script that tick with an error naming what changed. `ScriptBudget::check_state` (default on) switches it.
- Script state check defaults, M-SCRIPT3 step 2b: `-script.state_check` (-1 auto, 0, 1; auto is off only in a shipped game's window), `mce_player -headless` exits 3
  when a script failed, and Luau bytecode carries local and upvalue names (`debugLevel 2`, script importer version 3), so the error says `upvalue 'n'`.
- The cook rejects more hidden state, M-SCRIPT3 step 2c: writes through a local that points into a top-level table, and writes into global tables, now fail at `file:line:col` instead of at run time.
- Dungeon render-counter baseline, M-SCRIPT3 step 3: `projects/Dungeon/perf/counters.json` and the `Dungeon_perf_counters` gpu test (any script project with a
  `perf/counters.json` gets one); `perf_gate.py --player <host>` measures with a project's own host.
- Script guide, M-SCRIPT3 step 4 (blind test): 27.1 no longer says the bare cook writes sidecars (it needs `--adopt`), and 27.7 has a hand-made script-only project (`.mceproj`, scene notes, the raw cook and player commands, where `.mctest` runs).
- Luau noise, M-SCRIPT3 step 5: `mce.make_noise(position, loudness?, source?, team?)` pushes a `kit::Noise`, so a script-only trap or alarm can be heard by perceivers without a C++ component.
- Script docs, M-SCRIPT3 step 6: a new engine reference page `docs/engine/script.md` (surface, `mce.d.luau` as the typed reference, the limits table, known gaps) and a limits note in guide chapter 27.4.
- The perf gate's planted regression (`perf_gate.py --seed`) is now in view whatever the camera does (three 400 m sprites), and script projects with a
  `perf/counters.json` run it as `<Name>_perf_counters_seeded`, M-SCRIPT3 step 7. Dungeon's seeded check passes (draws 2 -> 5).
- Bytecode trust, M-SCRIPT3 step 8 (M-FUZZ decision): `check_walls.py` now fails a new `allow_code = true` mount site or an `add_bytecode` caller outside the game's own pack, the editor's cook, the headless run and the script module; a test pins that a pack mounted without `allow_code` never runs its scripts. Mods, base packs, fetched config and user files stay data-only.
- `mce test <project> [path]`, M-SCRIPT3 step 9: plays a project's `.mctest` scenarios through its MCP server with no agent, prints pass or FAIL with the failed checks and script errors, and exits 1 on a failure or when there are no scenarios.
- A test pins that a `Perceiver` hears a script's `mce.make_noise` (loudness x hearing, own team excluded), M-SCRIPT4 step 1; no engine change.
- A test pins `mce.field(component, field, element)` on an array of four-number fields (Vec4, Color), M-SCRIPT4 step 2; no engine change.
- `ScriptParams` and `mce.param(e, name, default?)`, M-SCRIPT4 step 3: named per-entity constants a scene sets and scripts read (EmberScript's enemy speeds use it).
- `mce.within(min, max, component?, exclude?)`, M-SCRIPT4 step 4: the entities inside a box with no physics world, next to `mce.near`.
- M-SCRIPT4 closed: step 5 (ctest through `mce test`) dropped, `demo_gate.py` keeps running script projects' `.mctest` scenarios from a fresh copy.
- editor: the Back/Forward selection history is fuzzed against a plain model, including the cap and entries that are gone (M-SELHISTORY2).
- editor: Select > Siblings on an id that is gone no longer returns the roots (found by a new fuzz, M-SELRELATED2).
- M-WATER2 plan (docs only): `docs/milestones/M-WATER2.md` plans the water's second pass: it refracts what lies under it
  (this frame's opaque picture, copied before the water draws through the existing transmission copy, bent by the wave
  normals, depth-checked so nothing in front leaks in, and absorbed per channel as the underwater camera does), reflects
  on-screen geometry through a short screen-space trace in the water shader that falls back to today's sky reflection,
  and flows through an opt-in kit `WaterFlow` (direction and speed) that carries the waves, the ripples and the Luau
  `water.height_at` along; cvars `r.water.reflect` and `r.water.refract`, a `tour_river` scene in `kit3d_tour`; steps
  49a to 49h. Follow-up of M-WATER, M-UNDERWATER and M-REFLECT2.
- M-WATER2 49a seam: `render::WaterSurface::flow` (current velocity on world xz, m/s, default zero, clamped to -5..5 with NaN to 0 by `apply_quality`) and `Forward3DStats::water_reflect` / `water_refract` (false); data only, nothing reads them yet. The only wide-header edits of the milestone (`scene3d.h` 222 of 1038 TUs, `forward3d.h` 193), shipped alone.
- M-WATER2 49b-49d: the water reflects and refracts the scene. With the depth read on (waves or foam, and the prepass
  pipelines) and the camera above the level, the main pass breaks before the water and copies the opaque frame into the
  transmission copy (`trans_src_`, bank 7); `kWaterFS` then shows what lies under the water through it (bent by the wave
  tilt, only where the surface found there is behind the water and under its level, absorbed per channel with
  `underwater_sigma`'s formula, ending at the old tint in deep water) and reflects on-screen geometry with a 24-step
  screen-space march against the prepass depth, fading into the sky reflection (a miss is the sky bit for bit). Cvars
  `r.water.refract` and `r.water.reflect` (default 1; 0 = the old water, no pass break); `Forward3DStats::water_refract`
  / `water_reflect` say what ran. Pure helpers in `mce/render/water_optics.h` (`water_refract_offset`,
  `water_refract_accept`, `water_reflect_fade`, `water_flow_cycles`). The six water goldens render with both cvars at 0
  (unchanged files); the new look is pinned by `test_render3d_water_optics_gl`.
- M-WATER2 49e-49f: the water can flow. A new opt-in kit component `WaterFlow` (`mce/kit/water_flow.h`: `enabled`,
  `dir_deg`, `speed` 0..5 m/s, registered by `install_weather`) gives the scene a uniform current: `Kit3DExtract` puts
  its velocity on `WaterSurface::flow` (scaled by the freeze look's speed, so a frozen river stops), and the renderer
  Doppler-shifts every wave and both detail ripples by it, rounded to whole cycles per 64 s so the waves still repeat
  exactly (no shader change). Kit helpers `water_flow_velocity`, `water_flow_cycles`, `water_wave_set_flow` and
  `water_height_at` / `water_normal_at` overloads taking a `const WaterFlow*` keep gameplay on the drawn surface. A
  scene without a `WaterFlow` hashes, saves and draws exactly as before.
- M-WATER2 49g-49h: the current in Luau, and a river to see it all. The `water` table gains `water.set_flow{enabled=,
  dir=, speed=}` (clamped, named errors, nothing written on error, never adds the component), the getters
  `water.flow_enabled()`, `water.flow_dir()`, `water.flow_speed()` and the read-only `water.flow_at(x, z)` (the velocity
  `vx, vz` in m/s; `0, 0` with a `Water` and no `WaterFlow`); `water.height_at`, `normal_at` and `submerged` follow the
  flowing waves when the scene has a `WaterFlow` (bit for bit the kit's flowing helpers). New `kit3d_tour` scene
  `tour_river.mcscene` (from `samples/kit3d_tour/gen_river.py`, no new assets): a channel with a 1.2 m/s current,
  coloured pillars and an arch mirrored in the water and a striped seabed seen through it; tests
  `sample_kit3d_tour_river_headless` and `sample_kit3d_tour_river_gpu` (gpu, slow). The user guide documents
  `r.water.reflect`, `r.water.refract`, the reflection, refraction and current of the water (8.3, 8.6, 9.19l, 9.19m,
  27.3). M-WATER2 is closed.
- Editor, M-ALIGN: Edit > Align lines the selected entities up on the left, middle, right, bottom or top, and distributes three or more evenly; one undo step each.
- M-AMMOPICKUP plan: ammo crates for 09_openworld (`docs/milestones/M-AMMOPICKUP.md`), steps seam, feature, polish.
- Ammo crates (M-AMMOPICKUP 1): `AmmoPickup3D` (rounds, grenades, a cap, a respawn timer), system `kit3d_ammopickup`, event `AmmoPickedUp3D`. Docs: `docs/user-guide/09-physics.md`.
- 09_openworld: five ammo crates on the avenue (30 rounds, one with a grenade, back after 60 s) with an "Ammo" map marker (M-AMMOPICKUP 2).
- M-AMMOPICKUP closed: five ammo crates in 09_openworld; "no ammo pickups" struck through in M-OPENWORLD-GAPS (M-AMMOPICKUP 3).
- Kit (M-AMMOSHOP 1): `AmmoShop3D` sells ammo for cash to a buyer with a `Weapon3D` and a `Wallet3D` standing near it. Record: `docs/milestones/M-AMMOSHOP.md`.
- Kit (M-ARREST): police arrest an offender who stands still within reach at a low wanted level (`Arrested3D`, new `Police3D` fields `arrest_*`). Record: `docs/milestones/M-ARREST.md`.
- Kit (M-ARREST 2): idle police within `Police3D::dispatch_range` of an offender's last known place are sent there, so units with a higher `min_level` arrive as reinforcements. Record: `docs/milestones/M-ARREST.md`.
- Kit (M-ARREST 3): `Police3D::drive_car` drives the unit's `Vehicle3D` at the offender (police cars). Record: `docs/milestones/M-ARREST.md`.
- Kit (M-ARREST 4): `Police3D::drive_car` 2 drives a police car along the `RoadNetwork3D` (quickest lane route to the target) instead of in a straight line; the 09_openworld pursuit cars use it. Record: `docs/milestones/M-ARREST.md`.
- Kit (M-ARREST 5): a driven police car (`drive_car` 1 or 2) that cannot move for 2 s reverses for 1.5 s and tries again; road-driving cars no longer flip the wheel between lock and straight when the route ends off the road (`Police3D` +8 bytes: `stuck_time`, `reverse_left`). Record: `docs/milestones/M-ARREST.md`.
- Kit (M-ARRESTLOSS 1): `Confiscate3D` makes an arrest cost spare ammunition. Record: `docs/milestones/M-ARRESTLOSS.md`.
- Art pass for `09_openworld` (M-OPENWORLD-ART): the buildings are generated per lot with real window scale (bays and floors, shop band, cornice, parapet, setbacks) and PBR facade textures with lit windows (`tools/gen_buildings.py`), trees and bushes are canopies of alpha-masked leaf cards with bark and normal maps (`blender/gen_models.py`, `tools/gen_prop_textures.py`), street props are smooth-shaded. Record: `docs/milestones/M-OPENWORLD-ART.md`.
- Material swatches, M-ASSETLOOK step 1: a `.mcmat` material shows as a lit sphere (base colour, metallic, roughness, emissive; a see-through blend material shows the checker) in the Assets grid and in `asset_thumbnail`, drawn on the CPU.
- Particle swatches, M-ASSETLOOK step 2: a `.mcpart` preset shows in the Assets grid and in `asset_thumbnail` as its emitter run for 1.5 s (the particles at ten instants, older ones fainter), drawn on the CPU.
- Material panel, M-ASSETLOOK step 3: a double click on a `.mcmat` in Assets opens the Material panel (live swatch, parameters, texture slots, Save cooks first, Revert); the form keeps members it does not own.
- Particle panel, M-ASSETLOOK step 4 (closes the milestone): a double click on a particle preset in Assets opens the Particle panel (live swatch, emission, motion and look fields, texture slot, Save cooks first, Revert); `ParticleForm` keeps members it does not own.
- Asset kinds seam, M-ASSETNEW step 1: the table of JSON source asset kinds (extension, format, fields, starter object) moves from the MCP asset tools to editor core (`mce/editor/asset_kinds.h`) so the Assets panel can share it; MCP clients see no change.
- Asset operations, M-ASSETNEW step 2: `create_asset`, `duplicate_asset`, `delete_asset` and `references_to` in editor core make a cooked starter file of any JSON source kind, copy an asset under a fresh GUID (a sidecar source with its own sidecar), delete an asset with its sidecar and list who names it. The Assets panel menu follows in step 3.
- Assets menu, M-ASSETNEW step 3 (closes the milestone): the Assets panel gets a + New button (a starter file of any JSON source kind, cooked before it is written, opened in its panel) and Duplicate and Delete entries in its right-click menu (Delete lists the assets that still name the file).
- Assets panel, M-ASSETREFS: right-click Used by... lists the assets whose files name an asset, and the Unused button lists the assets no asset file names (scenes left out).
- MCP, M-ASSETUSEDBY: new tool `asset_used_by` lists the assets whose files name a given asset (the Assets panel's Used by... for agents).
- M-AURORA plan (docs only): `docs/milestones/M-AURORA.md` adds an opt-in `Aurora` component (a latitude-gated night-sky aurora with pure curtain height, intensity and colour-band helpers) fed to the renderer through a `render::AuroraSky` seam PR, a sky-shader step (Opus-written with independent Opus review, PassU budget checked) with additive animated curtains in the sky pass that the water also reflects, and Luau `weather.set_aurora` for gameplay; steps 16a to 16e. Follow-up of M-NIGHTSKY, which deferred the aurora.
- An opt-in aurora as data, M-AURORA step 16a: the optional `Aurora` component (latitude and its gate, strength, curtain count, base height and span, azimuth and width of the arc, speed, low and high colour, `night_only`) and the pure `aurora_latitude_gate`, `aurora_level`, `aurora_wrap_time`, `aurora_curtain_height`, `aurora_curtain_intensity` and `aurora_band_color` in `mce/kit/aurora.h`. There is no system and nothing is stored; nothing reads it yet (16b to 16d), so existing scenes are unchanged. Guide 9.19n.
- Aurora render data, M-AURORA step 16b (seam): `render::AuroraSky` (`level`, `base_height`, `height_span`, `azimuth`, `half_width_cos`, `curtain_count`, `time`, `speed`, `low_color`, `high_color`, `enabled`) with `Scene3D::set_aurora()` / `aurora()`, the quality field `QualitySettings::aurora` (Low off), `apply_quality(quality, aurora)` with clamping and `azimuth` normalisation, and the convar `r.aurora` (0 = the frame without curtains). Data only: nothing draws or fills it yet (the kit feed is the next 16b PR, the sky shader is 16c).
- Aurora feed, M-AURORA step 16b (kit half): `Kit3DExtract` fills `render::AuroraSky` from the first `Aurora` (level from `aurora_level` with the night sky's night fade and the cloud coverage, arc centre from `azimuth_deg` with 0 = +z counter-clockwise, `time` as the value `set_time` gets in the same extract wrapped with `aurora_wrap_time`; through `apply_quality`); the default (off) carrier with no `Aurora`, `enabled` 0, level 0, an equirect sky texture or non-finite inputs; no other component or `Environment3D` is written. Nothing draws it yet (step 16c).
- Render: the sky pass draws `render::AuroraSky` (`Scene3D::set_aurora()`) as additive, animated aurora curtains over the night sky (`aurora_layer`, shared with the water's reflection), under the clouds and the fog; level 0, `enabled` false and the Low tier draw byte-identical frames, `PassU` grows from 1280 to 1536 bytes (new `p_aurora` .. `p_aurora4`), new goldens `aurora_sky` and `aurora_water`. (M-AURORA 16c)
- Luau aurora, M-AURORA step 16d: `weather.set_aurora{latitude=, gate_low=, gate_high=, strength=, curtain_count=, base_height=, height_span=, azimuth=, width=, speed=, low_color={r,g,b}, high_color={r,g,b}, night_only=, enabled=}` writes the first `Aurora` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not three numbers or a scene without an `Aurora` raises a named error and writes nothing; it never adds the component), the getters (`weather.aurora_latitude()`, `weather.aurora_low_color()` returns `r, g, b`, ...) and the read-only `weather.aurora_gate()` and `weather.aurora_level()` from the kit helpers with the extract's night fade and cloud coverage (0 with no clock unless `night_only` is 0). Typed in `mce.d.luau`, guide 9.19n and 27.3. `samples/12_weather` gains an `Aurora` on its Weather entity (entity count unchanged) and its script walks `latitude` across the gate, logging `aurora:` every 150 ticks.
- M-AURORA step 16e (docs and close): guide sections 9.19n and 8.3 night-sky aurora text, the `12_weather` sample entry and the milestone record; docs only.
- M-BAT planned: dusk bats as an opt-in `Bat` component and one render-side emitter (id 0xFFFF0007), steps 30a to 30d; the milestone record and the ROADMAP row.
- Dusk bats as data, M-BAT step 30a: the optional `DuskBat` component (a warm-season window around the centre 0.375, a manual floor, a dusk band of the night fade, calm-wind range, rate, spawn box, size, lifetime, speed, colour, particle budget, seed, strength) and the pure `dusk_bat_amount` and `dusk_bat_look` in `mce/kit/dusk_bat.h`. There is no system and nothing is stored; nothing reads it yet (30b to 30d), so existing scenes are unchanged; the `12_weather` scene carries a `DuskBat`. Guide 9.19z.
- Dusk bat feed, M-BAT step 30b: `Kit3DExtract` reads the first `DuskBat`, `Season`, `WorldClock`, the night fade, the effective wind and the rain and, at an amount above 0, adds one local alpha-blended `render::ParticleEmitter` from `dusk_bat_look` (id `0xFFFF0007`, a box around the camera, rate and budget scaled by `particle_scale`), counted in `stats_.particle_emitters`; nothing is written, and a scene with no `DuskBat`, `enabled` 0, `strength` 0 or an amount of 0 (midday, deep night, winter, strong wind, rain) renders as before.
- Luau dusk bats, M-BAT step 30c: `weather.set_dusk_bat{enabled=, window_full=, window_end=, manual=, dusk_low=, dusk_high=, wind_calm=, wind_still=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, speed=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `DuskBat` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `DuskBat` raises a named error and writes nothing; it never adds the component), the getters `weather.dusk_bat_<key>()` (`weather.dusk_bat_color()` returns `r, g, b`) and the read-only `weather.dusk_bat_flying()`, the dusk bat amount 0..1 from the kit helper with the season phase of the first `Season` at the first `WorldClock`, the night fade of the `Environment3D` hour, the effective wind (with the gust sway) and the rain of the first `Weather` (the same amount the renderer draws). Typed in `mce.d.luau`. `samples/12_weather` logs `dusk_bat:` every 150 ticks beside `butterfly:`; its expectations move, nothing else.
- M-BAT step 30d: the user guide has a "Bats flit at dusk" paragraph and the milestone and the ROADMAP row are closed.
- Editor, M-BATCHRENAME: Edit > Rename selection... names every selected entity from a pattern (`##` is a number, `*` the old name) in one undo step.
- Tools, M-BENCH: `mce_bench` times ECS iteration, spawn, destroy, add/remove and job dispatch headlessly.
- Tools, M-BENCH: `mce_bench` also times the .mce container (write, open with CRC checks, find by GUID).
- Asset, M-BENCH: ContainerWriter no longer copies its whole buffer per chunk; writing a container is about 8x faster at 1,000 chunks.
- Docs, M-BENCH: milestone closed out; steps 1-3 are done and the `Array::resize` and `ContainerView::find` follow-ups stay as recorded findings.
- Core, M-BENCH: `Array::resize` and `resize_uninitialized` now grow in 1.5x steps like `emplace_back` (exact from empty), so growing a buffer one chunk at a time is linear instead of quadratic.
- Docs, M-BENCH: records why `ContainerView::find` keeps its linear TOC scan.
- M-BIRDFLOCK planned: an opt-in kit `Flock` component (migration-season, twilight and dry-weather strength) drawn as one camera-following alpha-blended particle emitter, steps 26a to 26d; the milestone record and the ROADMAP row.
- Bird flocks at dawn and dusk as data, M-BIRDFLOCK step 26a: the optional `Flock` component (migration windows around the spring and autumn centres, a manual floor, twilight width, rate, spawn box, size, lifetime, speed, heading, colour, particle budget, seed, strength) and the pure `flock_amount` and `flock_look` in `mce/kit/flock.h`. There is no system and nothing is stored; nothing reads it yet (26b to 26d), so existing scenes are unchanged; the `12_weather` scene carries a `Flock`. Guide 9.19x.
- Flock feed, M-BIRDFLOCK step 26b: `Kit3DExtract` reads the first `Flock`, the first `Season` and `WorldClock` (phase), the sun height from the environment (`time_of_day`, else the fixed `sun_direction`) and the rain of the first `Weather` (Rain and Storm only) and, at an amount above 0, adds one local alpha-blended `render::ParticleEmitter` from `flock_look` (id `0xFFFF0005`, in a box `height_m` above the camera following it, no collision), counted in `stats_.particle_emitters`. `Flock`, `Season`, `WorldClock`, `Weather` and every `ParticleEmitter3D` are never written; a scene with no `Flock`, `enabled` 0, `strength` 0 or an amount of 0 (midday, night, rain) adds nothing and renders as before. The Low tier halves the rate and the particle budget. No shader or render-struct change.
- Luau flock, M-BIRDFLOCK step 26c: `weather.set_flock{enabled=, migration_full=, migration_end=, manual=, twilight_width=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, speed=, heading_deg=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `Flock` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `Flock` raises a named error and writes nothing; it never adds the component), the getters `weather.flock_<key>()` (`weather.flock_color()` returns `r, g, b`) and the read-only `weather.flock_flying()`, the flock amount 0..1 from the kit helper with the season phase of the first `Season` at the first `WorldClock`, the sun height of the `Environment3D` and the rain of the first `Weather` (the same amount the renderer draws). Typed in `mce.d.luau`. `samples/12_weather` logs `flock:` every 150 ticks beside `dust:`; its expectations move, nothing else.
- M-BIRDFLOCK done: the user guide gets "Flock crosses." in `08-3d.md` (the opt-in `Flock` component, drawn as one camera-following alpha-blended particle emitter in the migration seasons at dawn and dusk, with the Luau `weather.set_flock` API from 9.19x); the milestone record is closed with follow-ups.
- M-BUTTERFLY planned: an opt-in kit `Butterfly` component (summer-window, daylight, calm-wind and dry-weather strength) drawn as one camera-following alpha-blended particle emitter, steps 27a to 27d; the milestone record and the ROADMAP row.
- Summer butterflies as data, M-BUTTERFLY step 27a: the optional `Butterfly` component (a summer window around the centre 0.375, a manual floor, minimum daylight, calm-wind range, rate, spawn box, size, lifetime, speed, lift, colour, particle budget, seed, strength) and the pure `butterfly_amount` and `butterfly_look` in `mce/kit/butterfly.h`. There is no system and nothing is stored; nothing reads it yet (27b to 27d), so existing scenes are unchanged; the `12_weather` scene carries a `Butterfly`. Guide 9.19y.
- Butterfly feed, M-BUTTERFLY step 27b: `Kit3DExtract` reads the first `Butterfly`, the first `Season` and `WorldClock` (phase), the night fade of the day clock, the effective wind and the rain of the first `Weather` (Rain and Storm only) and, at an amount above 0, adds one local alpha-blended `render::ParticleEmitter` from `butterfly_look` (id `0xFFFF0006`, a low box `box_xz_m` by `height_m` centred on the camera following it, no collision), counted in `stats_.particle_emitters`. `Butterfly`, `Season`, `WorldClock`, `Weather` and every `ParticleEmitter3D` are never written; a scene with no `Butterfly`, `enabled` 0, `strength` 0 or an amount of 0 (winter, night, strong wind, rain) adds nothing and renders as before. The Low tier halves the rate and the particle budget. No shader or render-struct change.
- Luau butterfly, M-BUTTERFLY step 27c: `weather.set_butterfly{enabled=, window_full=, window_end=, manual=, min_daylight=, wind_calm=, wind_still=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, speed=, lift=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `Butterfly` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `Butterfly` raises a named error and writes nothing; it never adds the component), the getters `weather.butterfly_<key>()` (`weather.butterfly_color()` returns `r, g, b`) and the read-only `weather.butterfly_flying()`, the butterfly amount 0..1 from the kit helper with the season phase of the first `Season` at the first `WorldClock`, the night fade of the `Environment3D` hour, the effective wind (with the gust sway) and the rain of the first `Weather` (the same amount the renderer draws). Typed in `mce.d.luau`. `samples/12_weather` logs `butterfly:` every 150 ticks beside `flock:`; its expectations move, nothing else.
- M-BUTTERFLY done: the user guide gets "Butterflies flutter." in `08-3d.md` (the opt-in `Butterfly` component, drawn as one camera-following alpha-blended particle emitter on calm, dry summer days, with the Luau `weather.set_butterfly` API from 9.19y); the milestone record is closed with follow-ups.
- Editor, M-CAMBOOKMARK 1: `CameraBookmarks` stores nine viewpoints (the 2D and the orbit camera per slot) and saves them as text; the Ctrl+1..9 / 1..9 keys follow.
- Editor, M-CAMBOOKMARK 2: Ctrl+1..9 stores the viewport's camera (2D and orbit) in a bookmark slot and 1..9 flies back to it; View > Camera bookmarks lists them; the slots are kept per project in `.mce/camera_bookmarks.txt`.
- editor: fuzz tests for the orbit camera and Make names unique (M-CAMNAMEFUZZ); no defect found.
- Kit (M-CARJACK 1): `CarOwner3D` on a car makes the first boarding by a rider with a `Wanted3D` a crime. Record: `docs/milestones/M-CARJACK.md`.
- Kit (M-CARJACK 2): `CarOwner3D.needs_witness` makes a car theft count only when a police unit sees the car; new `crime_seen`. Record: `docs/milestones/M-CARJACK.md`.
- Kit (M-CARWRECK): a dead car (`Health3D::dead` with a `Vehicle3D`) is a wreck: input off, throttle zero, handbrake on, AI drivers let go (`kit_wreck`). Record: `docs/milestones/M-CARWRECK.md`.
- Sample (M-CARWRECK 2): `09_openworld` cars have `Health3D` and `ImpactDamage3D` (crashes wear them down, a dead car is a wreck; traffic wrecks are cleared after 10 s), the cars the player can take also carry `VehicleRam3D`. Record: `docs/milestones/M-CARWRECK.md`.
- Tests (M-CARWRECK): a scenario test drives a car into a wall (crash damage, wreck, driver hurt) next to the existing GTA-slice test.
- Sample (M-CARWRECK 3): the four `09_openworld` police cars take crash damage like other cars (a wrecked one stops chasing). Record: `docs/milestones/M-CARWRECK.md`.
- Docs (M-CASH 0): milestone for money in the GTA slice (wallet, cash drops, fines). Record: `docs/milestones/M-CASH.md`.
- Kit (M-CASH 1): `Wallet3D`, `CashDrop3D` (a kill pays the killer), `CashChanged3D`, `give_cash` / `take_cash`. Record: `docs/milestones/M-CASH.md`.
- Kit (M-CASH 2): waking up busted or wasted costs a fine from the player's `Wallet3D` (`Respawn3D::fine_busted` / `fine_wasted`) and shows "-$N". Record: `docs/milestones/M-CASH.md`.
- Kit (M-CASHPICKUP 1): `CashPickup3D` pays the first wallet holder that touches it, once or on a respawn timer. Record: `docs/milestones/M-CASHPICKUP.md`.
- M-CAUSTICS plan and seam (step 52a): `docs/milestones/M-CAUSTICS.md` plans animated sun caustics, the moving web of
  refracted light on whatever lies below a water plane, as a post pass on the HDR frame (own shader, the lit shaders are
  not touched). This step adds only the data: `render::Caustics` in `PostFx` (off by default), the
  `Forward3DStats::caustics` fields, `QualitySettings::caustics` / `caustics_octaves` (off on Low, 2 octaves on Medium,
  3 on High), the saved cvar `r.caustics` and the `apply_quality` clamps. Nothing draws yet; every frame is as before.
- Caustics pass, M-CAUSTICS step 52b: with `PostFx::caustics.enabled` (after `apply_quality`), a drawn water plane
  (`WaterSurface` on) and the sun at least about 1 degree up, Forward3D adds the sun's moving web of refracted light to
  the opaque pixels below the water plane (a sea floor, a pool bottom, the submerged part of a pier), right after the
  cloud shadows and before the sun shafts, the flare and the underwater composite (after TAA and the exposure histogram,
  so the web never enters the TAA history or pumps the exposure). One fullscreen pass (`kCausticsFS`, its own shader and
  its own `CausticsU` block; the lit shaders are not touched) rebuilds each pixel's position from the half-resolution
  opaque prepass, follows the sun up to the wave-free plane (`level_y`, inside the drawn water square) and reads a
  procedural web there: 2 (Medium) or 3 (High) octaves of a cellular "ridged" noise on an integer hash, its feature points
  moving on closed loops driven by a clock that is wrapped as whole ticks before it becomes a float, so the web repeats
  exactly every 4 s / `speed` and never drifts with a long session. The light added is sun colour * intensity *
  strength * the sun's share of the light * pattern * exp(-absorption * the sun's path in water) * a depth falloff (in
  over the first 0.25 m, out toward `max_depth`) * the sun-elevation fade, dimmed by the fog the pixel went through (the
  exp² fog, counted twice when seen through the water as the frame does, or the volumetric fog's transmittance read from
  its volume). Seen
  from above, the light also passes the water as the water shader lets the floor through (1 - Fresnel and the water's
  own per-channel extinction from `shallow_color` / `depth_scale_m` along the view path), and it is added only where the
  water shows what lies under it (the M-WATER2 refraction: waves or foam, and the prepass); calm, foamless water seen from
  above is an opaque tint, and the pass records nothing then. The web is anchored to the world (the camera's world
  position is folded into the pattern's period on the CPU in f64), so it stays on the floor as the camera moves and a
  floating-origin rebase leaves it in place. It draws with the camera above the water and under it (the underwater
  composite follows). New `mce/render/caustics.h` holds the CPU twin (`caustics_phase`, `caustics_offset`,
  `caustics_pattern`, `caustics_transmission`, `caustics_term`, the fades, `caustics_gate`); the shader is tested
  against it. Fills `Forward3DStats::caustics` / `caustics_strength`; new golden `caustics`. The setting off, the Low
  tier, `r.caustics 0`, no water, opaque water seen from above, a sun under the fade band, below the horizon or NaN, no
  sun light, an orthographic view and render-to-texture views record nothing, and the pass only adds light, so a frame
  without it is unchanged bit for bit (every existing golden is unchanged). Limits: the pattern is procedural (it does
  not follow the waves), the plane ignores the swell, the web is added where the floor lies rather than where the
  refraction shows it (the refraction's offset is small), it is not darkened by cloud shadows, a change of `speed` jumps
  the web's phase, the
  pass needs the prepass pipeline (SSAO, SSR, contact shadows or the edge outline on at startup), and a silhouette pixel
  takes its half-resolution block's sample.
- Caustics kit component, M-CAUSTICS step 52c: the opt-in `Caustics3D` (`mce/kit/caustics.h`: `enabled`, `strength` 1
  (0..4), `scale` 2 m (0.25..16), `speed` 1 (0..4), `absorption` 0.15 per m (0..4), `max_depth` 30 m (0.5..200);
  explicit pad, no system, nothing stored or hashed), registered next to `CloudShadow3D` in `install_kit3d` and in the
  editor, `mce_mcp` and `mce_cook` component lists. `Kit3DExtract` feeds `PostFx::caustics` from the first enabled one by
  entity index through `apply_quality` (so the Low tier, `r.caustics 0` and the clamps apply, NaN falls back to the
  default), and only in a frame whose extract set an enabled water plane (a `Water`, enabled, with a finite level, and
  `r.water` on); the water plane, the sun and the clock come from the scene itself. A scene without the component, with
  `enabled` 0 or without water renders and hashes as before.
- Caustics Luau, sample and docs, M-CAUSTICS step 52d: the Luau `weather.set_caustics{strength=, scale=, speed=,
  absorption=, max_depth=}` with the getters `weather.caustics_strength()`, `caustics_scale()`, `caustics_speed()`,
  `caustics_absorption()` and `caustics_max_depth()` over the first `Caustics3D` (named errors, each value clamped to the
  field's range, nothing written on an error, `enabled` not settable), typed in the Luau definitions; the
  `tour_caustics` scene in `kit3d_tour` (a shallow pool with a sand floor and three rocks standing half out of the water
  under a high sun; `gen_caustics.py`, headless test and High-tier GPU capture; `-r.caustics 0` draws it without the
  web), and the user guide (the caustics item and the `PostFx` row in 8.6, the scripting table in 27.3, the
  `kit3d_tour` row in 18).
- Caustics look, M-CAUSTICS after step 52d: the web now follows how squarely a surface faces the sun (the prepass's
  normal, relative to a flat floor: a floor gets all of it, a steep wall, a face turned away from the sun or lit edge-on
  none), so steep submerged walls no longer show stretched white streaks; the light is added in the surface's own colour
  (`caustics_composite`: the pixel's chroma times the light's luma), so on sand it reads as warm sunlight rather than
  white lines; and its lines have a softer falloff (1 - smoothstep(0, 0.16, F2 - F1), no longer squared). The CPU twin has
  `caustics_facing` and `caustics_composite`, and `caustics_term` takes the surface normal; golden `caustics`
  regenerated. The `tour_caustics` sample uses strength 1.2 (the default stays 1).
- Caustics through the water, M-CAUSTICS step 52f: with the camera above the water the web is now drawn into the copy of
  the opaque frame that the water refracts (in place of the plain copy, before the water draws), so the water shows it
  exactly as it shows the floor: bent by the waves, weighted by its own Fresnel on the wave normal, its colour along the
  view path, its foam and its reflection. This fixes the light-blue fringe the real-GPU round r12 found where the water
  reflects a dark wall next to refracted sand, and the bright streaks on the shaded underwater sides of rocks (the old
  post pass weighted the light by a flat plane's Fresnel at the pixel's own floor point). Under the water the pass stays
  a post pass after TAA. No new target; `kCausticsFS` is smaller (`CausticsU` 10 vec4, the water's extinction and
  reflectivity gone), `kMeshFS`, `kTerrainFS`, `kWaterFS` and `PassU` untouched. The CPU twin's `caustics_term` no
  longer applies a water transmission (`caustics_transmission`, `caustics_through_water`, `caustics_water_sigma` and the
  `vol_surface` argument removed); golden `caustics` regenerated (gl, sdlgpu).
- Kit (M-CHOPSHOP 1): `ChopShop3D` buys a stolen car from its driver and destroys it (`CarSold3D`). Record: `docs/milestones/M-CHOPSHOP.md`.
- Content: kenney.nl now hands out a short-lived signed link per download, so the six Kenney packs in
  `content/ledger.json` are `manual`: download the zip from the pack's page and pass it with
  `mce content add <pack> <project> --file <zip>` (the pinned SHA-256 still checks it). `mce content` now refuses a
  download that comes back as a web page and says so, instead of reporting a hash mismatch. Also fixes a dangling
  `string_view` in the scene lint test that AddressSanitizer caught (the integration run had been red since #781).
- Build: the stb_vorbis translation unit is compiled with `-fno-sanitize=shift`. stb shifts a packet's end marker
  (-1) left while reading a truncated Ogg header, which UBSan reports in C; the ASan stage's chunk fuzz reached it
  once new sound clips joined its corpus. AddressSanitizer still covers the decoder.
- CI: GitHub Actions is back now that the repository is public (standard hosted runners are free there). `.github/workflows/ci.yml` runs `scripts/ci/local_ci.sh --task` on PRs into `master`; `.github/workflows/integration.yml` runs the full matrix on `master` on a schedule, caches ccache with `actions/cache`, and pushes `ci/regen-<sha>` for stale generated files. `scripts/ci/local_ci.sh` stays and remains the gate until the Actions runs are proven green.
- CLAUDE.md: CI section describes the master branch and the GitHub Actions workflows.
- CI scripts: `local_ci.sh`, `premerge.py`, `include_fanout.py`, `integration_run.sh` and `bump_version.py` use `origin/master` as the default base branch (was `origin/dev_claude`).
- Docs: README, CONTRIBUTING.md and VERSIONING.md name `master` as the integration branch (the `dev_claude` branch is gone); the agentgate and CI workflows target `master` only.
- CI: the Integration workflow runs clang-tidy over the whole tree (`--tidy-all`; without it the stage was scoped to an empty diff and checked nothing), and `tests/editor/test_scene_editing.cpp` includes `<algorithm>` so the clang Release tree builds with libstdc++ 14.
- Fixed the two red jobs of the second Actions integration run: `Equipment` had four bytes of uninitialised tail padding that `World::state_hash` hashed (the inventory determinism test failed under clang Release), and `stb_vorbis_impl.c` now carries the NOLINT clang-tidy needs for its single-file include.
- Fixed the `Equipment` padding again: removing `damage_applied` on master left four implicit bytes next to the explicit `pad_`, so the clang Release inventory determinism test failed in the third Actions integration run; `pad_` is now two words and a `static_assert` guards against implicit padding.
- CI: `local_ci.sh` test chunks select by position in the filtered list, so no test is skipped or run twice and the last chunk no longer fails with "No tests were found".
- M-CIRRUS plan and seam (step 53a): `docs/milestones/M-CIRRUS.md` plans a second, high, thin cloud layer of cirrus
  streaks above the M-CLOUDS layer, drawn in the sky shader. This step adds only the data: `render::Cirrus`
  (`coverage`, `density`, `scale_m`, `stretch`, `speed`, `wind_dir`, `height_m`, `enabled`; coverage 0 = off) with
  `Scene3D::set_cirrus()` / `cirrus()`, the quality field `QualitySettings::cirrus` (Low off), the saved convar
  `r.cirrus` and `apply_quality(quality, cirrus)` with clamping. Nothing draws or fills it yet; every frame is as before.
- M-CIRRUS sky shader (step 53b): the sky now draws `render::Cirrus` as high, thin cirrus streaks on a plane 9 km up,
  combed along `wind_dir` (`stretch` times longer along the wind than across it), with fine curved fibres, soft edges,
  an opacity of at most 0.5 and a fade into the horizon haze. The streaks drift with the scene clock, sit behind the
  low cloud layer, catch silver light near the sun and stay lit and pink after sunset while the low layer has gone
  dark; the water reflects them. `PassU` takes two of its three free `vec4` (`p_cirrus`, `p_cirrus2`, size unchanged).
  The CPU twin of the layer is `mce/render/cirrus.h`. Coverage 0 (the default), `enabled` false, the Low tier and
  `r.cirrus 0` draw every frame exactly as before; the IBL, reflection probes and cloud shadows do not see the layer.
- Cirrus kit component and Luau, M-CIRRUS step 53c: the opt-in `Cirrus` component (`mce/kit/cirrus.h`, one per scene,
  registered by `install_weather`, no system, nothing stored: `strength`, `fair_coverage`, `front_coverage`, `density`,
  `scale_m`, `stretch`, `speed_scale`, `height_m`) and the pure helper `cirrus_coverage(cirrus, weather, day_fraction)`:
  the cover goes from fair toward front while a change of weather is pending or fading in, drops under a heavy overcast,
  and varies slowly from day to day from a hash of the `WorldClock` day (no `sin()`; `strength` 0 is exactly 0, NaN falls
  back to the defaults). `Kit3DExtract` feeds `render::Cirrus` from it (the first `WindDirection`'s heading, the drift
  from `Weather.wind * speed_scale`) through `apply_quality`, so the Low tier and `r.cirrus 0` switch it off; a scene
  without a `Cirrus` renders as before. Luau: `weather.set_cirrus{strength=, fair_coverage=, front_coverage=, density=,
  scale=, stretch=, speed_scale=, height=}`, the getters `weather.cirrus_strength()` and so on, and the read-only
  `weather.cirrus_coverage()` (named errors, each value clamped to its range, nothing written on an error), typed in the
  Luau definitions; the user guide (8.5, 27.3).
- Cirrus sample and docs, M-CIRRUS step 53d (closes the milestone): `samples/12_weather` carries a default `Cirrus` on its
  Weather entity (the entity count stays 14) and its script logs `cirrus:` (strength, `weather.cirrus_coverage()` and the
  plane height) every 150 ticks, pinned in `weather_test.cmake`; no other sample moves. The user guide's sky section (8.5)
  now says what the layer is, its defaults, that the Low tier turns it off and why it has no cloud shadow and is not in the
  IBL; 27.3 and the samples table (18) point at the sample. The M-CIRRUS record and ROADMAP row are done.
- CI: `local_ci.sh --task` no longer fails when the GPU smoke subset matches no registered test (a tree without `MCE_GPU_TESTS`).
- M-CLOUDS milestone record (a procedural cloud layer in the sky that follows the weather and the wind direction, opt-in), planned in `docs/milestones/M-CLOUDS.md`.
- Cloud layer render data, M-CLOUDS step 9a: `render::Clouds` (`coverage`, `density`, `scale_m`, `speed`, `wind_dir`, `height_m`, `enabled`) with `Scene3D::set_clouds()` / `clouds()`, the quality field `QualitySettings::clouds` (Low turns it off), `apply_quality(quality, clouds)` with clamping and the convar `r.clouds` (0 = the cloudless frame). Data only: nothing draws it yet (the sky shader is step 9b, the kit component step 9c).
- Render: the sky pass draws `render::Clouds` (`Scene3D::set_clouds()`): a camera-relative cloud plane `height_m`
  above the camera, three octaves of periodic integer-hash value noise with `scale_m` cells thresholded by
  `coverage`, opacity from `density`, drifting along `wind_dir` at `speed` times 10 m/s on the scene clock, lit by
  the frame's sun and sky ambient (sun side brighter, a rim near the disk, a darker base under a thick deck), faded
  into the horizon haze; a cloud in front of the sun dims its disk. New pass uniforms `p_cloud` / `p_cloud2`
  (written only when coverage > 0 and `enabled`; the drift is wrapped in f64 on the CPU, so the clock never costs
  precision). Main pass only (probes, IBL and GI captures stay cloudless). Coverage 0, the Low tier and `r.clouds 0`
  draw byte-identical frames (every existing golden unchanged). New golden `cloud_sky`. (M-CLOUDS 9b)
- Cloud layer in the kit, M-CLOUDS step 9c: new `CloudLayer` component (`mce/kit/cloud_layer.h`, one per scene: `strength` 1, `fair_coverage` 0.35, `overcast_coverage` 0.9, `scale_m` 900, `speed_scale` 1, `height_m` 2000, all saved, no system), registered by `install_weather`. `Kit3DExtract` hands the scene `render::Clouds` (coverage blends from `fair_coverage` to `overcast_coverage` by the `Weather` kind and intensity, times `strength`; speed = `Weather.wind` x `speed_scale`; drift along the first `WindDirection`, +x without one; through `apply_quality`) only when it has a `Weather` and a `CloudLayer`; every other scene keeps coverage 0 and its state hash is unchanged. User guide 9.19e.
- Luau clouds and the weather sample's cloud layer, M-CLOUDS step 9d (milestone closed): `weather.cloud_strength()`, `weather.cloud_fair_coverage()`, `weather.cloud_overcast_coverage()`, `weather.cloud_scale()`, `weather.cloud_speed_scale()` and `weather.cloud_height()` read the first `CloudLayer` (`mce/kit/cloud_layer.h`) and `weather.set_clouds{strength=, fair_coverage=, overcast_coverage=, scale=, speed_scale=, height=}` writes it. Every key is optional and values are clamped to the component's Range; an unknown key, a non-number (NaN included) or a scene without the component (or a world without weather) raise a named Luau error and write nothing. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Weather entity carries a `CloudLayer` (the defaults) and the script logs `clouds:` every 150 ticks (entity count stays 12). The scene's state hash changes (600 ticks 920e9e2e1157f8aa, 2700 ticks 4e5789623bb60c82, each identical on two runs of the built `mce_player`); `CloudLayer` leaves `sample_coverage.allow`. User guide 9.19e, 18 and 27.3.
- M-CLOUDSHADOW plan (docs only): `docs/milestones/M-CLOUDSHADOW.md` plans drifting cloud shadows on the ground. A post
  pass on the HDR frame rebuilds each pixel's world position from the prepass depth, follows the sun to the sky layer's
  cloud plane and reads the sky's own noise and wind drift there, so the patches of shade match the clouds overhead and
  move with them; the lit shaders are not touched. Opt-in through a kit `CloudShadow3D` (needs a `CloudLayer`), cvar
  `r.cloud_shadows`, off on Low; scenes without it render as today. Steps 51a to 51f. Follow-up of M-CLOUDS and
  M-SUNSHAFTS.
- Cloud shadows seam, pure helpers and quality, M-CLOUDSHADOW steps 51a and 51b: `render::CloudShadow` (`enabled` off by default, `strength`, `softness`) and `PostFx::cloud_shadow` in `scene3d.h`, `Forward3DStats::cloud_shadow` / `cloud_shadow_strength`, the private `cloud_shadow_pipe_` (released in `shutdown`) and the `record_cloud_shadow` declaration in `forward3d.h`; `mce/render/cloud_shadow.h` (`cloud_shadow_point`, `cloud_shadow_drift`, `cloud_noise`, `cloud_density` as the CPU twin of the sky's cloud noise, `cloud_shadow_factor`; narrow header, no `scene3d.h`), `QualitySettings::cloud_shadows` (off on Low) and `cloud_shadow_octaves` (0 / 2 / 3), the convar `r.cloud_shadows` (0 = the frame without the pass) and the `PostFx::cloud_shadow` clamps (NaN to the default) in `apply_quality(quality, shadows, post)`. Nothing draws it yet (the pass is 51c), every frame is unchanged.
- Cloud shadows pass, M-CLOUDSHADOW step 51c: with `PostFx::cloud_shadow.enabled` (after `apply_quality`), a sky cloud layer with coverage and the sun at least about 1 degree up, Forward3D darkens the ground, buildings and other opaque geometry under the sky's clouds right after the exposure histogram and before the sun shafts (after TAA, depth of field and motion blur, so the shade never enters the TAA history or pumps the exposure). One fullscreen pass (`kCloudShadowFS`) rebuilds each pixel's camera-relative position from the half-resolution opaque prepass, follows the sun to the cloud plane and reads the sky's own noise there (the same `p_cloud` / `p_cloud2` values and the same integer-hash noise as the sky, shared through `MCE_GLSL_CLOUD_NOISE`; 2 octaves on Medium, 3 on High), then multiplies the pixel by `cloud_shadow_factor` (1 - strength * density * sun share * the elevation fade); under the exp² fog only the surface part of the pixel is shaded (`cloud_shadow_shade`, exact for the main pass's src = s T + fog (1 - T)), and the new `cloud_shadow_fog_visibility` and `cloud_shadow_perspective` helpers give the fog share and the view gate. The new `cloud_shadow_sun_share(sun_color, intensity, ambient_sky)` in `mce/render/cloud_shadow.h` gives the sun's share of the light (S / (S + A) of the sun's and the sky ambient's luma), so a dim or dusk sun casts shallower shade. Sky pixels are untouched, the patches drift with the clouds' wind and clock, a floating-origin rebase changes nothing, and the shade fades out over the underwater crossing band; fills `Forward3DStats::cloud_shadow` / `cloud_shadow_strength`. The setting off, the sky pass off (`Sky::enabled` false), the Low tier, `r.cloud_shadows 0`, no coverage or the layer off, a sun under the fade band or below the horizon, an orthographic view and render-to-texture views record nothing, so the frame is unchanged bit for bit (every existing golden is unchanged). Limits: the pass needs the prepass pipeline (SSAO, SSR, contact shadows or the edge outline on at startup; one log warning otherwise); transparent surfaces and water get the shade of what the prepass saw behind them (or none); a silhouette pixel takes its half-resolution block's sample (the prepass depth is point sampled, and the pass runs after depth of field and motion blur, so blurred pixels take the sharp prepass's shade); the sun's share reads the light's sky ambient only, not the IBL or probe ambient, so under a bright IBL sky the shade is somewhat deeper than the light split warrants.
- Cloud shadows kit, Luau, sample and docs, M-CLOUDSHADOW steps 51d to 51f: the opt-in `CloudShadow3D` component (`mce/kit/cloud_shadow.h`: `enabled`, `strength` 0.6, `softness` 0.3; registered next to `SunShafts3D`; `Kit3DExtract` feeds `PostFx::cloud_shadow` through `apply_quality`, so the tiers, `r.cloud_shadows` and the clamps apply, and it only has an effect where the scene has a `CloudLayer` and the sky layer; a scene without it renders and hashes as before), the Luau `weather.set_cloud_shadow{strength=, softness=}` with the getters `weather.cloud_shadow_strength()` / `weather.cloud_shadow_softness()`, the `tour_cloudshadow` scene in `kit3d_tour` (`gen_cloudshadow.py`, headless test and GPU capture), and the user guide; M-CLOUDSHADOW is done.
- `tour_cloudshadow` tuning (M-CLOUDSHADOW): a wide `field_wide` terrain in light sand (the 80 m plate was smaller than a cloud patch), 60 m cloud cells, a stronger sun over a dimmer ambient and a steeper camera, so the drifting patches of shade are unmistakable in the capture; the entity set is unchanged (14).
- M-COLDBREATH plan: an opt-in `ColdBreath` component for winter breath puffs in front of the camera as one render-side emitter (steps 34a to 34d); nothing is built yet.
- Cold breath as data, M-COLDBREATH step 34a: the optional `ColdBreath` component (a winter window around the winter centre that wraps across phase 0/1, a settled-snow-cover gate, a calm-wind gate, a manual floor, rate, mouth offsets, size and growth, lifetime, speed, lift, colour, particle budget, seed, strength) and the pure `cold_breath_amount` and `cold_breath_look` in `mce/kit/cold_breath.h`. There is no system and nothing is stored; nothing reads it yet (34b to 34d), so existing scenes are unchanged; the `12_weather` scene carries a `ColdBreath`. Guide 9.19zc.
- Cold breath feed, M-COLDBREATH step 34b: `Kit3DExtract` reads the first `ColdBreath`, `Season`, the year phase, the settled `SnowCover` (cover times strength) and the wind and, at an amount above 0, adds one local alpha-blended `render::ParticleEmitter` from `cold_breath_look` (id `0xFFFF000A`, a point at the camera plus forward times `mouth_forward` minus up times `mouth_down`, direction the view forward with the look's lift, rate and budget scaled by `particle_scale`), counted in `stats_.particle_emitters`; nothing is written, and a scene with no `ColdBreath`, `enabled` 0, `strength` 0 or an amount of 0 renders as before.
- Luau cold breath, M-COLDBREATH step 34c: `weather.set_cold_breath{enabled=, window_full=, window_end=, manual=, cover_low=, cover_full=, wind_calm=, wind_still=, rate=, mouth_forward_m=, mouth_down_m=, size_m=, grow=, lifetime_s=, speed=, lift=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `ColdBreath` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `ColdBreath` raises a named error and writes nothing; it never adds the component), the getters `weather.cold_breath_<key>()` (`weather.cold_breath_color()` returns `r, g, b`) and the read-only `weather.cold_breath_active()`, the breath amount 0..1 from the kit helper with the first `Season` at the `WorldClock`'s day and hour, the first `SnowCover`'s cover times strength and the effective wind of the first `Weather` (the same amount the renderer draws; the breath does not use the sun, so there is no known difference). Typed in `mce.d.luau`. `samples/12_weather` logs `cold_breath:` every 150 ticks beside `midge:`; its expectations move, nothing else.
- M-COLDBREATH step 34d: the user guide has a "Cold breath" paragraph and the milestone and the ROADMAP row are closed.
- Docs (M-CONTACTEVENTS): design for 3D contact events (Jolt listener, `ContactBegin3D`, impact damage), five stacked steps. Record: `docs/milestones/M-CONTACTEVENTS.md`.
- Physics (M-CONTACTEVENTS 1): `ContactEvent3D`, `World3D::set_contact_events` / `contact_events` and `max_contact_events_per_tick` declared (seam; the listener follows). Record: `docs/milestones/M-CONTACTEVENTS.md`.
- Physics (M-CONTACTEVENTS 2): the Jolt contact listener fills `World3D::contact_events()` (sorted by pair, one per pair, throttled, capped) for bodies that opted in with `set_contact_events`. Record: `docs/milestones/M-CONTACTEVENTS.md`.
- Kit (M-CONTACTEVENTS 3): `RigidBody3D::contact_events` raises `ContactBegin3D`; `FireOn::ContactBegin` triggers and `PhysicsEvents` read it. Record: `docs/milestones/M-CONTACTEVENTS.md`.
- Kit (M-CONTACTEVENTS 4): `ImpactDamage3D` turns `ContactBegin3D` into `Health3D` damage (crash damage); `kit_vehicle_ram` skips such bodies. Record: `docs/milestones/M-CONTACTEVENTS.md`.
- Kit (M-CONTACTEVENTS): `ImpactDamage3D::occupant_share` hurts the car's driver by a fraction of a crash. Record: `docs/milestones/M-CONTACTEVENTS.md`.
- Physics/Kit (M-CONTACTEVENTS): characters report contact events like bodies (`set_contact_events` on a `CharacterController3D` entity), and `ImpactDamage3D` on one is its opt-in, so a character hurt by a body that hits it takes crash damage. Record: `docs/milestones/M-CONTACTEVENTS.md`.
- Editor, M-COPYPATH: Edit > Copy path puts the hierarchy path of each selected entity (Room/Wall/Torch) on the clipboard.
- Sample (M-CROSSHAIR): `09_openworld` HUD has a crosshair at the middle of the screen. Record: `docs/milestones/M-CROSSHAIR.md`.
- World clock, M-DAYNIGHT step 1: `WorldClock` (`mce/kit/world_clock.h`), one per scene, holds the hour of the day (`hour`, `day_length_seconds`, `time_scale`, `paused`, `day`) and one tick-quantized system advances it with no float drift (the hour after N ticks is an exact integer ratio) and writes `Environment3D.time_of_day` when `drive_environment` is set, so the sun moves without a script. Events `HourPassed` and `DayPassed`. State lives in components, so a save mid-day resumes. Opt-in; user guide 9.16.
- Day cycle, M-DAYNIGHT step 2: `DayCycle` (`mce/kit/day_cycle.h`), one per scene, keyed curves over the hour (8 key slots, default night/dawn/noon/dusk preset, linear interpolation with wrap-around at midnight) for sun colour and intensity, ambient sky and ground colour, fog colour and density, and exposure. One system (after `kit_world_clock`) reads `Environment3D.time_of_day` and writes those `Environment3D` fields; nothing is written without a clock or with `enabled` 0. Opt-in; user guide 9.17.
- Timed lights, M-DAYNIGHT step 3: `TimedLight3D` (`mce/kit/timed_light.h`) on an entity with a `PointLight3D`, `SpotLight3D` and/or `MeshRef` fades the light and the emissive tint on at `on_hour` and off at `off_hour` (wraps midnight, `fade_minutes`), following the first `WorldClock`; the authored intensity is captured in `light_scale`/`spot_scale` and never drifts, and an off light has `enabled` 0. Events `DuskStarted` and `DawnStarted`. System `kit_timed_light` runs after `kit_day_cycle`. Opt-in; user guide 9.18.
- Luau `clock` global, M-DAYNIGHT step 4a: `clock.hour()`, `clock.day()`, `clock.set(hour)`, `clock.pause(bool)`, `clock.speed(scale)` and `clock.paused()` over the first `WorldClock`, stateless like `mission`; a world without a clock raises a named error. Typed in `mce.d.luau`; user guide 27.3.
- Sample `samples/11_daynight`, M-DAYNIGHT step 4 (milestone closed): a data-only street with a `WorldClock` (05:00, 60 s day), a default `DayCycle`, two lamp posts with `PointLight3D` + `TimedLight3D` and windows with an emissive `.mcmat` that light up at dusk; a Luau script skips to noon with `clock.set(12)` on Jump. Tests: `tests/script/test_daynight_demo.cpp` (sun at 06:00 and 18:00, lamps off at noon and on at 19:30, state hash), `sample_daynight_headless_600`, GPU smoke `sample_daynight_gpu`. `WorldClock`, `DayCycle` and `TimedLight3D` leave `sample_coverage.allow`.
- `sample_daynight_gpu` is labelled `slow` (integration run only): it timed out in other threads' loaded `--task` runs although it takes 4 s alone; the headless gates stay in `--task`. Noted in `docs/milestones/M-GPU-VERIFY.md`.
- Gameplay debug lines, M-DEBUGVIEW step 1: `mce/kit/debug_lines.h` `gameplay_debug_lines(world, mask, out)` turns box colliders, rigid bodies, triggers (green while occupied), joints, character capsules, vehicle wheels (red while skidding), waypoint chains, driver targets and nav agents into world-space line segments, read-only (the state hash is unchanged).
- Gameplay debug MCP tools, M-DEBUGVIEW step 2: `debug_lines` plays the saved scene headless and returns the gameplay debugger's world-space lines with per-category counts; `debug_view` draws them with a CPU rasteriser from the top, front or side and returns a PNG. Read-only.
- Gameplay debug overlay, M-DEBUGVIEW step 3: View > "Gameplay debug (while playing)" draws a 3D game's colliders, triggers, joints, characters, vehicles and paths over the editor viewport; off by default.
- M-DEBUGVIEW step 4: the `debug_view` picture is pinned by exact pixel counts per view; the rasteriser background had its channel order wrong (red instead of dark grey) and is fixed. The milestone is done.
- M-DECALSCATTER plan: an opt-in `DecalScatter3D` component spreading seeded decals over a ground patch as local `render::Decal`s (steps 35a to 35d); nothing is built yet.
- Decal scatter as data, M-DECALSCATTER step 35a: the optional `DecalScatter3D` component (an atlas texture, count, area, depth, size range, seed, colour with tint jitter, material, angle and edge fade, fade distance, strength) and the pure `decal_scatter_item` (decal `i` from an integer hash of `(seed, i)` only: offset, yaw, size, atlas cell, tint) and `decal_scatter_fade` in `mce/kit/decal_scatter.h`. There is no system and nothing is stored; nothing reads it yet (35b), so existing scenes are unchanged. Guide 08-3d (Decals).
- Decal scatter extract feed (M-DECALSCATTER 35b): Kit3DExtract turns each `DecalScatter3D` into local decals after the `Decal3D` loop, nearest to the camera first, with the distance fade, the particle-scale budget (Low tier halves it) and the patch skipped beyond `fade_distance_m`.
- M-DECALSCATTER step 35c: the `kit3d_tour` sample places a `DecalScatter3D` patch (12 seeded grime decals) and the capability coverage allow-line is removed.
- M-DECALSCATTER step 35d: the user guide describes the drawn decal scatter and the milestone and the ROADMAP row are closed.
- Docs: M-DRIVEFEEL milestone plan (camera, driving and roadblock polish for the open-world sample), with the code findings behind each step.
- Vehicles: `Vehicle3D.steer_assist` (0..255, default 0 = unchanged) eases the player's steering with speed, down to a quarter of full lock at 30 m/s (M-DRIVEFEEL step 1).
- Open-world sample: the cars the player can take now steer with `steer_assist` 180, so full stick at speed no longer swings the wheels to full lock (M-DRIVEFEEL step 2).
- Docs: M-DRIVEFEEL record: steering shipped, camera and roadblock findings and what they need.
- M-DRIVEFEEL: the camera-only collider layer chain is recorded in the milestone file (docs only).
- physics3d/kit: the kit's weapon, projectile, sensor, sight, sound and nav-bake masks skip layer 15; docs for the camera-only layer.
- kit: `BoxCollider3D.mask` (default every layer); layer 15 with mask 0 is a camera-only collider. Scenes baked before this change read it as 0: re-bake old packs.
- samples/09_openworld: every tree has a camera-only canopy collider (layer 15, mask 0), so the follow camera stops at the leaves; the navmesh skips layer 15.
- kit: the follow camera's spring arm re-sweeps without camera-only colliders when its pivot starts inside one.
- kit: `Roadblock3D.ahead_cos` makes a roadblock marker spawn only for offenders heading towards it (heading smoothed over fixed ticks, deterministic); samples/09_openworld gains two cross-avenue roadblock markers using it.
- Kit (M-DRIVEHUD): `DriveReadout3D` (`mce/kit/drive_readout.h`): the rider's speed (km/h), gear and rpm for the HUD, off (-1000) on foot. Sample: speed and gear text while driving. Record: `docs/milestones/M-DRIVEHUD.md`.
- Editor, M-DUPOFFSET: Edit > Duplicate right / up duplicates the selection and moves the copies by one snap step, as one undo step.
- M-DUSTWIND planned: an opt-in kit `Dust` component (wind-speed and dry-weather strength) drawn as one camera-following alpha-blended particle emitter, steps 25a to 25d; the milestone record and the ROADMAP row.
- Wind-blown dust as data, M-DUSTWIND step 25a: the optional `Dust` component (wind start and full strength on the 0..1 scene wind scale, a manual floor, rate, spawn box, size, lifetime, sideways speed, wind follow, colour, particle budget, seed, strength) and the pure `dust_amount` and `dust_look` in `mce/kit/dust.h`. There is no system and nothing is stored; nothing reads it yet (25b to 25d), so existing scenes are unchanged; the `12_weather` scene carries a `Dust`. Guide 9.19w.
- Dust feed, M-DUSTWIND step 25b: `Kit3DExtract` reads the first `Dust`, the rain of the first `Weather` (Rain and Storm only) and the gusted scene wind (0..1) and wind direction as the leaf block and, at an amount above 0, adds one local alpha-blended `render::ParticleEmitter` from `dust_look` (id `0xFFFF0004`, in a box around the camera following it, no collision), counted in `stats_.particle_emitters`. `Dust`, `Weather` and every `ParticleEmitter3D` are never written; a scene with no `Dust`, `enabled` 0, `strength` 0 or an amount of 0 (calm, rain) adds nothing and renders as before. The Low tier halves the rate and the particle budget. No shader or render-struct change.
- Luau dust, M-DUSTWIND step 25c: `weather.set_dust{enabled=, wind_start=, wind_full=, manual=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, speed=, wind_follow=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `Dust` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `Dust` raises a named error and writes nothing; it never adds the component), the getters `weather.dust_<key>()` (`weather.dust_color()` returns `r, g, b`) and the read-only `weather.dust_blowing()`, the dust amount 0..1 from the kit helper with the gusted wind (sway bit) and the rain of the first `Weather` (the same amount the renderer draws; calm with no `Weather`). Typed in `mce.d.luau`. `samples/12_weather` logs `dust:` every 150 ticks beside `pollen:`; its expectations move, nothing else.
- M-DUSTWIND done: the user guide gets "Dust blows." in `08-3d.md` (the opt-in `Dust` component, drawn as one camera-following alpha-blended particle emitter in a strong dry wind, with the Luau `weather.set_dust` API from 9.19w); the milestone record is closed with follow-ups.
- M-DYNRES plan: dynamic resolution scaling (a controller that moves `render_scale` for the window views from the
  measured GPU frame time: 1/16 grid, cooldown, headroom, the tier's scale as the ceiling, TAA history kept over a step),
  `render::DynamicResolution`, `r.dynres`, `r.dynres.target_ms`, an opt-in `DynamicResolution3D` component with
  `kit3d.h` untouched (steps 46a to 46f); nothing is built yet.
- Dynamic resolution seam and pure controller, M-DYNRES steps 46a and 46b: `render::DynamicResolution` (`enabled` off by default, `target_ms`, `min_scale`, `max_scale`, `headroom`) and `PostFx::dynres` in `scene3d.h`, `Forward3DDesc::dynres_floor`, `Forward3DStats::render_scale` / `dynres` / `dynres_cost_ms`, the forward-declared `DynResState` with its `dynres_` pointer, the `update_dynres` declaration and `ensure_targets(size, keep_history)` in `forward3d.h`; `mce/render/dynres.h` (`dynres_cost_full`, `_ms_at`, `_scale_for`, `_quantize` to a 1/16 grid with the exact ceiling, `_step` with the spike clamp, smoothing, immediate drops and slow rises, `_resolve`, `_parse_inject`, `_inject_ms`; narrow header, no `scene3d.h`), `QualitySettings::dynres` (all tiers) and `dynres_floor` (0.5 / 0.5 / 0.65), the convars `r.dynres` (0 = the fixed render scale), `r.dynres.target_ms` and `r.dynres.inject` (a test hook) and the `PostFx::dynres` clamps (NaN to the default) in `apply_quality`. Nothing reads them yet (the driver is 46c), every frame is unchanged.
- Dynamic resolution driver and component, M-DYNRES steps 46c and 46d: `Forward3D` now runs the controller once a frame
  on the frame's first view (`update_dynres`): the sample is the injected cost (`r.dynres.inject`) or the newest
  completed GPU timestamps (the first 3D view's span times the frame's 3D window views), matched in a 4-entry ring with
  the scale its frame drew at; window views draw at the controller's scale, render-texture views keep the tier's fixed
  scale, and a scale-only target change keeps the TAA history. `Forward3DStats::render_scale`, `dynres` and
  `dynres_cost_ms` are filled; each scale change logs one `dynres: scale A -> B (cost C ms, target T ms)` line; a
  malformed `r.dynres.inject` warns once and falls back to the measured time. Opt-in `DynamicResolution3D` component
  (`mce/kit/dynamic_resolution.h`: `enabled`, `target_ms`, `min_scale`, `max_scale`, `headroom`; `kit3d.h` untouched),
  fed into `PostFx::dynres` by the 3D extract (first enabled by entity index, through `apply_quality`). Capture runs of
  the player (`-capture`, `-capture_tick(s)`: goldens, `render_frame`, `render_sheet`) hold the tier's scale unless
  `-r.dynres.inject` is set. Off (no component, `enabled` 0, `r.dynres 0`) every frame is unchanged, and with the
  controller idle at the ceiling too.
- M-DYNRES 46c review: a frame whose GPU timestamps come from a render-texture view (drawn first, at the tier's fixed
  scale) is no longer a dynamic resolution sample; a capture run keeps the controller on only for an
  `r.dynres.inject` schedule that parses, and says so when it overrides `-r.dynres 1`.
- Dynamic resolution sample and docs, M-DYNRES steps 46e and 46f: `kit3d_tour` has the `tour_dynres` scene (`samples/kit3d_tour/gen_dynres.py`: 24 shadow-casting spheres in two rings, eight coloured point lights, a shadowed sun, volumetric fog and bloom, a `DynamicResolution3D` with `target_ms` 12), the headless test `sample_kit3d_tour_dynres_headless` and the GPU test `sample_kit3d_tour_dynres_gpu` (slow; `-r.dynres.inject "24@0,8@240"`, the log must show the scale stepping down in 1/16 steps and returning to 1.0000); user guide section 8 describes dynamic resolution (the GPU timestamp sensor and its latency, the controller, the ceiling, floor and 1/16 grid, TAA, the upscaler and views, the tiers, the cvars `r.dynres`, `r.dynres.target_ms` and `r.dynres.inject`, the `DynamicResolution3D` component and the limits) and the `PostFx` and `Forward3DStats` rows; M-DYNRES is done.
- editor: the orbit camera ignores camera-only (layer 15) colliders when its pivot sits inside one, so framing a tree no longer glues the camera to the crown.
- M-EDITUX step 1: an undo fuzz over reparenting, copy/paste and deletes on an entity tree (30 seeds); undo and redo are byte-identical, no defect found. New milestone record docs/milestones/M-EDITUX.md.
- M-EDITUX step 2: an undo fuzz over prefab-instance commands (create instance, override edit, revert, delete, duplicate); undo and redo are byte-identical, no defect found.
- Editor: the inspector's Add Component menu no longer offers WorldTransform, which the hierarchy recomputes every tick (adding it left the preview world out of step with the document). New inspector sweep test over every offered component (M-EDITUX step 3).
- Kit (M-FACEMOVE): `FaceVelocity3D` (`mce/kit/face_velocity.h`): a model turns about Y towards the ground velocity of its `source` character. Sample: the 09_openworld player model walks facing its movement. Record: `docs/milestones/M-FACEMOVE.md`.
- Kit (M-FALLDEATH): `FallDeath3D` (`mce/kit/fall_death.h`): an entity with a `Health3D` that drops below `min_y` dies through `apply_damage`, so `Respawn3D` wakes it. Sample: the player at -40 m. Record: `docs/milestones/M-FALLDEATH.md`.
- M-FIREFLIES plan (docs only): `docs/milestones/M-FIREFLIES.md` plans an opt-in `Firefly` kit component that makes slow glowing points drift around the camera on warm summer nights (strength from the `Season` summer window, the night fade and dry weather), drawn as one camera-following additive particle emitter with no shader and no state; steps 23a to 23d. Follow-up of M-LEAFFALL, M-SEASONS and M-METEOR.
- Fireflies on summer nights as data, M-FIREFLIES step 23a: the optional `Firefly` component (summer window phases, a manual floor, night gate, rate, spawn box, size, lifetime, drift speed, glow colour, particle budget, seed, strength) and the pure `firefly_amount` and `firefly_look` in `mce/kit/firefly.h`. There is no system and nothing is stored; nothing reads it yet (23b to 23d), so existing scenes are unchanged; the `12_weather` scene carries a `Firefly`. Guide 9.19u.
- Firefly feed, M-FIREFLIES step 23b: `Kit3DExtract` reads the first `Firefly` (with the first `Season` and `WorldClock`, the night fade from the environment's time of day as the meteor block, the scene's cloud cover and the rain of the first `Weather`; day 0 hour 0 without a clock, the manual floor without a `Season`) and, at an amount above 0, adds one local additive `render::ParticleEmitter` from `firefly_look` (id `0xFFFF0002`, above the camera by `height_m`, following it, no collision), counted in `stats_.particle_emitters`. `Firefly`, `Season`, `WorldClock`, `Weather` and every `ParticleEmitter3D` are never written; a scene with no `Firefly`, `enabled` 0, `strength` 0 or an amount of 0 (day, rain) adds nothing and renders as before. The Low tier halves the rate and the particle budget. No shader or render-struct change.
- Luau fireflies, M-FIREFLIES step 23c: `weather.set_firefly{enabled=, summer_start=, summer_full=, summer_end_full=, summer_end=, manual=, night_only=, min_darkness=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, drift_speed=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `Firefly` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `Firefly` raises a named error and writes nothing; it never adds the component), the getters `weather.firefly_<key>()` (`weather.firefly_color()` returns `r, g, b`) and the read-only `weather.fireflies_glowing()`, the firefly amount 0..1 from the kit helper on the first `Season` at the first `WorldClock`'s day and hour with the night fade of the `Environment3D` hour and the rain (the same amount the renderer draws; the manual floor with no `Season`, the fixed start phase with no clock). Typed in `mce.d.luau`. `samples/12_weather` logs `fireflies:` every 150 ticks beside `leaves:`; its expectations move, nothing else.
- M-FIREFLIES done: the user guide gets "Fireflies glow." in `08-3d.md` (the opt-in `Firefly` component, drawn as one camera-following additive particle emitter on warm summer nights, with the Luau `weather.set_firefly` API from 9.19u); the milestone record is closed with follow-ups.
- Player: the city sample no longer crashes with its GI volume (GPU round r10). `mce_player` recorded the frame's
  command stream in the 16 MiB frame arena, where every doubling of the stream left the old block behind: the city's
  2 MB stream with the GI probe captures took about 7 MB, the frame passed 16 MiB once HUD text or a free camera added
  a little more, and the null allocations crashed in `SpriteBatch` and `CommandBuffer`. The stream now lives on the
  heap and keeps its capacity between frames (the city's frame arena peak over a 400-frame Medium drive: 8.9 MB, where
  it overflowed at frame 101 before). New `-mem.frame_arena_mb` (default 16) sizes the frame arena;
  `openworld_frame_arena_gpu` checks that the city's frame fits in 12 MiB.
- Editor: `mce_editor` records the frame's command stream on the heap and keeps its capacity between frames, like the
  player (#1215). Grown in the 16 MiB frame arena, every doubling of the stream left the old block behind, so a large
  scene with GI probe captures could overflow the arena.
- M-FLICKER plan: an opt-in `LightFlicker3D` component making point and spot lights waver, render-side only (steps 36a to 36d); nothing is built yet.
- Light flicker as data, M-FLICKER step 36a: the optional `LightFlicker3D` component (style fire, failing lamp or pulse, depth, rate, radius depth, seed, pulse phase) and the pure `light_flicker_scale` and `light_flicker_radius_scale` in `mce/kit/light_flicker.h` (a multiplier around 1 from the render clock, the seed and a per-entity salt: integer-hash value noise, no state). Nothing reads it yet (36b), so existing scenes are unchanged. Guide 08-3d (Light flicker).
- Light flicker in the extract, M-FLICKER step 36b: a `PointLight3D` or `SpotLight3D` that also has a `LightFlicker3D` gets its intensity and radius multiplied by `light_flicker_scale` and `light_flicker_radius_scale` at the frame's render clock (salted with the entity index) when `Kit3DExtract` feeds the scene; culling keeps the authored radius, nothing is written or hashed, and lights without the component, disabled or with depth 0 are unchanged.
- Light flicker in the tour, M-FLICKER step 36c: `kit3d_tour` gets a "Campfire light" (a `PointLight3D` with a fire-style `LightFlicker3D`) at the 3D fire, so the sample places the component and the temporary sample-coverage allow-line is gone. The tour's entity pin goes from 22 to 23.
- M-FLICKER step 36d: the user guide describes the drawn light flicker and the milestone and the ROADMAP row are closed.
- Editor, M-FLIP: Edit > Flip horizontally / vertically mirrors the selected entities across the middle of the selection and negates their scale on that axis.
- M-FLOAT step 55a (plan only): `docs/milestones/M-FLOAT.md` and a ROADMAP row for an opt-in `Floater` that makes an
  entity ride the drawn water surface without a script. No code changes.
- M-FLOAT step 55b: opt-in `Floater` component (offset_y, tilt, follow) and the `kit_floater` system; an entity with a LocalTransform rides the
  drawn wave sum and leans with the surface normal (writes only y and rotation). `floater_pose` / `floater_rotation` are pure helpers.
- M-FLOAT step 55c: Luau `floater.set(e, {...})` and the `floater.*` getters over an entity's `Floater` (typed in `definitions.cpp`, named errors, nothing written on error), and the `13_water` sample carries a Buoy and a Raft. The sample's state hash and entity count (7 to 9) change on purpose; the headless gate checks that each floater's y is the surface plus its offset.
- M-FLOAT step 55d (close): the milestone record and ROADMAP row are set to done and the buoyancy sentence of the physics guide points at `Floater`. No code.
- Cook, M-FORMATVER: the asset text importers share one version check that accepts older versions.
- Docs, M-FORMATVER: the milestone record is closed (step 1 merged in #829).
- M-FREEZE plan (docs only): `docs/milestones/M-FREEZE.md` adds an opt-in `WaterIce` component (a freeze amount from the `Season` winter weight or a manual floor, with pure `water_ice_amount` and `water_ice_look` helpers) that `Kit3DExtract` applies to the local `render::WaterSurface` only (calmer waves, ice tint, rougher and less reflective surface, no shore foam), with no shader, no render field and no edit to `Water`, plus Luau `weather.set_water_ice` and `weather.water_frozen()` and a `13_water` sample; steps 20a to 20d. Follow-up of M-WATER, M-SEASONS, M-SNOWCOVER and M-WEATHER.
- Water that freezes in winter as data, M-FREEZE step 20a: the optional `WaterIce` component (freeze start and full winter weights, a manual floor, ice colour, roughness, reflectivity and depth scale, calm, strength) and the pure `water_ice_amount` and `water_ice_look` in `mce/kit/water_ice.h`. There is no system and nothing is stored; nothing reads it yet (20b to 20d), so existing scenes are unchanged; the `13_water` scene carries a `WaterIce`. Guide 9.19r.
- Frozen water feed, M-FREEZE step 20b: `Kit3DExtract` reads the first `WaterIce` (with the first `Season` and `WorldClock`, day 0 hour 0 without a clock, the manual floor without a `Season`) and applies `water_ice_look` to the local `render::WaterSurface` before the quality tier: wave amplitude, steepness and speed scaled, both colours mixed toward the ice colour, the depth scale lerped, roughness floored, reflectivity and foam scaled. `Water`, `Season` and `WorldClock` are never written; a scene with no `WaterIce`, `enabled` 0, `strength` 0 or an amount of 0 renders as before, and `r.water 0` and the Low tier still win. No shader or render-struct change.
- Luau water ice, M-FREEZE step 20c: `weather.set_water_ice{enabled=, freeze_start=, freeze_full=, manual=, ice_color={r,g,b}, ice_roughness=, ice_reflectivity=, ice_depth_m=, calm=, strength=}` writes the first `WaterIce` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `WaterIce` raises a named error and writes nothing; it never adds the component), the getters `weather.water_ice_<key>()` (`weather.water_ice_ice_color()` returns `r, g, b`) and the read-only `weather.water_frozen()`, the freeze amount 0..1 from the kit helper on the first `Season` at the first `WorldClock`'s day and hour (the same amount the renderer draws; the manual floor with no `Season`, the fixed start phase with no clock). Typed in `mce.d.luau`. `samples/13_water` gets a `Season` (30-day year, start phase 0.6), a `WorldClock` (2 s day, `drive_environment` 0 so the fixed sun does not move) and logs `ice:` every 150 ticks; its state hash and expectations move, nothing else.
- M-FREEZE step 20d (docs and close): guide section 9.19r completed and the 08-3d Water freezes paragraph, the milestone record and its follow-ups; docs only.
- Fuzz corpora for the `.mcenv`, `.mchlod` and `.glsl` importers, M-FUZZ step 5 (`tests/fuzz/test_binary_import.cpp`; the three left the fuzz wall's exemption list). Found and fixed an undefined `memcpy` from a null pointer in the shader importer for a stage that binds no resources.
- Detour defense in depth, M-FUZZ step 6: `cmake/patch_recast.cmake` (a FetchContent patch, like pl_mpeg's) makes DetourTileCache's `simplifyContour` drop a contour of fewer than two points instead of dividing by zero, a second line behind the nav mesh loader's layer checks.
- Tests, M-FUZZ 7: the editor's scene document reader is fuzzed with mutated and value-swapped text (`test_fuzz_misc`); what loads saves, loads again and survives lint, stats and find.
- Fuzz, M-FUZZ 8: the scene repair (`fix_scene_lint`) runs over the mutated scene documents; lint must be clean afterwards.
- Plan for M-GAMEFEEL-SFX: sounds for grenade, melee, pickup and goal events in the open-world sample (docs only).
- Event sounds (M-GAMEFEEL-SFX 1): `EventSfx3D` (a clip and gain for grenade throw and blast, melee, cash, ammo and goal events) and system `kit_event_sfx`. Docs: `docs/user-guide/09-physics.md`.
- 09_openworld: the player carries `EventSfx3D` with clips for the grenade throw and blast, melee, cash, ammo and goal events (M-GAMEFEEL-SFX step 2).
- Docs: M-GAMEFEEL-SFX closes the throw, blast, melee and pickup sound items in the 09_openworld milestones (step 3).
- Sample (M-GAMEPAD): 09_openworld Radio on D-pad left, the pause menu navigable with the D-pad and left stick; the generator asserts every action has a pad binding. Record: `docs/milestones/M-GAMEPAD.md`.
- Kit (M-GAMEPLAYFIX 1): the last part of a poison pulse is dealt when the effect ends, and a cooldown item used twice in one tick passes once. Record: `docs/milestones/M-GAMEPLAYFIX.md`.
- Kit (M-GAMEPLAYFIX 2): a `Weapon3D` on its own entity gets its wielder's `damage` bonus (`Weapon3D::bonus_applied`, replaces `Equipment::damage_applied`), and a `Health3D` replaced at run time gets the equipment and status armor/max bonuses again (`Health3D::bonus_mark`). Record: `docs/milestones/M-GAMEPLAYFIX.md`.
- Texture size cap, M-CONTENT step 1a (GitHub #383): ordinary PNG/JPEG textures take a sidecar `"max_size"` (a power of two; the image is
  box-halved before its mips), and `mce_cook`, `mce cook`, `mce ship` and MCP `cook_run` take a project-wide `--max-texture-size N`
  (`max_texture_size`); the smaller of the two applies, and the default is no limit (existing packs cook to the same bytes). Every cook
  now ends with a size report: bytes by type, the five largest assets and how many textures the cap cut (`sizes` in `cook_run`).
- Block-compression seam, M-CONTENT step 1b-i (GitHub #383): the cooked texture format gains BC1, BC4, BC5 and BC7 (`TextureView::read` and `texture_level_bytes` handle them; BC4/BC5 refuse the sRGB flag, and a BC base must be a multiple of 4), the RHI gains `BC4_UNorm`, `BC1_SRGB`, `rhi::block_bytes` and `rhi::level_bytes` (replacing five private copies of the block size, which was wrong for BC4), `cook::TextureCompression::Bc`, and `DeviceCaps::texture_bc` / `texture_astc` set by every backend. Nothing cooks BC yet; existing packs are byte-identical.
- BC texture cook, M-CONTENT step 1b-ii (GitHub #385): `mce_cook --textures bc` (and `MCE_COOK_TEXTURES=bc` for desktop builds) cooks textures to BC7, BC5, BC4 or BC1 through bc7enc_rdo (pinned by commit, built with `-ffp-contract=off`, confined by new cook-only walls). The texture sidecar gains `"compress"`: `none`, `auto`, `bc7`, `bc5`, `bc4`, `bc1` or `astc`, and the cook mode decides what each produces (a missing key keeps every existing pack byte-identical; `auto` picks BC7 for colour, BC5 for normal maps, BC4 for grey data, with provisional thresholds). A texture whose sides are not multiples of 4 cooks to RGBA8 with a warning; `srgb` with BC5 or BC4 and `compress` on `.hdr`/`.exr` are cook errors. BC cook golden hashes are guaranteed on x86_64 only; `test_cook_bc_arch` (slow) checks other architectures. Runtime upload of BC textures is the next step.
- Block-compression runtime, M-CONTENT step 1b-iii (GitHub #386): `--textures bc` packs now draw. `render::rhi_format_for` is the one mapping from a cooked texture's format to the RHI format (BC1/BC4/BC5/BC7 and their sRGB variants, ASTC, RGBA16F) for `upload_cooked_texture` and `compose_layer_array`. A compressed format the device cannot sample (`DeviceCaps::texture_bc` / `texture_astc` false) is refused with `Errc::Unsupported` and one error per process that names the fix ("re-cook for this target"), and the texture draws as the error checker; a null handle from the backend is no longer ignored. Shaders rebuild a BC5 normal's z through `unpack_normal` only when the blue channel is exactly 0, so RGBA8 frames and the render goldens are bit-identical (for blue > 0; an RGBA8 texel with blue == 0 gets its z rebuilt too). A BC4 height beside a BC5 normal in a parallax array is widened to BC5 blocks losslessly (`compose_layer_array(..., widen_bc4)` is opt-in, only the parallax array asks for it, and only layers that pass the size/mip checks count). The unsupported-format refusal is logged once; the per-texture upload warnings skip it. Kit3D warns when a BC4 texture sits in a base-colour, ORM, emissive or normal slot. The GL `texture_bc` cap needs S3TC only (BC4/BC5/BC7 are core in GL 4.5) and a driver without an sRGB S3TC extension logs that BC1_SRGB is unsupported; the SDL GPU caps also query the sRGB variants.
- BC1 sRGB capability bit, M-CONTENT 1b follow-up (GH-387): `rhi::DeviceCaps::texture_bc_srgb` says whether BC1_SRGB is
  sampleable (GL: `GL_EXT_texture_sRGB` or `GL_EXT_texture_compression_s3tc_srgb`; SDL GPU: the BC1 sRGB format query;
  WebGPU and Metal: follows `texture_bc`). The texture store now refuses a BC1 sRGB pack on a device without it, once-logged,
  naming the fix (re-cook for this target, or `compress: bc7`), instead of failing in the driver. BC7 sRGB stays gated by
  `texture_bc`. The GL init warning is gone.
- Ship block-compressed textures, M-CONTENT step 1b-iv (GH-388): `mce cook --textures rgba8|bc|astc` and `mce ship --textures
  rgba8|bc` (desktop and script projects re-cook into `<project>/assets.mce`, combinable with `--max-texture-size`),
  `scripts/ship.py --textures rgba8|bc` (android and ios always cook ASTC and refuse `bc`; the web stays `rgba8` and
  refuses it, as `mce ship --target web --textures bc` does), and MCP `cook_run {"textures": "rgba8"|"bc"}`. A size gate
  on `samples/05_ashen_court` holds the BC cook at 0.27 of the RGBA8 texture bytes with both normal maps in BC5. Docs:
  user guide chapters 5, 15 and 16.
- Draw-call report, M-CONTENT step 2 (GH-389): `perf_run` returns `draw_causes`, the 3D scene draws that were not part of
  an instanced run counted by cause (`material`, `unique_mesh`, `skinned`, `terrain`, `moving`, `blended`,
  `instancing_off`, `budget`, `other`) with a one-line hint for each, and the new `mce perf [<project | file.mcperf>]
  [--json]` prints them as a table. `Forward3DStats::draw_causes` and `Scene3D::Stats::not_instanced_unique_mesh` /
  `not_instanced_short` carry the counts; `.mcperf` files name the causes in their header and keep the counts in each
  frame's `counters.draw_causes` (version 1, older files read as zero). Counts only: nothing time-dependent.
- `perf_run` progress and short runs, M-CONTENT step 3 (GH-390): with a `progressToken` it sends `notifications/progress` while
  the player runs (launching, warmup N/M, capturing N/M, reading the capture); `frames` now starts at 1 and a run of
  fewer than 30 frames says in a `note` that its percentiles are noisy. M-CONTENT is closed in `docs/milestones/M-CONTENT.md`.
- Mesh back end seam, M-IMPORT3D step 0 (GH-391): the glTF importer's format-neutral mesh back end (meshopt pass,
  quantization, LOD generation, skin tables, `CHNK_MESH` fill) moves out of `gltf_importer.cpp` into the cook-private
  `mesh_build.h` / `mesh_build.cpp`, so the OBJ and FBX importers can fill the same primitive struct. No behaviour
  change: `tests/asset/test_cook_mesh_golden.cpp` pins the `CHNK_MESH` hash of every sample glTF and of the cook
  tests' fixtures, recorded on the base commit.
- glTF gaps, M-IMPORT3D step 1 (GH-392): the glTF importer reads sparse accessors (attributes, indices, animation,
  inverse bind, morph deltas), `KHR_mesh_quantization` (BYTE / SHORT positions, normals, UVs), `EXT_meshopt_compression`
  (meshoptimizer decoders, filters included; the fallback buffer is ignored) and every `JOINTS_n` / `WEIGHTS_n` set (the
  4 largest influences per vertex, renormalized, with a warning counting vertices that lost more than 1 % of their
  weight). The default morph weights are baked into POSITION / NORMAL so the rest pose matches other viewers (the
  targets are still dropped, the warning now names their count). `KHR_draco_mesh_compression` is refused when required
  (the error says to re-export with `gltfpack -c` or `gltf-transform meshopt`) and its fallback read when only used.
  The clearcoat, sheen, anisotropy, transmission and ior material extensions join the supported list (no more
  "ignored" warning). `COLOR_0`, `TEXCOORD_1+`, cameras and `KHR_lights_punctual` each warn once per file with the first
  JSON pointer. The file is treated as untrusted: accessor, sparse, bufferView and compressed-stream ranges are checked
  without overflow, and sizes are capped (16M elements per accessor, 256 MiB per decoded view, 32M vertices per scene)
  with an error naming the pointer. Importer version 4. `mce_meshopt` now also compiles the vertex / index codecs and
  filters. Tests: `tests/asset/test_cook_gltf_ext.cpp`.
- Wavefront OBJ import, M-IMPORT3D step 2 (GH-393): a `.obj` under `assets/` cooks to a mesh like a glTF: `v` / `vt` / `vn` / `f`
  (quads and n-gons fan-triangulated, negative indices), `o` / `g` nodes, `usemtl` submeshes, and the `.mtl` it names
  (`Kd`, `d` / `Tr`, `Ns`, `Pr`, `Pm`, `Ke`, `map_Kd`, `map_Bump`, `map_Ke`, `map_Pr` + `map_Pm`) as inline materials with
  textures resolved to GUIDs. Adopt the `.mtl` too (importer `mtl`). Sidecar `"up": "y"|"z"`, `"scale"`, `"max_triangles"`,
  `"lod_levels"`. Lines, points, curves, smoothing groups and vertex colours warn; the file is untrusted (finite numbers,
  bounds-checked indices, size caps naming the limit, errors as `file:line`). User guide 8.4, `docs/engine/asset.md`.
- ufbx pinned for FBX import, M-IMPORT3D step 3a (GH-394): ufbx v0.23.1 (MIT or Unlicense) by commit, cook-only as
  `mce_ufbx` (`-ffp-contract=off` / `/fp:precise`, its OBJ and geometry-cache readers compiled out), confined by the
  "ufbx wall" and "ufbx link wall"; ADR-0047 records why ufbx over Assimp and the Autodesk FBX SDK, the memory limits
  every FBX load sets, and the libm paths that keep FBX cooks per-host for now. `test_ufbx_smoke` loads an in-test
  ASCII FBX cube and survives truncated, mutated and huge-claim files. No `.fbx` importer yet (step 3b).
- FBX importer, M-IMPORT3D step 3b (GH-395): `.fbx` files (binary or ASCII) under `assets/` cook to the mesh asset on
  ufbx (host builds). Meshes with normals and UV set 0, inline PBR materials, the node tree, skins (4 largest influences,
  256 joints) and animation stacks as clips sampled at the sidecar `sample_rate` (default 30; base layer only) are
  imported in the engine's frame (+Y up, right-handed, metres): a Z-up centimetre file and Blender's 0.01 / 100 scale
  pair come out like the glTF cube; sidecar `scale`, `max_triangles` and `lod_levels` work as for glTF. Embedded
  textures are an error ("export with external textures"); hidden meshes, blend shapes, extra animation layers, lights
  and cameras warn once per file. The file is untrusted: ufbx runs under memory and depth limits and every count is
  capped with an error naming the cap. FBX cooks are byte-identical per host, not across hosts (ADR-0047). The editor
  treats `.fbx` as media. Tests: `tests/asset/test_cook_fbx.cpp`.
- Fixed a use-after-free in the OBJ importer tests found by the linux-asan integration run: two cases viewed the cooked mesh through a `MeshView` of a temporary byte vector. Test-only change; the importer is unaffected.
- Lights and cameras of 3D models, M-IMPORT3D step 4a (GH-397): `mce import gltf <model>` and `mce import fbx <model>`
  (and MCP `asset_import` with `tool` `gltf` / `fbx`) write `<name>.mcprefab` beside the model: a root entity with a
  `MeshRef` to it and a child per `PointLight3D`, `SpotLight3D` or `Camera3DComponent` at the node's world transform in
  the engine's frame (the first camera primary). glTF (`KHR_lights_punctual`, cameras, `matrix` or TRS nodes, GLB) is
  parsed in Python with bounded sizes, node count and depth; FBX is read by the cook's own reader through the new
  `mce_cook --dump-fbx-scene <file>` (JSON of lights, cameras and world transforms), so there is no second FBX parser.
  Directional lights get no entity: a warning names `Environment3D.sun_direction`, the direction found and a suggested
  `sun_intensity`. Intensity is a fixed documented mapping (glTF candela `/ (683 pi)`, FBX `Intensity / 100`, user guide
  8.4). Same rules as the 2D converters: same bytes twice, kept GUIDs, named warnings, `--werror` writes nothing.
  Test `import_3d` and an `asset_import` MCP case; the MCP transcript golden changes in the `asset_import` schema only
  (the integration runner regenerates it).
- Import summary, M-IMPORT3D step 4b (GH-398): after a cook, `mce_cook` prints one `mesh assets/...: N tris, N submeshes, N
  materials, N joints, N clips, N LODs` line per 3D model, and MCP `cook_run` returns the same fields in `meshes`
  (read from the cooked file, so a cached model reports the same numbers; `warnings` counts the current run's only).
  `samples/import_demo` gains a generated OBJ + MTL, an ASCII FBX and a glTF with a light and a camera that
  `mce import gltf` turns into a prefab, all checked by `import_demo_reimport`. User guide 8.4, 5.3 and 14 cover it.
- `samples/import_demo/assets/models/tent.obj` was never committed because `.gitignore` ignores `*.obj`, so `import_demo_reimport` failed on a clean checkout. `.gitignore` now keeps `.obj` files under `samples/` (GH-399).
- M-IMPORTMEDIA planned (GH-400): TGA/BMP textures and MP3/FLAC audio import; the record and ROADMAP row only, no code yet.
- TGA and BMP textures (M-IMPORTMEDIA step 1, GH-401): `.tga` (uncompressed and RLE, 8/16/24/32 bit) and `.bmp` files cook like PNG
  with the same sidecar settings (`srgb`, `mips`, `filter`, `max_size`, `compress`). Every 8-bit image's header is checked
  (at most 16384 a side) before the decoder allocates its pixels. User guide 5 lists the formats.
- MP3 and FLAC audio (M-IMPORTMEDIA step 2, GH-402): `.mp3` and `.flac` clips cook to a 48 kHz `CHNK_SFX` like WAV (MP3 stored as
  Vorbis, FLAC as PCM; `"compress"` overrides). Decoders are dr_mp3 and dr_flac (dr_libs, pinned, cook-only, ADR-0049) on a
  budgeted allocator with frame caps; mono and stereo only. User guide 5 lists the formats.
- Fuzz seeds for the new texture and audio formats (M-IMPORTMEDIA step 3, GH-403): `test_fuzz_importers` mutates built TGA (raw,
  RLE, 32-bit) and BMP files and the committed MP3 and FLAC tone clips (header-byte sweep, short prefixes, byte mutants). No
  finding. ADR-0049 (dr_libs) is Accepted; M-IMPORTMEDIA is closed.
- ROADMAP status batch (2026-10-18): M-IMPORTMEDIA, M-FUZZ, M-MOVE3D, M-DAYNIGHT done; M-WORKFLOW and M-SCRIPT3 follow their records; M-SCRIPT4, M-WEATHER and M-DEBUGVIEW in progress.
- M-INVENTORY plan (2026-10-18): milestone record and ROADMAP row for items, inventories, equipment and loot as data.
- Crafting recipes in `.mcitems` (M-CRAFT step 1, GH-406): `"recipes"` with 1 to 8 `in` and `out` ingredients, an optional `station` tag and `time`; `ItemCatalog` reads them (`recipes()`, `inputs_of`, `outputs_of`, `find_recipe`), the cook validates them, and the chunk gains them as a minor bump only when a catalog has recipes (a runtime from before this change cannot read such a chunk; catalogs without recipes are unchanged). `docs/user-guide/05-assets.md`.
- Kit (M-CRAFT 2): `craft_check` / `craft_apply` (atomic recipes over an `Inventory`: every input and room for every output, or nothing changes), the `CraftingStation` component, `CraftItem` in and `ItemCrafted` / `CraftFailed` out, system `kit_craft`. Installed by `install_stock`. Docs: `docs/engine/kit.md`.
- Script and sample (M-CRAFT 3): Luau `inventory.can_craft(e, recipe, station?)` and `inventory.craft(e, recipe, station?)`, typed; `samples/12_loot` gets two recipes and a `Workbench` (tonic by hand, potion pack at the station) pinned in its headless test. Docs: `27-scripting.md`, `18-samples.md`, `kit.md`.
- Inventory components (M-INVENTORY step 2, GH-406): `Inventory` (24 slots, stack sizes, optional weight limit), `Equipment`
  (named body slots, fitted by `equip.<slot>` item tags) and `ItemPickup3D`, with add / remove / move / merge / swap / split / equip
  rules in whole numbers and events `GiveItem`, `TakeItem`, `MoveItem`, `SplitItem`, `EquipItem`, `UnequipItem`, `UseItem` in and
  `ItemAdded`, `ItemRemoved`, `ItemEquipped`, `ItemUnequipped`, `ItemUsed` out. `docs/engine/kit.md`. Loot tables and the Luau surface follow.
- Luau `inventory` global (M-INVENTORY step 4a, GH-406): `inventory.add`, `remove`, `count`, `has`, `weight`, `slot`, `equip`, `unequip`, `use`, `drop` and `open` over the kit's `Inventory`, `Equipment` and `Container`. Changes go in as the kit's events; reads look straight at the component. `docs/user-guide/27-scripting.md`.
- Inventory widgets in the stock player (M-INVENTORY step 4b, GH-406): Text widgets named `slot_1` to `slot_24`, `equip_<where>` and `inventory_weight` show the entity's `Inventory` and `Equipment` with no new widget kind. `docs/user-guide/12-ui-and-console.md`.
- Item catalogs (M-INVENTORY step 1, GH-406): `.mcitems` cooks to the new `CHNK_ITEMS` chunk: item definitions (stack, weight in
  fixed-point thousandths, tags, named stats, icon and prefab links) and nested weighted loot tables, with the checks the runtime
  reader repeats (duplicate ids, limits, ranges, table loops, depth 8). `asset_create` / `asset_schema` know the `ItemCatalog` kind;
  user guide 5.1 and 5.7. The inventory components and the loot roller follow.
- `samples/12_loot` and typed `inventory` definitions (M-INVENTORY step 5, GH-406): a no-code demo (hero, chest, goblin on one `.mcitems` catalog) with a headless gate that pins the run; scenes and the inspector can now reference an `ItemCatalog` asset (`Inventory.catalog`, `Container.catalog`), and the script checker knows the `inventory` global. `docs/user-guide/05-assets.md`, `18-samples.md`.
- Loot tables and chests (M-INVENTORY step 3, GH-406): `roll_loot` rolls a `.mcitems` table on a seeded stream in whole numbers (guaranteed entries, weights, nested tables, quantity and roll ranges), `LootDrop` spawns the result as `ItemPickup3D` pickups when its entity dies, and `Container` rolls into a chest `Inventory` on the first `OpenContainer` and hands the opener what fits. `docs/engine/kit.md`.
- Vehicle seats and combat, M-OPENWORLD C1-C2: `VehicleSeat3D` and `Rider3D` (`mce/kit/seats3d.h`) let a character board a car with the Interact action, drive it with the player's input and step out (`VehicleEntered3D`, `VehicleExited3D`); `Health3D`, `Weapon3D`, `Projectile3D` and `apply_damage` (`mce/kit/combat3d.h`) add hitscan and projectile weapons with teams, armor, magazines, splash damage, stagger and ragdoll on death (`WeaponFired3D`, `WeaponHit3D`, `Damage3D`, `Died3D`). All opt-in per component; user guide 9.9 and 9.12.
- Docs: M-OPENWORLD milestone record and ROADMAP row (open-world game kit: scale, traffic and crowds, gameplay kit, content, integration sample).
- Road networks, M-OPENWORLD B1 (ADR-0046): a `.mcroads` asset lists junctions and roads (lanes each way, shape
  points, speed, sidewalk, priority, drive side) and the cook builds every lane, the connectors through each
  junction with their turns, conflicts and right of way (`none`, `priority`, `stop`, `signal`) and the traffic-light
  phases into `CHNK_ROADS` (`asset::RoadView`). `kit::RoadNetwork3D` places one and runs its lights on a saved
  clock; `mce/kit/roads.h` answers the nearest lane (heading-aware), points along a lane, a connector's light and
  seconds left, the quickest lane route and debug lines. MCP `asset_create` makes one (kind `RoadNetwork`); user
  guide chapter 29.
- Kit: city traffic on road networks (M-OPENWORLD B2). `TrafficDriver3D` drives a `Vehicle3D` along a placed `.mcroads`
  network: it keeps its lane, turns at junctions, follows the car ahead, stops at red lights and stop signs and gives way
  at junctions. `TrafficSpawner3D` keeps cars alive around the player (a prefab or the game's `TrafficSpawnHook`).
- Pedestrian crowds, M-OPENWORLD B3 (ADR-0048): `kit::CrowdSpawner3D` keeps up to `max_count` `kit::Pedestrian3D`
  walking the pavements (`sidewalk` of a `.mcroads` road) of a `RoadNetwork3D` in a ring around a focus entity or the
  camera and removes the ones that fall behind. Pedestrians carry no behaviour tree (a few numbers each), round
  corners or cross roads at junctions, wait at the kerb for the lights, step every tick, every 4th or every 16th by
  distance, and replay and save exactly. `mce/kit/crowd.h`; user guide chapter 29.
- Road networks (M-OPENWORLD B1 authoring): MCP `roads_generate` writes a street grid as a `.mcroads`, and
  `roads_info` reports what a network cooks to and what traffic would trip on: one-way lanes that end
  nowhere, and lanes cut off from the rest of the network. The editor draws road lanes while a 3D game plays
  (View > Roads). Traffic stops for pedestrians crossing in front (M-OPENWORLD B2 with B3 crowds).
- Docs: the M-OPENWORLD track B milestone marks B1 authoring and B2 pedestrian yielding done and lists the traffic's open items.
- Fix: cooking a `.mcroads` road network no longer reads freed memory while building junction connectors (ASan heap-use-after-free in the roads importer).
- ROADMAP status batch (2026-10-20): M-INVENTORY, M-SNOWCOVER, M-STRINGSED done with PR numbers; M-RAINFX in progress; M-CRAFT planned.
- editor: fuzz tests for the transform gizmo's move, rotate and scale drags over random hierarchies (M-GIZMOFUZZ); no defect found.
- Parallax occlusion mapping looks the same on every GPU: the parallax-shifted material maps were filtered by the sampler's
  anisotropic filter, which each driver implements its own way (an RTX 3070 and llvmpipe differed by 1.8% on the
  `parallax_cobble` golden; llvmpipe alone moved as far between 4x and 16x). The shader now filters those maps
  anisotropically itself (up to 4 trilinear taps along the pixel footprint) and marches the height map at one isotropic
  level. Same look as before at grazing angles; the `parallax_cobble` goldens (linux-gl, linux-sdlgpu) are re-baselined,
  and llvmpipe and lavapipe now agree on it to 0.08% (2.3% before).
- `-perf_capture` records `gpu_ms` for every frame (2D, split screen and overlays included): the player brackets
  the whole frame's command buffer with two GPU timestamps, where only the 3D stages had times before. The 3D
  stage columns are unchanged.
- `mce_player -split_views N` (2 to 4) draws the scene's primary 3D camera in N split-screen cells, for
  measuring GPU time against view count (e.g. `kit3d_tour`). A scene whose primary camera already has a
  `CameraView` keeps its own views.
- Rendering fixes from the first real-GPU run (RTX 3070): film grain picks its cell in integers (with the default 1.5 px cell,
  every third row and column sat on a cell edge and each driver rounded it its own way); parallax-shifted materials sample
  their maps with the mesh uv's gradients instead of the stepped uv's own (which differ between coarse and fine derivatives);
  and a scene that turns on a GI volume grows the shadow map before the probe captures bind it, not after (they sampled a
  deleted texture with a depth-compare sampler on that frame; NVIDIA warned of undefined behavior). Goldens refreshed:
  `filmic_lens` (GL, SDL GPU) and `parallax_cobble` (SDL GPU).
- SDL GPU backend (`MCE_RHI=sdlgpu`): `-perf_capture` now records `gpu_ms`, which was always 0 samples there. SDL GPU has no
  timestamp queries, so the device stands a fence in for each timestamp written outside a pass (`DeviceCaps::fence_timestamps`)
  and a waiter thread stamps the CPU time each one passes, with the GPU's idle time between submits taken out. The value is
  an upper bound of the GPU time (the wake-up latency is included, tens of microseconds). Forward3D's per-stage times stay
  GL/Metal only: each timestamp splits the submit, so only a measuring run's two frame timestamps use it.
- MCP `render_frame` / `render_sheet` with `"software": true` (and on a box with no display) now really draw with Mesa's llvmpipe on a
  machine that also has NVIDIA's EGL/GLX: besides `LIBGL_ALWAYS_SOFTWARE`, which only Mesa reads, the player is started with libglvnd
  pointed at Mesa (`__EGL_VENDOR_LIBRARY_FILENAMES`, `__GLX_VENDOR_LIBRARY_NAME`). Before, the "software" frame came from the GPU there.
  Two GPU tests no longer assume llvmpipe: the storage-image test writes a blue that is not a rounding tie, and the MCP software frame is
  compared to the window's within 0.5 % instead of byte for byte (first real-GPU run, RTX 3070).
- `sprites_2d -sprites 50000` no longer crashes (first real-GPU run): the sample sizes the frame arena (~540 bytes a
  sprite) and the geometry ring (96 bytes a sprite) from `-sprites`. A `LinearArena` overflow now prints one line
  in every build (which arena, how much was asked, its size) instead of a silent crash where asserts are off.
- `compress: auto` under `--textures bc` picks BC5 for a linear texture when at least 85% of its texels are unit-length
  normals (was 99%). Measured on 14 Poly Haven normal maps, 99% picked BC5 for 4 and 85% picks it for 13; colour maps
  pass under 1%. The texture importer's version is bumped, so `bc` cooks redo their textures once.
- Real-GPU test fixes from the RunPod RTX 4090 / Blackwell round: the golden check looks in `<os>-<backend>-nvidia/` first
  when the device is NVIDIA, which holds the `ibl_roughness` golden NVIDIA renders identically on three GPUs (one block
  of 4x MSAA box edges 0.97% from llvmpipe); `editor_play_smoke` runs one fixed tick a frame, so a fast GPU no longer
  ends its 90 frames before the first 60 Hz tick; `player_capture_no_display` also unsets `SDL_VIDEO_DRIVER`, the SDL 3
  spelling, so a box that sets it still exercises the offscreen fallback.
- SDL GPU `gpu_ms` resolves short frames: the fence waiter polls a fence for up to 2 ms before it blocks, so its
  stamps are microseconds late, not tens of microseconds. 2D frames on an RTX 4090 read p50 0.001 ms before (GL:
  0.008-0.026 ms), because their GPU work finished within the old wake-up lateness of the previous fence.
- Real-GPU round r6 (M-GPU-VERIFY): RTX 3070 against master, `ctest -L gpu`, goldens and the visual milestones agree with llvmpipe. `scripts/ci/gpu_compare.py` compares a windowed capture on the real GPU with llvmpipe, `scripts/ci/runpod_agent.sh` is the RunPod pod entry (self-terminates after 4 h); the milestone file says how to reach the NVIDIA driver (GL offscreen, Vulkan under Xvfb).
- Real-GPU round r7 (M-GPU-VERIFY): RTX 3080 Ti against master a1943396. The lens flare, translucency, lens rain, heat haze, underwater and sun shafts capture tests and goldens pass on GL and SDL GPU (goldens 3 of 3 runs each, 0 flakes) and match llvmpipe (0.00% differing pixels). Each pass's GPU cost at 1080p per tier is in `docs/milestones/M-GPU-VERIFY.md` (at High: translucency 0.02 ms, sun shafts 0.21 ms, the others under 0.1 ms).
- Real-GPU round r8 (M-GPU-VERIFY): RTX A2000 against master 747a0d43, for M-REFLECT2. The SSR blur, bump widening and velocity-hit
  tests, all of `test_render_gl` and the goldens pass on GL and SDL GPU (goldens 3 of 3 runs each, 0 flakes) and match llvmpipe
  (0.00 to 0.03% differing pixels). At 1080p `r.ssr.blur` costs 0.02 to 0.03 ms (0.10 ms with a rough floor filling the lower frame)
  and `r.ssr.motion` nothing measurable. A roughness ladder recommends a default `ssr_max_roughness` of 0.6 (not changed; numbers in
  `docs/milestones/M-REFLECT2.md`).
- Real-GPU round r9 (M-GPU-VERIFY): RTX A2000 against master 2d17e046, for M-WATER2. The water, underwater and water-optics
  tests and all of `test_render_gl` pass on GL and SDL GPU with llvmpipe's numbers, and `tour_river` and `13_water` match
  llvmpipe and lavapipe (0.00 to 0.01% differing pixels). At 1080p both water effects cost +0.59 ms (High) and +0.45 ms
  (Medium) of the main pass on `tour_river` and +0.94 / +0.68 ms on the `13_water` sea, mostly the reflection march; the pass
  break and copy stay at 0.07 to 0.11 ms. An intermittent `VK_ERROR_DEVICE_LOST` in the SDL GPU goldens (4 of 15 runs, on
  cases without water, not reproduced in the last 8) is recorded in `docs/milestones/M-GPU-VERIFY.md`.
- Real-GPU round r10 (M-GPU-VERIFY): RTX A2000 against master 93859201, for M-GI2. The GI cases and the goldens pass on
  GL with llvmpipe's numbers (66 of 66 goldens, `gi_thin_wall` included). At 1080p the city's following volume costs +4.5 ms
  of GPU time at High, visibility +0.8 ms on top; the fill is 1 probe a frame (767 frames, about 30 s), so the 16 x 3 x 16
  grid stands. One finding: the `gi_vis` shader-against-CPU test fails on NVIDIA SDL GPU only; the city also crashes in
  SpriteBatch and CommandBuffer with the committed component (recorded, not fixed). Metal and WebGPU (A30) stay open.
- Real-GPU round r11 (M-GPU-VERIFY): RTX 3070 (driver 580.65.06) against master 2d116c4b, for M-CLOUDSHADOW (row A31).
  The 15 cloud shadow cases pass on NVIDIA GL, NVIDIA Vulkan, llvmpipe and lavapipe with the same measurements, and the
  `tour_cloudshadow` capture matches llvmpipe to 0.00% of pixels. The pass costs 0.054 ms (Medium) and 0.076 ms (High) at
  1080p, 0.037 / 0.041 ms at 720p, and nothing on Low. One test-data finding: the `cloud_shadow` golden fails on NVIDIA
  SDL GPU (3 of 300 blocks, worst 0.955%) because the committed lavapipe golden is about 1% darker than the other three
  renderers in two far-ground blocks (recorded, not fixed).
- Real-GPU round r12 (M-GPU-VERIFY): RTX A2000 (driver 550.127.05) against master f20a5e77, for M-CAUSTICS (step 52e,
  row A32). The 16 caustics cases and the 36 water, underwater and cloud shadow cases pass on NVIDIA GL, NVIDIA Vulkan,
  llvmpipe and lavapipe; the `caustics` golden passes on both NVIDIA backends (worst block 0.088%) and the `tour_caustics`
  capture matches llvmpipe to 0.00% of pixels over 12/255. The pass costs 0.52 ms (Medium) and 1.03 ms (High) at 1080p,
  0.24 / 0.46 ms at 720p, and nothing on Low. One look finding, the same on every renderer: a light fringe where the water
  shows the reflected wall next to the refracted floor (0.29% of the frame), because the web is weighted by the flat
  plane's Fresnel where the water shows a reflection (recorded with its fix, not fixed). M-CAUSTICS is closed.
- M-GRENADE plan: thrown grenades for 09_openworld (`docs/milestones/M-GRENADE.md`), steps seam, feature, polish.
- Grenades (M-GRENADE 1): `Grenade3D` (a stack, fuse, throw speed, radius damage) and the engine-spawned `GrenadeLive3D`, system `kit_grenade`, events `GrenadeThrown3D` and `GrenadeBlast3D`. Action `Throw`. Docs: `docs/user-guide/09-physics.md`.
- Grenades in `samples/09_openworld` (M-GRENADE 2): the player carries three, B (pad: Back) throws one, the HUD shows the count, the ammo shop sells more and an arrest keeps the `ammo_kept` share. `AmmoShop3D` now also restocks `Grenade3D`.
- Docs (M-GRENADE 3): the grenade milestone is closed and struck through in the open-world gaps list. Record: `docs/milestones/M-GRENADE.md`.
- M-GROUNDMIST plan (docs only): `docs/milestones/M-GROUNDMIST.md` adds an opt-in `GroundMist` component and a pure mist level of the hour of day and `Weather.wetness` that the extract feeds into the existing volumetric height fog (or the exp² fog when volumetrics are off) for dawn mist banks that burn off, with no new shader and no new state; steps 13a to 13c.
- Morning mist, M-GROUNDMIST step 13a: the optional `GroundMist` component (strength, peak hour, rise and burn-off
  hours, base humidity, wet gain, weather damp, volumetric density, thickness, base height, exp2 fallback density,
  colour) and the pure `mist_level(GroundMist, hour, Weather*)` in `mce/kit/ground_mist.h` turn the hour of day and the
  wetness left by rain into a 0..1 level. There is no system and the level is not stored; nothing reads it yet (13b, 13c),
  so existing scenes are unchanged. Guide 9.19i.
- Morning mist drawn, M-GROUNDMIST step 13b: `Kit3DExtract` feeds the `GroundMist` level into its own copy of the
  volumetric fog (density, height falloff, base height, albedo) or, when volumetric fog is off or the tier drops it, into
  the exp2 fog (density, colour), one path per frame. `Environment3D` is never written and a scene without a
  `GroundMist`, with `enabled` 0 or at level 0 renders as before. Guide 9.19i.
- Luau morning mist and the weather sample's `GroundMist`, M-GROUNDMIST step 13c (milestone closed): `weather.mist_strength()`, `mist_peak_hour()`, `mist_rise()`, `mist_burn()`, `mist_base_humidity()`, `mist_wet_gain()`, `mist_weather_damp()`, `mist_density()`, `mist_thickness()`, `mist_base_height()`, `mist_exp2_density()`, `mist_color()` (three numbers) and `mist_enabled()` read the first `GroundMist` (`mce/kit/ground_mist.h`) and `weather.set_mist{strength=, peak_hour=, rise_hours=, burn_hours=, base_humidity=, wet_gain=, weather_damp=, density=, thickness=, base_height=, exp2_density=, color={r,g,b}, enabled=}` writes it; `weather.mist_level()` (`mist_level` on the current `Environment3D.time_of_day` and the first `Weather`, 0 without a clock) is read-only. Every set key is optional and clamped to the component's Range (`color` lanes 0 to 1; `enabled`: any non-zero number is 1); an unknown key, a non-number (NaN included), a `color` that is not three numbers or a scene without the component (or a world without weather) raise a named Luau error and write nothing, and the setter never adds the component. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Weather entity carries a `GroundMist` (defaults; entity count stays 14), the `WorldClock` now starts at 5:00 instead of noon so the mist builds toward its 6:00 peak (the sun and fog of the whole run are dawn light now), and the script logs `mist:` every 150 ticks. The scene's state hash changes (600 ticks aceef9431064393b, 2700 ticks f529d3a117ae4aba, each from the built `mce_player`); `GroundMist` leaves `sample_coverage.allow` and `capabilities.md` was regenerated for it. User guide 9.19i, 08-3d, 18 and 27.3.
- Editor, M-GROUP: Ctrl+G groups the selected entities under a new parent and Ctrl+Shift+G dissolves selected parents; both are in the Edit menu and keep every entity where it is in the scene.
- editor: group and ungroup are fuzzed against a plain parent model, with world positions and one undo entry checked (M-GROUPFUZZ).
- editor: transform_group and the MCP tool entity_transform_group turn and resize a selection as one body about a pivot, in one undo step (M-GROUPXFORM).
- editor: Edit > Turn and resize... turns and resizes the selection as one body about its middle or a chosen pivot (M-GROUPXFORM).
- M-HALO plan and seam (step 54a): `docs/milestones/M-HALO.md` plans ice-crystal halo optics on the cirrus layer: a
  22 degree ring and two sun dogs round the sun and a fainter ring round the moon, visible only through the cirrus
  and drawn in the sky shader. This step adds only the data: `render::Halo` (`strength`, `sun_dogs`, `moon`,
  `dispersion`, `enabled`; strength 0 = off) with `Scene3D::set_halo()` / `halo()`, the quality field
  `QualitySettings::halo` (Low off), the saved convar `r.halo` and `apply_quality(quality, halo)` with clamping.
  Nothing draws or fills it yet; every frame is as before.
- M-HALO sky shader (step 54b): the sky now draws `render::Halo` through the cirrus layer: a 22 degree ring round the
  sun with a sharp inner edge, a soft glow outside and a faint colour fringe (red inside, blue outside; `dispersion`),
  two sun dogs on the sun's horizon line 22 degrees from it (`sun_dogs`; brightest at a low sun, gone above about 60
  degrees) and a faint ring round the moon by night (`moon`). The sun's ring and dogs need the sun disk and a sun at
  least 5.7 degrees up (full from 11.5): while the moon holds the light (the disk dropped) none is drawn round it, and
  the sun's fade is done before the moon can take the light at dusk, so nothing pops. It shows only where the cirrus
  streaks are (a clear sky, a gap between the streaks or cirrus coverage 0 shows none), sits behind the low cloud layer
  and the fog, and the water reflects it. The ring's edge is never thinner than 1.5 pixels, so it does not crawl.
  `PassU` takes its last free `vec4` (`p_halo`, size unchanged; the next sky feature needs a growth seam). The CPU twin
  is `mce/render/halo.h`. Strength 0 (the default), `enabled` false, the Low tier and `r.halo 0` draw every frame
  exactly as before; the IBL and reflection probes do not see the halo.
- M-HALO kit component and Luau (step 54c): the opt-in `Halo` component (`mce/kit/halo.h`, one per scene, registered by
  `install_weather`, no system, nothing stored: `strength`, `sun_dogs`, `moon`, `dispersion`) and the pure helper
  `halo_level(halo, cirrus_cover)` (`strength` times a smoothstep of the cirrus cover, 0 up to 0.1 and full from 0.5;
  `strength` 0 is exactly 0, NaN falls back to the defaults). `Kit3DExtract` feeds `render::Halo` from it every frame
  through `apply_quality`, so the Low tier and `r.halo 0` switch it off; a scene without a `Halo`, a `Cirrus` or a
  `Weather`, or with an equirect sky texture, renders as before. Luau: `weather.set_halo{strength=, sun_dogs=, moon=,
  dispersion=}`, the getters `weather.halo_strength()` and so on, and the read-only `weather.halo_level()` (named errors,
  each value clamped to 0..1, nothing written on an error), typed in the Luau definitions; the user guide (8.5, 27.3).
- Halo sample and docs, M-HALO step 54d (closes the milestone): `samples/12_weather` carries a default `Halo` on its Weather
  entity (the entity count stays 14) and its script logs `halo:` (strength and `weather.halo_level()`) every 150 ticks next
  to `cirrus:`, pinned in `weather_test.cmake`; no other sample moves. The user guide's sky section (8.5) now says what the
  halo is, its defaults, that the Low tier turns it off, that it needs cirrus, the sun disk and a sun above about 5.7
  degrees (the moon's ring at night) and that it has no shadow and no IBL; the samples table (18) points at the sample. The
  M-HALO record and ROADMAP row are done, `Halo` left the sample-coverage allowlist and `capabilities.md` is regenerated.
- Kit (M-HEALSHOP 1): `HealShop3D` heals a hurt buyer with a `Wallet3D` for cash. Record: `docs/milestones/M-HEALSHOP.md`.
- M-HEATHAZE plan: opt-in heat haze (up to eight sphere volumes bend the picture behind them with a rising noise
  field, masked by the opaque prepass depth so a nearer object stays sharp, as a post pass before bloom),
  `render::HeatHaze`, kit `HeatHaze3D`, `r.heat_haze` (steps 43a to 43f); nothing is built yet.
- Heat haze seam, pure helpers and quality, M-HEATHAZE steps 43a and 43b: `render::HeatHaze` / `HeatHazeVolume` (up to `kHeatHazeMaxVolumes` = 8 world-space spheres) and `PostFx::haze` in `scene3d.h`, `Forward3DStats::heat_haze_volumes`, the private `haze_pipe_` (released in `shutdown`) and the `record_heat_haze` declaration in `forward3d.h`; `mce/render/heat_haze.h` (`heat_haze_project`, `heat_haze_frame`, `heat_haze_falloff`, `heat_haze_hash`; narrow header, no `scene3d.h`), `QualitySettings::heat_haze` (Low off) and `heat_haze_volumes` (0 / 4 / 8), the convar `r.heat_haze` (0 = the frame without the haze) and the `PostFx::haze` clamps, count trim and non-finite-centre drop in `apply_quality(quality, shadows, post)`. Nothing draws it yet (the pass is 43c), every frame is unchanged.
- Heat haze pass, M-HEATHAZE step 43c: with `PostFx::haze.count` above 0 and a volume on screen, Forward3D bends the picture behind each haze sphere right after the lens rain and before bloom (after TAA, depth of field, motion blur, the exposure histogram, the flare and the lens rain, so the haze neither pumps the exposure nor enters the TAA history, and the flare and the drops bend too): a two-octave value noise on `heat_haze_hash` rising at `rise`, `scale` times finer, `strength` strong inside the projected disc with a `softness` rim, masked by the half-resolution opaque prepass depth (an object in front of the sphere's near surface stays sharp, and a lookup that would pull such an object into the haze keeps the undisplaced pixel), repeating seamlessly on the scene clock; fills `Forward3DStats::heat_haze_volumes`. No volume, the Low tier, `r.heat_haze 0`, a render-to-texture view or no volume on screen record no pass, so the frame is unchanged bit for bit. Medium draws up to 4 volumes, High up to 8.
- Heat haze as data, M-HEATHAZE step 43d: the optional `HeatHaze3D` component (`mce/kit/heat_haze.h`, any number of entities, the first eight in entity id order are read: `enabled`, `radius`, `strength`, `rise`, `scale`, `softness`, `offset_y`, `fire_follow`) and the Kit3DExtract feed that fills `post.haze` from the entities' world positions (the same render-relative space as the lights and meshes, so a floating-origin rebase needs nothing) through the tier, `r.heat_haze` and the Range clamps; `fire_follow` scales the strength by the entity's point light (flicker included). A scene without the component, or with it disabled, is unchanged. Limits: the pass records nothing when the prepass pipeline does not exist (SSAO, SSR, contact shadows and the edge outline all off at startup; one log warning says so); an object less than 0.5 m in front of the sphere's near surface is partly displaced (the depth mask uses the sphere's nearest point for the whole disc); with several overlapping volumes only the nearest one takes part in the pulled-in check; an orthographic view is unsupported.
- Heat haze sample and docs, M-HEATHAZE steps 43e and 43f: `kit3d_tour` has the `tour_haze` scene (`samples/kit3d_tour/gen_haze.py`: a flickering campfire under a `HeatHaze3D` with `fire_follow`, a backdrop grid of tinted spheres and a thin pole in front that stays sharp), the headless test `sample_kit3d_tour_haze_headless` and the GPU capture `sample_kit3d_tour_haze_gpu`; user guide section 8 describes the heat haze pass, its depth mask, tiers, `r.heat_haze`, `HeatHaze3D`, `PostFx::haze` and the limits; M-HEATHAZE is done.
- Editor, M-HIERFILTER: the Hierarchy has a "Filter by name" box; it shows the entities whose name contains every word typed, with their parents, hits in colour.
- mcp: new tools `entity_set_parent`, `entity_rename`, `entity_group`, `entity_ungroup` and `entity_reset_transform` build and reshape a hierarchy headless (M-HIERTOOLS 1).
- mcp: new tools `entity_move` (reorder) and `entity_batch_rename` (pattern with numbers) complete the hierarchy tools (M-HIERTOOLS 2).
- Kit (M-HITMARKER): `HitMarker3D` (`mce/kit/hit_marker.h`): a shot that lands on a living `Health3D` (and a kill) lights a timer the HUD binds to. Sample: white x / red X on the `09_openworld` crosshair. Record: `docs/milestones/M-HITMARKER.md`.
- Kit (M-HITMARKER sound): `HitMarker3D.hit_clip` / `kill_clip` play a 2D tick on a landed shot and a ding on a kill; the sample has both. Record: `docs/milestones/M-HITMARKER.md`.
- Kit (M-IMPACTFX): `ImpactFx3D` (`mce/kit/impact_fx.h`): a pooled particle emitter that jumps to each `WeaponHit3D` point and bursts. Sample: sparks where the player's (and anyone's) shots land. Record: `docs/milestones/M-IMPACTFX.md`.
- Kit, Luau (M-ITEMCD): consumables with a `cooldown` stat start a `Cooldown` status (`cd:<item>`) and cannot be used again until it ends; `StatusKind::Cooldown`, `status.add(.., "cooldown", ..)`. Closes the M-ITEMFX open item. Docs: `docs/engine/kit.md`.
- Kit (M-ITEMCD 2): a `cooldown_group` item stat makes every item of the group share one cooldown (`cdg:<group>`). Record: `docs/milestones/M-ITEMCD.md`.
- Kit (M-ITEMFX 1): using a consumable with a `heal` stat heals the user's `Health3D` (capped at `max`) and sends `ItemHealed`; at full health or on a dead body the drink is refused (nothing consumed, `ItemUsed.consumed` 0). Users without a `Health3D` consume as before. Docs: `docs/engine/kit.md`.
- Kit (M-ITEMFX 2): worn items' `armor` and `max_health` stats add to the wearer's `Health3D` (armor within 0..1, max at least 1) as a delta remembered in `Equipment.armor_applied` / `max_applied`, so unequipping restores the base. `Equipment` gains the two saved, read-only fields. Docs: `docs/engine/kit.md`.
- Sample (M-ITEMFX 3): `samples/12_loot`'s hero is wounded, drinks a healing potion and wears a helm that adds armor and max health; the headless test pins `health 65/120 armor 0.2`. Docs: `18-samples.md`. Closes M-ITEMFX.
- Kit (M-KILLCOUNT): `Wanted3D.kills` counts the deaths an entity caused. Sample: a KILLS counter on the `09_openworld` HUD. Record: `docs/milestones/M-KILLCOUNT.md`.
- M-LAMPGLOW plan: an `emissive_follow` field on `LightFlicker3D` so a lamp mesh dims with its flickering light, render-side only (steps 37a to 37c); nothing is built yet.
- Lamp glow, M-LAMPGLOW steps 37a and 37b: `LightFlicker3D` gets `emissive_follow` (0..1, default 0) and the pure `light_flicker_emissive_scale`; `Kit3DExtract` multiplies the `emissive_tint` of the entity's own mesh instance by it at the frame's render clock, so a bulb dims with its light; nothing is written or hashed, and 0 is bit-identical.
- M-LAMPGLOW step 37c: the milestone and the ROADMAP row are closed (the user guide already describes `emissive_follow`).
- editor: clicking in the 2D viewport now picks the top-most sprite when layers go below zero; before, a sprite on a negative layer was picked over one on layer 0 or above (found by a new fuzz, M-LASTFUZZ).
- editor: a Layout panel (Window menu) gathers align, space, flip, snap, grid and ring copies, turn and resize, and randomize with a live read-out of the selection (M-LAYOUTPANEL).
- editor: new `array_duplicate` core command copies the selection into a columns x rows grid at a fixed step as one undo entry, refusing bad input and more than 4096 copies; the MCP tools and the Edit menu entry follow (M-LAYOUTTOOLS 1).
- mcp: new tools `entity_align`, `entity_distribute`, `entity_snap`, `entity_flip` and `entity_match_transform` lay out several entities of the open scene (M-LAYOUTTOOLS 2).
- mcp: new tool `entity_array_duplicate` copies entities into a grid at a fixed step in one undo step (M-LAYOUTTOOLS 3).
- editor: Edit > Array duplicate... copies the selection into a columns x rows grid at a step you set, as one undo step (M-LAYOUTTOOLS 4).
- M-LEAFFALL plan (docs only): `docs/milestones/M-LEAFFALL.md` adds an opt-in `LeafFall` component (a leaf-fall strength from the `Season` autumn weight or a manual floor, with pure `leaf_fall_amount` and `leaf_fall_look` helpers) that `Kit3DExtract` turns into a local, camera-following `render::ParticleEmitter` only (slow drifting leaves pushed by the scene wind and tinted by the season foliage tint), with no shader, no render field, no new system state and no component written, plus Luau `weather.set_leaf_fall` and `weather.leaf_falling()` and a `12_weather` sample; steps 21a to 21d. Follow-up of M-SEASONS, M-WEATHER, M-RAINFX, M-METEOR and M-FREEZE.
- Autumn leaf fall as data, M-LEAFFALL step 21a: the optional `LeafFall` component (autumn window phases, a manual floor, rate, spawn box, size, lifetime, fall speed, wind follow, leaf colour and tint follow, particle budget, seed, strength) and the pure `leaf_fall_amount` and `leaf_fall_look` in `mce/kit/leaf_fall.h`. There is no system and nothing is stored; nothing reads it yet (21b to 21d), so existing scenes are unchanged; the `12_weather` scene carries a `LeafFall`. Guide 9.19s.
- Autumn leaf feed, M-LEAFFALL step 21b: `Kit3DExtract` reads the first `LeafFall` (with the first `Season`, `WorldClock`, `Weather`, `WindGust` and `WindDirection`; day 0 hour 0 without a clock, the manual floor without a `Season`, calm without a `Weather`) and, at an amount above 0, adds one local `render::ParticleEmitter` from `leaf_fall_look` (id `0xFFFF0001`, above the camera by `height_m`, following it, alpha blended, no collision), counted in `stats_.particle_emitters`. `LeafFall`, `Season`, `WorldClock`, `Weather` and every `ParticleEmitter3D` are never written; a scene with no `LeafFall`, `enabled` 0, `strength` 0 or an amount of 0 adds nothing and renders as before. `QualitySettings` has no particle field, so the Low tier halves the rate and the particle budget. No shader or render-struct change.
- Luau leaf fall, M-LEAFFALL step 21c: `weather.set_leaf_fall{enabled=, autumn_start=, autumn_full=, autumn_end_full=, autumn_end=, manual=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, fall_speed=, wind_follow=, leaf_color={r,g,b}, tint_follow=, max_particles=, seed=, strength=}` writes the first `LeafFall` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `LeafFall` raises a named error and writes nothing; it never adds the component), the getters `weather.leaf_fall_<key>()` (`weather.leaf_fall_leaf_color()` returns `r, g, b`) and the read-only `weather.leaf_falling()`, the leaf amount 0..1 from the kit helper on the first `Season` at the first `WorldClock`'s day and hour (the same amount the renderer draws; the manual floor with no `Season`, the fixed start phase with no clock). Typed in `mce.d.luau`. `samples/12_weather` sets `manual` 0.6 on its `LeafFall` (its Season never reaches autumn in the run) and logs `leaves:` every 150 ticks; its expectations move, nothing else.
- M-LEAFFALL step 21d (docs and close): guide section 9.19s completed and the 08-3d Leaves fall paragraph, the milestone record and its follow-ups; docs only.
- M-LENSFLARE plan: an opt-in sun lens flare (glare halo, ghosts along the sun-to-centre axis, optional starburst), occluded by scene depth and added before bloom, render-side only (steps 38a to 38f); nothing is built yet.
- M-LENSFLARE step 38a: the render-side data seam for the sun lens flare (`render::LensFlare` and `PostFx::flare` in `scene3d.h`, `Forward3DStats::lens_flare` / `lens_flare_strength` and the private flare pipeline and target members in `forward3d.h`, released in the destroy paths), nothing reads it yet, every frame is unchanged.
- Lens flare pure helpers and quality, M-LENSFLARE step 38b: `mce/render/lens_flare.h` (`lens_flare_project`, `lens_flare_horizon_fade`, `lens_flare_edge_fade`, `lens_flare_ghost_layout`, `lens_flare_frame` and the fixed ghost tables; narrow header, no `scene3d.h`), `QualitySettings::lens_flare` (Low off) and `lens_flare_starburst` (High only), the convar `r.lens_flare` (0 = the frame without the flare) and the `PostFx::flare` clamps in `apply_quality(quality, shadows, post)`. Nothing draws it yet (the passes are 38c). `quality.h` include fan-out: two new fields only.
- Sun lens flare passes, M-LENSFLARE step 38c: with `PostFx::flare.enabled` and the sun on screen, Forward3D adds a soft halo, tinted ghost discs along the sun-to-centre axis and (High only) a starburst after depth of field, motion blur and the exposure histogram and before bloom, occluded by a 32-tap 1x1 sample of the half-resolution opaque prepass depth around the sun (opaque geometry only; the prepass is drawn for it when SSAO, SSR, contact shadows and the water did not, and the flare is skipped when `Forward3DDesc` turns all three screen-space effects off). It sits on the sky's sun disk (the light's direction) and fills `Forward3DStats::lens_flare` / `lens_flare_strength` (the CPU strength, before the GPU occlusion). Off (the default), the Low tier, `r.lens_flare 0`, a sun behind the camera, below the horizon or off screen record no pass, so the frame is unchanged bit for bit.
- Sun lens flare as data, M-LENSFLARE step 38d: the optional `LensFlare3D` component and the pure `lens_flare_visibility` (`1 - cloud_dim * max(cloud cover, rain)`) in `mce/kit/lens_flare.h`, and the Kit3DExtract feed that fills `post.flare` (visibility from the post-quality cloud cover and the first Weather's rain). A scene without the component, or with it disabled, is unchanged; nothing is written to the world. Guide 08-3d.
- Lens flare in the tour, M-LENSFLARE step 38e: the `kit3d_tour` world entity gets a default `LensFlare3D`, so a sample places the component and the temporary sample-coverage allow-line is gone. The tour's entity pin stays 23 (the component is on the existing `Environment3D` entity); the tour's default sun is high and out of view, so the flare is inert there until a scene lowers the sun.
- M-LENSFLARE step 38f: the user guide describes the sun lens flare (halo, ghosts, starburst, depth occlusion, quality tiers, `r.lens_flare`, `LensFlare3D`, cloud and rain dimming), the milestone and the ROADMAP row are closed.
- M-LENSFLARE follow-up (38g): `samples/11_daynight` gets a second scene, `scenes/sunrise.mcscene`, with a low dawn sun in view half behind a building edge and a `LensFlare3D`, so the sun lens flare is visible in a sample capture (`sample_daynight_sunrise_headless`, GPU `sample_daynight_sunrise_gpu`); the default `daynight` scene and every hash are unchanged.
- M-LENSFLARE follow-up (38h): `Kit3DExtract` now runs the sun lens flare through `render::apply_quality`, so the Low tier, the Medium starburst drop, `r.lens_flare 0` and the `Range` clamps reach the frame (the raw feed ignored them).
- M-LENSRAIN plan: opt-in rain on the camera lens (a procedural field of refracting water drops with a faint run
  behind the big ones and a soft blur between them, wetted by rain and dried after, as a post pass before bloom),
  `render::LensRain`, kit `LensRain3D` with an integer `wet_q` wetness, `r.lens_rain` (steps 42a to 42f); nothing is
  built yet.
- Lens rain seam, pure helpers and quality, M-LENSRAIN steps 42a and 42b: `render::LensRain` and `PostFx::rain` in `scene3d.h`, `Forward3DStats::lens_rain` / `lens_rain_amount`, the private `rain_pipe_` (released in `shutdown`) and the `record_lens_rain` declaration in `forward3d.h`; `mce/render/lens_rain.h` (`lens_rain_wetness_step`, `lens_rain_frame`, `lens_rain_hash`; narrow header, no `scene3d.h`), `QualitySettings::lens_rain` (Low off) and `lens_rain_layers` (0 / 1 / 2), the convar `r.lens_rain` (0 = the frame without the rain) and the `PostFx::rain` clamps in `apply_quality(quality, shadows, post)`. Nothing draws it yet (the pass is 42c), every frame is unchanged.
- Lens rain pass, M-LENSRAIN step 42c: with `PostFx::rain.enabled` and a wet `amount`, Forward3D draws water drops on the camera lens right after the lens flare and before bloom (after TAA, depth of field, motion blur and the exposure histogram, so the drops neither pump the exposure nor enter the TAA history): procedural drops on one (Medium) or two (High) screen-fixed grids picked by `lens_rain_hash`, each a lens that shows the scene around it mirrored (the sampled radius growing to a bright rim), trails behind the big drops as they fall at about `fall_speed` view heights a minute, a tent blur of the wet glass between them, drops that fade in and out with the wetness and over their fall cycle on the scene clock (repeating every 600 s without a pop), and fills `Forward3DStats::lens_rain` / `lens_rain_amount`. Off (the default), amount 0, the Low tier, `r.lens_rain 0` or a render-to-texture view record no pass, so the frame is unchanged bit for bit.
- Lens rain as data, M-LENSRAIN step 42d: the optional `LensRain3D` component (`mce/kit/lens_rain.h`) with the integer runtime state `wet_q` advanced by the `kit_lens_rain` system from the first Weather (rises toward its intensity under rain or storm in about 4 s, dries in about 40 s, both divided by `wet_rate`), and the Kit3DExtract feed that fills `post.rain` (`amount = wet_q / 2^24`, through the tier and `r.lens_rain`). A scene without the component, or with it disabled, is unchanged.
- Lens rain sample and docs, M-LENSRAIN steps 42e and 42f: `kit3d_tour` has the `tour_lensrain` scene (`samples/kit3d_tour/gen_lensrain.py`: lit spheres and coloured lamps, a `Weather` told to rain, a `LensRain3D`), the headless test `sample_kit3d_tour_lensrain_headless` and the GPU capture `sample_kit3d_tour_lensrain_gpu`; user guide section 8 describes the lens rain pass, `LensRain3D`, `PostFx::rain` and `r.lens_rain`; M-LENSRAIN is done.
- M-LIGHTCOOKIE plan: opt-in light cookies (a texture projected by a spot light, or tiled over the sun, that shapes its light: window grids, foliage dapples, flashlight masks) in the forward local-light loop, the sun term and the volumetric light injection, render-side only (steps 40a to 40i); nothing is built yet.
- Light cookies, step 40a: the data-only seam (`PointLight::cookie*`, `render::SunCookie`, the `Forward3DDesc`/`Forward3DStats` fields and `rhi::bank::kLightCookies`); nothing reads it yet, frames are unchanged.
- Light cookie pure helpers and quality, M-LIGHTCOOKIE step 40b: `mce/render/light_cookie.h` (`spot_cookie_matrix`, `spot_cookie_edge`, `sun_cookie_uv`, `cookie_lod`, `cookie_lod_sun`, `plan_cookies` with `CookiePlan`, `GpuCookieRecord` and `cookie_record`; narrow header, no `scene3d.h` or `clusters.h`), `QualitySettings::light_cookies` (every tier), `light_cookie_size` (128 / 256 / 512), `light_cookie_layers` and `light_cookie_lights` (4 / 8 / 16), the convar `r.light_cookies` (0 = plain lights) and the clamps in `apply_quality(quality, PointLight&)` and `apply_quality(quality, SunCookie&)`. Nothing draws it yet (the bake and the shaders are 40c to 40f). `quality.h` include fan-out: four new fields and two overloads only.
- Light cookies as data, M-LIGHTCOOKIE step 40g: the optional `LightCookie3D` (a spot light's cookie, on the entity with the `SpotLight3D`) and `SunCookie3D` (one per scene) components in `mce/kit/light_cookie.h`, registered by `install_kit3d`, and the Kit3DExtract feed that fills `PointLight::cookie*` and `DirectionalLight::cookie` through `render::apply_quality` (tier, `r.light_cookies` and the Range clamps apply at the extract; `roll_speed_deg` and `scroll` advance from the render clock and are never written back). A scene without the components is unchanged and nothing draws a cookie yet. Guide 08-3d.
- Light cookie atlas, M-LIGHTCOOKIE step 40c: `Forward3D` bakes each distinct spot-light cookie texture of a frame into one layer of a shared atlas (the tier's 128 / 256 / 512 texels, its mip chain packed beside it in the layer, since the RHI renders into a layer and a viewport but not into a mip; one fullscreen draw per level, only when a layer's texture, generation or residency changed), uploads the cookie records to `rhi::bank::kLightCookies` and fills `Forward3DStats::cookie_lights` / `cookie_layers`. The atlas shares sampler bank 2 with the third decal texture: a frame with a cookie draws decals from at most two textures (a third texture's decals are dropped with a one-time warning); a frame without one binds bank 2 as before. `-r.light_cookies 0` at startup creates no bake pipeline or atlas; the cvar and the tier are also read every frame. Frames without cookies are bit-identical.
- Spot light cookies in the lit pass, M-LIGHTCOOKIE step 40d: a spot light's cookie (`PointLight::cookie`, `cookie_strength`, `cookie_roll`, `cookie_edge`, or a `LightCookie3D` through the kit extract) now shapes its light on meshes and terrains: the texture's rgb multiplies the light's colour inside the cone (a stained-glass cookie tints), sampled with an explicit mip from the pixel's footprint, before the local shadow lookup (a black texel skips the shadow taps). Spot cookies only (the sun's and the volumetric shafts are 40e and 40f); no cookie, strength 0, `-r.light_cookies 0` or `Forward3DDesc::light_cookies` false draw today's frame bit for bit.
- Sun cookies, M-LIGHTCOOKIE step 40e: the sun's cookie (`DirectionalLight::cookie`, or a `SunCookie3D` through the kit extract) now tiles its texture over the ground, each point carried there along the sun's direction (one repeat per `size` metres, shifted by `offset`, turned by `roll`; on flat ground the pattern stays put however the sun moves, and the camera's absolute position is folded in so it keeps its precision and its place far from the origin and across a rebase) and multiplies the sun's direct term on meshes and terrains, after the cascade and contact shadows, never the ambient, the sky or the reflections: leaf dapples and cloud shade. The sun takes atlas layer 0 of the same cookie atlas (counted against the tier's layers first) and is read with one bilinear fetch inside its packed level (four wrapped point reads along the level's border), so the tiling has no seam and the spot cookies are unchanged. `Forward3DStats::sun_cookie` reports it; no cookie, strength 0 or `-r.light_cookies 0` draw today's frame bit for bit.
- Cookie light shafts, M-LIGHTCOOKIE step 40f: the volumetric fog's light injection now reads the spot cookies and the sun's cookie too, so a window-grid spot or sun draws a lattice of shafts in `Volumetrics` fog (each froxel reads the cookie at the one mip level nearest its cell's size, at the bank the injection has free of decals). Fog without a cookie, and frames without `Volumetrics`, are unchanged bit for bit.
- Light cookies in the tour, M-LIGHTCOOKIE step 40h: `kit3d_tour` gets a third scene `scenes/tour_cookie.mcscene` (a room with a window wall, a `SpotLight3D` with a `LightCookie3D` window grid and volumetric shafts, and a `SunCookie3D` leaf dapple over the terrain; named to sort after `tour`, so the default run and its hash are unchanged), its two textures from the deterministic `samples/kit3d_tour/gen_cookies.py`, `sample_kit3d_tour_cookie_headless` and a `slow` GPU capture `sample_kit3d_tour_cookie_gpu`; the two temporary sample-coverage allow-lines are gone.
- Light cookies documented, M-LIGHTCOOKIE step 40i: the `08-3d` guide gets the full light-cookie paragraph (spot and sun forms, the sampler-bank sharing with decals, tier caps, `r.light_cookies`, Luau and MCP reach) and the `PointLight` / `DirectionalLight` table rows; the milestone is closed and its ROADMAP row is done.
- M-LIGHTNINGBOLT plan (docs only): `docs/milestones/M-LIGHTNINGBOLT.md` gives lightning strikes a deterministic world position near the camera, makes `ThunderDelay` use the real distance and draws a procedural jagged emissive bolt (and an optional point light) for the flash ticks, reusing an existing draw path; steps 11a to 11d.
- Strikes with a place, M-LIGHTNINGBOLT step 11a: the optional `LightningBolt` component (ranges, `ground_y`, bolt
  authoring, the last strike saved) gives each `kit_lightning` strike a deterministic ground position near the primary
  camera (own hash stream `counter * 4 + 2/+3`, so strike times and delays of existing scenes do not move).
  `LightningStruck` gains `has_pos`, `distance_m` and `pos`; `ThunderDelay` uses `distance_m` for delay and gain when
  `has_pos` is set and is unchanged otherwise. A scene without a `LightningBolt` is bit-identical. Guide 9.19g.
- A visible lightning bolt, M-LIGHTNINGBOLT step 11b: `build_bolt` / `build_bolt_fork` (pure, deterministic midpoint
  displacement from the strike point and `Lightning.counter`, at most 129 points, optional side fork) and a
  `Kit3DExtract` draw as emissive box segments of one unit box mesh (no shader or pass), brightest on the first flash
  tick with a hashed re-strike on the second, an optional blue-white `PointLight` when `light_intensity` > 0. Nothing
  is drawn outside a flash, outside a Storm, with `enabled` 0 or on the Low tier; the extract writes no component. A
  scene without a `LightningBolt` is bit-identical. Guide 9.19g.
- Luau lightning bolt and the weather sample's `LightningBolt`, M-LIGHTNINGBOLT step 11d (milestone closed): `weather.bolt_min_range()`, `bolt_max_range()`, `bolt_ground_y()`, `bolt_height()`, `bolt_width()`, `bolt_segments()`, `bolt_jitter()`, `bolt_fork()`, `bolt_enabled()`, `bolt_light()` and `bolt_light_radius()` read the first `LightningBolt` (`mce/kit/lightning_bolt.h`) and `weather.set_bolt{min_range=, max_range=, ground_y=, height=, width=, segments=, jitter=, fork=, light=, light_radius=, enabled=}` writes it; `weather.bolt_distance()`, `weather.bolt_pos()` (returns `x, z`) and `weather.bolt_active()` read the last strike (engine-written, read-only). Every set key is optional and clamped to the component's Range (`segments` rounded down; `fork` and `enabled`: any non-zero number is 1); an unknown key (strike_x included), a non-number (NaN included) or a scene without the component (or a world without weather) raise a named Luau error and write nothing. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Lightning entity carries a `LightningBolt` (light off), so storm strikes get a place and draw a bolt, and the script logs `bolt:` every 150 ticks (entity count stays 14). The scene's state hash changes (600 ticks 2b69c42a66944b6e, 2700 ticks bc51d8556ec69593, each identical on two runs of the built `mce_player`); `LightningBolt` leaves `sample_coverage.allow`. User guide 9.19g, 18 and 27.3.
- MCP, M-LINTALL: `scene_lint_all` lints every scene and prefab under assets/ in one call.
- Editor, M-LINTFIX: `fix_scene_lint` repairs every scene lint finding in a loaded document (empty and duplicate names, a missing parent or reference, a transform that is not a number, a zero scale); the CLI and MCP front ends follow.
- Editor, M-LINTFIX: `mce_scene_lint --fix` repairs a scene's lint findings and rewrites the file in the canonical text.
- MCP, M-LINTFIX: `scene_lint_fix` repairs what `scene_lint` finds in a saved scene and writes the file in the canonical text.
- MCP, M-LINTFIXALL: `scene_lint_all` takes `fix: true` and repairs every scene and prefab under assets/ in one call.
- Docs, M-LINTFIXALL: the milestone record is closed (step 1 merged in #823).
- Editor, M-LINTLOOP: scene lint reports parents that loop back (`parent_cycle`) and `fix_scene_lint` breaks the loop.
- Docs, M-LINTLOOP: the milestone record is closed (step 1 merged in #826).
- Kit (M-LOOTVIS 1): `LootDrop` draws its pickups (`mesh`, `tint`, `mesh_scale`, `lift`); `ItemHotkey3D` uses the first consumable on the `UseItem` action. `09_openworld` walkers drop bandages and medkits, H uses one, the HUD lists the bag. Record: `docs/milestones/M-LOOTVIS.md`.
- Editor, M-MATCHXFORM: Edit > Match to anchor copies the first selected entity's position, rotation or scale onto the other selected entities.
- editor: group_bounds and the read-only MCP tool entity_bounds report the world box, middle, size and diagonal of a group of entities (M-MEASURE).
- Docs (M-MELEE): plan for the melee attack in 09_openworld. Record: `docs/milestones/M-MELEE.md`.
- Kit (M-MELEE 1): `Melee3D` swings at everything in front of the attacker (cone, reach, windup, rate) and pushes `MeleeSwung3D`. Record: `docs/milestones/M-MELEE.md`.
- Sample (M-MELEE 2): the 09_openworld player has a `Melee3D`: V or a right-stick click swings at what is in front. Record: `docs/milestones/M-MELEE.md`.
- Docs (M-MELEE 3): the melee milestone is closed except for a swing sound. Record: `docs/milestones/M-MELEE.md`.
- CI: new `Metal` workflow (`.github/workflows/metal.yml`) builds `macos-release` with GPU tests on a hosted macOS runner and runs `test_shader_cross`, `test_rhi_metal`, the 14 SSR cases, `test_golden_gl` and the `tour_reflect` tests on the Metal backend; logs and the `tour_reflect` frame are uploaded as an artifact. On demand and on edits to the workflow; not a PR gate. Results and the limits of the virtual GPU: `docs/milestones/M-METAL-HOSTED.md`.
- Metal: reflection probe and irradiance-volume captures bind stand-ins for the volumetric fog texture (bank 4) and the decal
  textures (banks 0 to 2), so the Metal debug layer no longer aborts the first frame of a scene with a probe or a GI volume
  ("missing Sampler binding at index 4 for u_volSmplr"). Found by the hosted macOS Metal workflow (M-METAL-HOSTED); no change
  to any backend's output.
- M-METEOR plan (docs only): `docs/milestones/M-METEOR.md` adds an opt-in `Meteor` component (shooting stars at night, with a deterministic integer hash of time slot and slot index giving each streak's start, direction, start time and duration, and a level from the night fade, cloud cover and rain) fed to the renderer through a `render::MeteorSky` seam PR, a sky-shader step (Opus-written with independent Opus review) with a few simultaneous additive streaks with a fading tail in the sky pass that the water also reflects, and Luau `weather.set_meteor`; steps 18a to 18e. Follow-up of M-NIGHTSKY, M-AURORA and M-RAINBOW.
- An opt-in meteor shower as data, M-METEOR step 18a: the optional `Meteor` component (rate per minute, brightness, length, speed, minimum darkness, `night_only`, seed) and the pure `meteor_level`, `meteor_wrap_time`, `meteor_slot`, `meteor_slot_count`, `meteor_make`, `meteor_head`, `meteor_tail` and `meteor_envelope` in `mce/kit/meteor.h`. There is no system and nothing is stored; nothing reads it yet (18b to 18d), so existing scenes are unchanged; the `12_weather` scene carries a `Meteor`. Guide 9.19p.
- Meteor render data, M-METEOR step 18b (seam): `render::MeteorSky` (`level`, `rate`, `brightness`, `length`, `speed`, `time`, `seed`, `enabled`) with `Scene3D::set_meteor()` / `meteor()`, the quality field `QualitySettings::meteor` (Low off), `apply_quality(quality, meteor)` with clamping, and the convar `r.meteor` (0 = the frame without meteors). Data only: nothing draws or fills it yet (the kit feed is the next 18b PR, the sky shader is 18c). `scene3d.h` include fan-out: 150 of 906 TUs before the change and 151 of 907 TUs (one more, the new `test_meteor_quality.cpp`; over the 150 warning) after (150 is the warning threshold; this seam ships first and the milestone adds no more `scene3d.h` fields).
- Meteor feed, M-METEOR step 18b (kit half): `Kit3DExtract` fills `render::MeteorSky` from the first `Meteor` (level from `meteor_level` with the night fade the night sky and the aurora use, the cloud coverage and the first `Weather`'s rain; rate, brightness, length, speed and seed clamped by the helpers; `time` is the extract's frame time wrapped to the 60 s period, also without a `Moon`; through `apply_quality`); the default (off) carrier is written every frame with no `Meteor`, `enabled` 0, level 0 or an equirect sky texture; no other component or `Environment3D` is written. Nothing draws it yet (step 18c).
- Render: the sky pass draws `render::MeteorSky` (`Scene3D::set_meteor()`) as up to three additive meteor streaks per 5 s slot (`meteor_layer`, the shader copy of `kit::meteor_make` / `meteor_head` / `meteor_tail` / `meteor_envelope` and their pcg2d hash): a glow around the great-circle segment from head to tail, bright at the head and fading linearly to 0 at the tail, never thinner than the pixel's footprint (no crawl, no dashes at a low render scale), faded into the horizon haze, shared with the water's reflection, after the stars, the aurora and the rainbow and under the clouds and the fog; level 0, `enabled` false, `rate` 0, `brightness` 0 and the Low tier draw byte-identical frames, `PassU` stays 1536 bytes (`p_meteor` and `p_meteor2` from the free slots, 8 left), new goldens `meteor_sky` and `meteor_water`. (M-METEOR 18c)
- Luau meteors, M-METEOR step 18d: `weather.set_meteor{rate=, brightness=, length=, speed=, min_darkness=, night_only=, seed=, enabled=}` writes the first `Meteor` (every key optional, clamped to the component's Range; an unknown key, a non-number or a scene without a `Meteor` raises a named error and writes nothing; it never adds the component), the getters (`weather.meteor_rate()`, `weather.meteor_min_darkness()`, ...) and the read-only `weather.meteor_level()` from the kit helper with the extract's night fade, cloud cover and rain (0 with no clock unless `night_only` is 0). Typed in `mce.d.luau`, guide 9.19p and 27.3. `samples/12_weather` (whose Weather entity already carries a `Meteor`) logs `meteor:` every 150 ticks; only its expectations move.
- M-METEOR step 18e (docs and close): guide sections 9.19p and 8.3 meteor text, the `12_weather` sample entry and the milestone record; docs only.
- M-MIDGES plan: an opt-in `Midge` component for dusk and dawn gnat swarms as one render-side emitter (steps 33a to 33d); nothing is built yet.
- Midges as data, M-MIDGES step 33a: the optional `Midge` component (a warm-season window, a twilight band in sun elevation, a calm-wind gate, a manual floor, rate, spawn box, size, lifetime, colour, particle budget, seed, strength) and the pure `midge_amount` and `midge_look` in `mce/kit/midge.h`. There is no system and nothing is stored; nothing reads it yet (33b to 33d), so existing scenes are unchanged; the `12_weather` scene carries a `Midge`. Guide 9.19zb.
- Midge feed, M-MIDGES step 33b: `Kit3DExtract` reads the first `Midge`, `Season`, the year phase, the sun elevation, wind and rain and, at an amount above 0, adds one local alpha-blended `render::ParticleEmitter` from `midge_look` (id `0xFFFF0009`, a box around the camera whose floor sits at the ground via `particle_floor_center_y`, rate and budget scaled by `particle_scale`), counted in `stats_.particle_emitters`; nothing is written, and a scene with no `Midge`, `enabled` 0, `strength` 0 or an amount of 0 (outside the warm-season window or the twilight, wind, rain, no manual floor) renders as before.
- Luau midges, M-MIDGES step 33c: `weather.set_midge{enabled=, window_full=, window_end=, manual=, twilight_low=, twilight_high=, wind_calm=, wind_still=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, speed=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `Midge` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `Midge` raises a named error and writes nothing; it never adds the component), the getters `weather.midge_<key>()` (`weather.midge_color()` returns `r, g, b`) and the read-only `weather.midge_active()`, the midge amount 0..1 from the kit helper with the first `Season` at the `WorldClock`'s day and hour, the signed sun elevation of the `Environment3D` hour, the effective wind and the rain of the first `Weather` (the same amount the renderer draws, except that the `r.env_override` cvar is not applied). Typed in `mce.d.luau`. `samples/12_weather` logs `midge:` every 150 ticks beside `snow_sparkle:`; its expectations move, nothing else.
- M-MIDGES step 33d: the user guide has a "Midges" paragraph and the milestone and the ROADMAP row are closed.
- Missions and objectives, M-MISSION step 1: `Mission` and `Objective` (`mce/kit/missions.h`) build a chain of goals as data (reach a zone, kill, collect, interact, a named signal, a timer) with a time limit and `fail_on_death`, advanced by one tick-quantized system from `Died3D`, `TriggerEnter3D`, the Interact action and `MissionSignal` events. Events `MissionStarted`, `ObjectiveDone`, `MissionCompleted`, `MissionFailed`. State lives in components, so a save mid-mission resumes. Opt-in; user guide 9.13.
- Map markers and the minimap, M-MISSION step 2: `MapMarker` (icon, colour, layer, `always_visible`, `follow_objective`;
  a bare marker on an `Objective` or `Mission` shows the active objective's target and goes away when it is done) in
  `mce/kit/map_markers.h`, and a `Minimap` UI widget kind (`UiMinimap`: tracked entity, radius, zoom, north-up or
  heading-up, rim clamping, background, full-map mode) in `.mcui` documents, drawn with the ordinary 2D quads, with the
  pure `ui::minimap_project` behind it. Documents without a Minimap are byte for byte what they were. User guide 9.15.
- Luau API for missions and map markers, M-MISSION step 3a: the `mission` global (`start`, `fail`, `status`, `signal`) and the `marker` global (`add`, `remove`) over the kit's `Mission`, `MissionSignal` and `MapMarker`, typed in `mce.d.luau`, with user guide 27.3 and exact-number tests in `tests/script`.
- Minimap fed by the stock player, M-MISSION step 3b: every visible `UiScreen` document with `Minimap` widgets gets the
  scene's map markers (`kit::collect_map_markers`) and the tracked entity's place (`kit::map_tracked_view`, by the widget's
  `track`) each frame, so a mission scene with a `.mcui` Minimap shows its objective markers with no code. Documents
  without a Minimap cost nothing. `src/player/src/minimap_feed.cpp`, `tests/player/test_minimap_feed.cpp`, user guide 9.15.
- Missions demo, M-MISSION step 4 (closes M-MISSION): `samples/10_missions` is a no-code flat-field game with three chained missions (reach a zone, kill a `Health3D` target with the player's `Weapon3D`, deliver within a time limit), objective markers on the `Minimap` of a `.mcui` HUD fed by the stock player, and a Luau script that starts mission 1 and chains the next ones with `mission.*` and `marker.*`. `ctest -R sample_missions` pins the completion ticks, a time-limit failure, a save/load in the middle of a mission and the replay hash. `Mission`, `Objective`, `MapMarker`, `Health3D` and `Weapon3D` leave `sample_coverage.allow`; user guide 9.14 and 18.
- Kit (M-MISSIONFEE 1): `MissionReward3D.fail_fee` takes cash from the actor when a mission fails. Record: `docs/milestones/M-MISSIONFEE.md`.
- Kit (M-MISSIONKILL 1): `Objective.team` and `Objective.by_actor` filter a Kill step (one team, the actor's own kills), and a Kill whose target is already dead is done. `09_openworld` gets the jobs Hit, Cop killer and Pickup. Record: `docs/milestones/M-MISSIONKILL.md`.
- Kit (M-MISSIONPAY 1): `MissionReward3D` on a Mission entity pays the actor's `Wallet3D` when the mission completes. Record: `docs/milestones/M-MISSIONPAY.md`.
- Kit (M-MISSIONRETRY 1): `MissionRetry` puts a failed mission back to Idle after a delay so its marker can run it again. Record: `docs/milestones/M-MISSIONRETRY.md`.
- Kit (M-MISSIONSTART 1): `MissionMarker` starts a mission when its actor reaches the marker; `MissionWantedFail` fails a mission at a wanted level. Record: `docs/milestones/M-MISSIONSTART.md`.
- Mixer model, M-MIXEDIT step 1: `MixerModel` in editor core reads and writes a scene's bus effects, reverb units, limiter and ducks through `EditorScene` (one undo entry per change, a `Mixer ...` entity is created and removed as needed). The Mixer panel follows in step 2.
- Mixer panel, M-MIXEDIT step 2 (closes the milestone): the Mixer panel edits the open scene's bus effects, reverb units, limiter and ducks (On adds or removes the component, sliders, one undo entry per drag); `MixerModel` writes to one item now merge into a single undo entry until the undo is sealed.
- M-NIGHTSKY plan (docs only): `docs/milestones/M-NIGHTSKY.md` adds an opt-in `Moon` component (phase from the `WorldClock` day count, direction, brightness) whose moonlight takes over the scene's directional light at night, plus a procedural star field and a phased moon disk in the sky pass (shader step Opus-written with independent Opus review, behind a `render::NightSky` seam PR); aurora deferred; steps 14a to 14f.
- A moon with phases, M-NIGHTSKY step 14a: the optional `Moon` component (phase offset, cycle days, frozen phase,
  inclination, moonlight intensity, colour and shadows, disk size and intensity, star density, brightness and twinkle)
  and the pure `moon_phase`, `moon_illumination`, `moon_direction` and `moon_level` in `mce/kit/moon.h` turn the
  `WorldClock` day and hour and the weather into a phase, a direction and a 0..1 level. There is no system and nothing
  is stored; nothing reads it yet (14b to 14e), so existing scenes are unchanged. Guide 9.19j.
- Moonlight in the 3D extract, M-NIGHTSKY step 14b: with a `Moon` (and a `WorldClock`), `Kit3DExtract` hands the scene's
  one directional light to the moon at night (its direction, `light_color`, `light_intensity` scaled by the moon level,
  `light_shadows`, plus a small cool ambient lift) once the moon's weighted contribution beats the sun's; only the
  extract's local light changes, `Environment3D` is untouched, and scenes without a `Moon`, with `enabled` 0, no clock or
  a zero level render as before. Pair the `Moon` with a `DayCycle` so the hand-off happens while the sun is dim.
- Night sky render data, M-NIGHTSKY step 14c: `render::NightSky` (`moon_dir`, `moon_cos_size`, `moon_intensity`, `moon_color`, `moon_phase`, `star_density`, `star_brightness`, `star_twinkle`, `star_time`, `night_fade`, `enabled`) with `Scene3D::set_night_sky()` / `night_sky()`, the quality field `QualitySettings::night_sky` (Low keeps the moon disk without twinkle and drops the stars), `apply_quality(quality, night_sky)` with clamping, `moon_dir` normalisation and the convar `r.nightsky` (0 = the moonless, starless frame). Data only: nothing draws it yet (the sky shader is step 14d, the kit feed step 14e).
- Render: the sky pass draws `render::NightSky` (`Scene3D::set_night_sky()`): a moon disk of `moon_cos_size` around
  `moon_dir`, `moon_intensity` bright and tinted by `moon_color`, shaded as a sphere with the terminator of
  `moon_phase` (lit on the side the moon travels toward along the sun's default arc while it waxes), a soft limb, a
  faint earthshine and halo; and a procedural star field (an integer cell grid on the cube faces of the view
  direction, hashed for presence by `star_density` scaled by each cell's solid angle, so the stars are even over the
  sky, and for position, magnitude and tint; about 1.5 pixel points sized from the pixel footprint; a hash-phased twinkle of `star_twinkle` on `star_time`, wrapped in f64 on the CPU to 60 s with
  whole-cycle rates, so the clock never costs precision), scaled by `night_fade`, above the horizon only. Drawn under
  the cloud layer (a deck dims or hides it, as it does the sun disk) and under the fog. New pass uniforms `p_night`,
  `p_night2`, `p_moon`, `p_moon2` (written only when the moon or the stars are on). Main pass only (probes, IBL and
  GI captures stay without it). Moon intensity and star density 0, `enabled` false, a night fade of 0, the Low tier's
  stars and `r.nightsky 0` draw byte-identical frames (every existing golden unchanged). New goldens `night_sky` and
  `night_sky_crescent`. (M-NIGHTSKY 14d)
- Night sky feed, M-NIGHTSKY step 14e: `Kit3DExtract` fills `render::NightSky` from the `Moon`, `WorldClock`, the cloud
  coverage and the fog: moon direction toward the moon, phase, disk size and intensity, colour, star density, brightness and
  twinkle, `star_time`, and `night_fade = (1 - smoothstep(-0.1, 0.1, sun_elevation)) * (1 - cloud_coverage) * (1 -
  smoothstep(0, 0.05, fog_density))`, through `apply_quality`. Not set without a `Moon`, when disabled, without a clock or
  under an equirect `sky_texture`. While the moon holds the directional light the sky's own sun disk is dropped (no flat
  second disk on the phased moon). Scenes without a `Moon` are unchanged. See guide 9.19j.
- Luau moon and the weather sample's `Moon`, M-NIGHTSKY step 14f (milestone closed): `weather.moon_phase_offset()`, `moon_cycle_days()`, `moon_freeze_phase()`, `moon_inclination()`, `moon_light_intensity()`, `moon_light_color()` (three numbers), `moon_light_shadows()`, `moon_disk_size()`, `moon_disk_intensity()`, `moon_star_density()`, `moon_star_brightness()`, `moon_star_twinkle()` and `moon_enabled()` read the first `Moon` (`mce/kit/moon.h`) and `weather.set_moon{phase_offset=, cycle_days=, freeze_phase=, inclination=, light_intensity=, light_color={r,g,b}, light_shadows=, disk_size=, disk_intensity=, star_density=, star_brightness=, star_twinkle=, enabled=}` writes it (`inclination` is `inclination_deg`, in degrees); `weather.moon_phase()`, `moon_illumination()`, `moon_direction()` (`x, y, z`, the direction the moonlight travels) and `moon_level()` are read-only values from the kit helpers on the current `Environment3D.time_of_day`, the first `WorldClock`'s day (0 without one) and the first `Weather` (the same sources as `mist_level`). Every set key is optional and clamped to the component's Range (`light_color` lanes 0 to 1; `light_shadows` and `enabled`: any non-zero number is 1); an unknown key, a non-number (NaN included), a `light_color` that is not three numbers or a scene without the component (or a world without weather) raise a named Luau error and write nothing, and the setter never adds the component. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Weather entity carries a default `Moon` (entity count stays 14) and the script logs `moon:` every 150 ticks; the clock stays at 5:00, where the day-0 full moon hangs in the west and sinks through the dawn (level 1.000 at tick 0, 0.469 at 450, 0.000 from 1500), so the mist numbers do not move. The scene's state hash changes (600 ticks 3f486cd4e5f37fb2, 2700 ticks 2642cc47d0cf5867, each from the built `mce_player`). User guide 9.19j, 08-3d, 18 and 27.3.
- Scene/ECS: floating origin (M-OPENWORLD A2). `FloatingOrigin3D` on a base-scene entity makes the stream pump rebase the world in whole `snap` cells when the focus gets farther than `threshold` from the origin; `ecs::rebase_world` moves root transforms, world transforms and `WorldPoint` fields without change stamps, and streamed chunks load in place after a rebase. Physics bodies, characters, world-anchored joints, the navmesh and crowd, static instances, camera rails and the 3D extract follow; the frame after a rebase renders as a camera cut and GPU particles restart. Scenes without the component are unchanged.
- M-OPENWORLD play review (docs only): `docs/milestones/M-OPENWORLD-GAPS.md` lists what `samples/09_openworld` still lacks
  (HUD, audio, missions, day/night, weather, busted/wasted, police cars, look pass) and a suggested order E2-E11.
- Reflection: `FieldFlags::WorldPoint` (attribute `WorldPoint`) marks a Vec3 field that holds a world-space point, so a floating-origin rebase can move it (M-OPENWORLD A2 seam). `describe_component` reports it as `world_point`.
- Sound for the open-world sample, M-OPENWORLD E3: `kit/world_audio.h` adds `EngineAudio` (an engine whose pitch and gain follow a `Vehicle3D`'s
  speed), `WeaponAudio` (a shot, or a sound set, per `WeaponFired3D`), `FootstepAudio` (a step every stride while a `CharacterController3D`
  is grounded and on foot) and `SirenAudio` (a looping source that follows the `Wanted3D` level), all installed by `install_stock`.
  `samples/09_openworld` uses them with CC0 sounds from OpenGameArt (`assets/audio/SOURCES.md`, `tools/fetch_audio.py`): engines on the
  parked and traffic cars, gun shots, footsteps for the player and police, sirens, a city bed, a master limiter and a pause snapshot. User guide 10.9.
- Render: a run of identical copies longer than the frame's instancing budget now draws the copies that fit as one instanced draw and the rest singly, instead of drawing every copy singly (M-OPENWORLD A1 found a 22k-copy city run losing instancing altogether). `Forward3DDesc::instancing_budget` defaults to 1 MiB, the quarter of the default geometry ring it was already capped at, so no extra memory.
- Wanted level and police, M-OPENWORLD C3: `Wanted3D` (on the offender) turns witnessed crimes (`Damage3D` / `Died3D` against civilian or police `Health3D` teams, or `report_crime`) into heat and a level 0-5 that cools down unseen; `Police3D` units see it, pursue, attack and search (`PoliceState`), driving their `NavAgent3D` and `Weapon3D` or writing blackboard keys for a behavior tree (`mce/kit/wanted3d.h`, `Crime3D`, `WantedChanged3D`). Opt-in per component; user guide 9.13.
- Kit: `ChunkLod3D` on a `SceneChunk` entity draws an HLOD proxy mesh while the streamed area is not loaded (an impostor beyond `impostor_distance`, nothing beyond `max_distance`), so far areas keep their skyline (M-OPENWORLD A4). Cook: the `hlod` importer cooks a baked `.mchlod` proxy into an ordinary mesh, checking its header, hash and mesh.
- Open-world sample, M-OPENWORLD E4: `samples/09_openworld` now respawns the player (hospital after dying, station after an arrest, fine taken), has four police cars that chase from wanted level 2 and 3, and two roadblocks with officers that fire from level 3. Data only. Record: `docs/milestones/M-OPENWORLD-POLICE.md`.
- Open-world sample sound, M-OPENWORLD E3 follow-up: `WeaponAudio` gains `hit` (a sound at each `WeaponHit3D`), the new `ImpactAudio` plays a
  crash sound for a `ContactBegin3D` by closing speed, and `samples/09_openworld` uses both (metal impacts from the CC0 "100 CC0 wood and
  metal SFX" pack) and moves the sirens from the foot police to the police cars.
- Kit, editor, MCP: the HLOD bake (M-OPENWORLD A3). `kit::bake_chunk_hlod` merges an area scene's visible rigid meshes (opaque or masked materials, one submesh per material, each source's LOD levels kept) into one proxy relative to its `SceneChunk`; `EditorSession::bake_hlod` and the `hlod_bake` tool write it to `assets/hlod/<scene>/chunk_<id>.mchlod` and point the chunk's `ChunkLod3D.proxy` at it as one undo step. Meshes under `min_size` (default 1 m) are left out; the same scene bakes byte-identical.
- Kit (M-OPENWORLD-POLICE 3): `Roadblock3D` markers spawn police cars and officers when an offender reaches a wanted level from a distance and take them down after the level drops (`RoadblockSpawnHook` for games without prefabs); the 09_openworld roadblocks use it. Record: `docs/milestones/M-OPENWORLD-POLICE.md`.
- Kit (M-OPENWORLD-POLICE 4): `CameraFollow3D::chase` eases the orbit yaw behind a driving `Vehicle3D` target (or any moving target), the Look input holds it for `chase_hold` seconds; the 09_openworld camera uses it. Record: `docs/milestones/M-OPENWORLD-POLICE.md`.
- Kit: big static cities cost less CPU per frame (M-OPENWORLD A3/A4). An unchanged `StaticMerge3D` group now costs a walk and a word-wise hash of its children's inputs; the mesh reads and material checks run only when that changes (24k children: 10 ms to 3 ms per frame), and `Kit3DStats::merged_rebuilt` counts the groups merged in a frame. The extract's per-entity arrays grow geometrically, so 24k entities appearing at once (an area streaming in) take 16 ms instead of 2.7 s.
- Day, night and weather for the open-world sample, M-OPENWORLD E6: `samples/09_openworld` gets a `WorldClock` with a `DayCycle` (12-minute day), a moon and
  stars, 50 street lamps that light at dusk, and a seeded weather schedule (rain, storm with lightning, mist, wet roads) with rain, wind and night sound beds
  (CC0 loops from OpenGameArt). New `ClockAudio` (`kit/world_audio.h`) moves a looping source's gain with the world clock. User guide 10.9.
- Kit (M-OPENWORLD-GAPS 2a): `Weapon3D::aim_from` makes a weapon shoot from another entity's pose (a camera) and fall back to its own when that entity is gone (168 to 176 bytes). The 09_openworld gun is now the player's, so `Confiscate3D` and a new `AmmoShop3D` work there. Record: `docs/milestones/M-OPENWORLD-GAPS.md`.
- Open-world sample, M-OPENWORLD E1: `samples/09_openworld` is a data-only 1 km² city slice that plays on the stock
  `mce_player`: a 5 x 5 road grid with traffic lights, traffic and a pedestrian crowd around the player, a parked car to
  get into and drive (`Rider3D`, `VehicleSeat3D`), a hitscan gun on the orbit camera and police who answer the wanted
  level (`Wanted3D`, `Police3D`). `tests/mcp/test_mcp_openworld.cpp` and the `openworld_sample_player` test gate it (log
  clean, replay hash, traffic and crowd counts, enter/exit, a gunfight that raises the wanted level). A scene file can now
  reference a `.mcroads` (`RoadNetwork3D.roads`): the scene cook did not know the `RoadNetwork` asset type. User guide
  chapters 18 and 29.7.
- Cook: the `hlod` importer takes `lod_levels`, `lod_ratio` and `lod_error` like the model importers and adds simplified far levels to the proxy's submeshes that have none (M-OPENWORLD A3); `hlod_bake` writes new sidecars with `"lod_levels": 2`, so a distant area's proxy draws a fraction of its triangles. Without the setting the proxy cooks as baked.
- Look pass for the open-world sample, M-OPENWORLD E7: `samples/09_openworld` roads, sidewalks, junctions, parks and ground are textured slabs (tiling colour and normal
  maps from `tools/gen_textures.py`) with road paint (edge and lane lines, double yellow on the avenues, crosswalks, stop lines); trees, lamp posts, benches, hydrants and
  bins are Blender models (`blender/gen_models.py`); cars get headlights that light at dusk; a CC0 thunder clap follows each lightning flash. Data and content only.
- The Ogg Vorbis reader now refuses a comment header whose vendor or comment lengths do not fit the stream (stb_vorbis copied four billion bytes for a length of 0xFFFFFFFF; found by the chunk fuzz test on the new thunder clip).
- 09_openworld (M-OPENWORLD E7/E8): three missions from marker pads, cash pads, a medic, a scrapyard and owned parked cars, all data in `gen_assets.py`.
- Kit: `r.merge_budget` (or `Kit3DExtract::set_merge_budget`) caps the `StaticMerge3D` cells merged per frame, so an area streaming in merges over several frames instead of hitching; the waiting cells' children draw on their own and `Kit3DStats::merge_pending` counts them (M-OPENWORLD A3). 0, the default, merges at once as before.
- 09_openworld: the player, the police and the walkers play the Blocky Characters' idle, walk and sprint clips (M-OPENWORLD E9): a locomotion blend graph `assets/anim/blocky.mcanim`, an `Animator` on each model and a `Locomotion3D` on each root. `test_mcp_openworld` checks the graph is found and the walkers feed a walking speed.
- **Impostors for far areas (M-OPENWORLD A3).** `hlod_bake` with `impostor: true` also bakes a far stand-in per
  `SceneChunk`: each root entity of the area becomes a box with CPU-rendered albedo pictures on its four sides and top
  (tall, thin groups such as trees become crossed cards), packed into one atlas (`chunk_<id>_far.png`) beside the mesh
  (`chunk_<id>_far.mchlod`), and `ChunkLod3D.impostor` points at it. Deterministic, so re-bakes are byte-identical;
  `texels_per_metre` sets the sharpness. New `cook::bake_impostor` (`mce/cook/impostor.h`) and
  `kit::collect_chunk_sources`, which also places child entities correctly in the HLOD bake.
- **HLOD city sample (M-OPENWORLD A4).** `samples/hlod_city` builds a procedural city of streamed areas and extracts it
  without a GPU twice: every area loaded, then only the areas near the camera with `ChunkLod3D` proxies for the rest.
  It prints draws, instances, triangles and CPU time (8 x 8 areas: 0.21x the draws, 0.12x the extract + build time)
  and `ctest -R sample_hlod_city` fails unless HLOD submits under half the draws.
- Open-world sample content set, M-OPENWORLD E1: `samples/09_openworld` now uses CC0 Kenney car, blocky-character and city-kit building models (added with `mce content add`, credits in the sample's `CREDITS.md`) instead of tinted boxes; the mesh golden records the 35 new models.
- Test comment and milestone note for the open-world drive threshold: the early stop is a crowd walker on the sidewalk, not the buildings.
- Open-world HUD, M-OPENWORLD-GAPS E2 (A1, A2): `samples/09_openworld` now shows health, the wanted level, cash (`Wallet3D`), the
  gun's magazine and reserve, an objective hint and a `Minimap` with the parked cars and the police as `MapMarker`s. Two `.mcui`
  documents (`assets/ui/hud.mcui` on the Player, `ammo.mcui` on the camera that holds `Weapon3D`) bound by `UiScreen`; data only,
  generated by `gen_assets.py`.
- Bound Panel and Image widgets show or hide (HUD wanted stars, M-OPENWORLD-GAPS A1): a `mce_ui` Panel or Image with a `"bind"`
  is visible while the field is at least the first number of its `"range"`. `samples/09_openworld` uses it for five wanted
  stars that light up with `Wanted3D/level` (replaces the "WANTED n / 5" text).
- Mission HUD, M-OPENWORLD-GAPS A1/A3: `samples/09_openworld` shows the active mission (name, stops reached, a time bar and clock,
  PASSED and FAILED banners), one `mission_<id>.mcui` per `Mission` entity through `UiScreen`. `mce_ui`: a bound Panel or Image
  is visible while the field is within its `range` `[lo, hi]` (was `>= lo`), and a bound reflected enum reads as its number.
- M-OUTLINE plan: opt-in edge outlines (ink lines on silhouettes and creases from the opaque prepass, with a colour, thickness and distance and fog fade, drawn before TAA) for a stylized or toon 3D look, render-side only (steps 39a to 39f); nothing is built yet.
- M-OUTLINE step 39a: the render-side data seam for edge outlines (`render::EdgeOutline` and `PostFx::outline` in `scene3d.h`, `Forward3DDesc::edge_outline`, `Forward3DStats::edge_outline` / `edge_outline_taps` and the private outline pipeline and target members in `forward3d.h`, released in the destroy paths), nothing reads it yet, every frame is unchanged.
- Edge outline pure helpers and quality, M-OUTLINE step 39b: `mce/render/edge_outline.h` (`kEdgeOutlineTaps`, `edge_outline_tap_count`, `edge_outline_depth_term`, `edge_outline_normal_term`, `edge_outline_fade` and `edge_outline_frame`; narrow header, no `scene3d.h`), `QualitySettings::edge_outline` (every tier) and `edge_outline_wide` (Low is the 4-tap cross), the convar `r.edge_outline` (0 = the frame without outlines) and the `PostFx::outline` clamps in `apply_quality(quality, shadows, post)`. Nothing draws it yet (the pass is 39c). `quality.h` include fan-out: two new fields only.
- Edge outline as data, M-OUTLINE step 39d: the optional `EdgeOutline3D` component in `mce/kit/edge_outline.h` (one per scene, registered by `install_kit3d`) and the Kit3DExtract feed that fills `post.outline` through `render::apply_quality` (tier, `r.edge_outline` and the Range clamps apply at the extract). A scene without the component, or with it disabled, is unchanged; nothing is written to the world. Guide 08-3d.
- Edge outline pass, M-OUTLINE step 39c: with `PostFx::outline.enabled`, Forward3D draws ink lines on silhouettes (a view-depth jump, and geometry against the sky with `sky_silhouette`) and creases (a view-normal jump) of the opaque scene in one fullscreen pass over the half-resolution opaque prepass, after the MSAA resolve and before TAA (so TAA, depth of field, motion blur, bloom, the tonemapper and the grade act on the lines), fading with `fade_start` / `fade_end` and the exp² fog (`fog_follow`, not under `Volumetrics`), with 8 taps on Medium and High and the 4-tap cross on Low; `Forward3DStats::edge_outline` / `edge_outline_taps` report it. The prepass pipelines are now created for `Forward3DDesc::edge_outline` too (default on), so the outline and the lens flare also work on a renderer without SSAO, SSR and contact shadows; the water's depth read is unchanged. Off (the default), opacity 0, both weights 0, `r.edge_outline 0` or `Forward3DDesc::edge_outline` false record no pass, so the frame is unchanged bit for bit.
- Edge outlines in the tour, M-OUTLINE step 39e: `kit3d_tour` gets a second scene `scenes/tour_ink.mcscene` (the tour under an `EdgeOutline3D`; named to sort after `tour`, so the default run and its hash are unchanged) with `sample_kit3d_tour_ink_headless` and a `slow` GPU capture `sample_kit3d_tour_ink_gpu`, and the temporary sample-coverage allow-line is gone.
- M-OUTLINE step 39f: the user guide describes the edge outline (silhouettes and creases from the opaque prepass, before TAA, distance and fog fade, quality tiers, `r.edge_outline`, `Forward3DDesc::edge_outline`, `EdgeOutline3D`, limits), the milestone and the ROADMAP row are closed.
- Open-licence content line, M-OPENWORLD D2 and D3: `content/ledger.json` lists pinned CC0 / CC-BY packs (Kenney city, car and
  character kits and sounds, ambientCG PBR sets, a Poly Haven sky, Quaternius animations); `mce content list|info|check|fetch|add|verify|credits`
  fetches a pack by SHA-256, cooks it into `assets/third_party/` with deterministic sidecars and materials, and keeps `CREDITS.md`
  and `third_party_content.json` current. `mce retarget <clips.glb> --onto <character.glb>` copies humanoid animation clips onto
  another skeleton (name-matched bones, world-space retarget, hip-height scaling). Guide chapters 5.3, 8.9, 16.7.
- Open-licence content line follow-up, M-OPENWORLD D2/D3: `mce content add` packs a PBR set's roughness and occlusion maps into the
  engine's `metallic_roughness` texture (the ambientCG ledger entries now pin the 1K-PNG archives); `mce retarget --map-only`
  retargets skinless node-animated rigs and warns when the output is away from the character's textures; the slow test
  `import_content_real` fetches real packs by ledger hash and cooks them with `mce_cook`.
- Kit (M-OWHORN): `VehicleHorn3D` and `VehicleLights3D` (`mce/kit/vehicle_extras.h`): the seated player honks with Horn and cycles the headlights Auto/On/Off with Lights. Sample: both on the `09_openworld` cars, keys G and L. Record: `docs/milestones/M-OWHORN.md`.
- 09_openworld lighting (M-OPENWORLD-LIGHT): the city now uses the atmosphere sky with clouds, SSAO, contact shadows, SSR, a GI volume and a colour-grade LUT;
  its DayCycle carries a stronger daytime ambient so shaded grass is no longer black. `Kit3DExtract`: an enabled DayCycle keeps the ambient when the
  atmosphere is on, and the atmosphere yields to the moon while the moon holds the light (no daylight sky at night). Scenes without both are unchanged.
- Lighting seam (M-OPENWORLD-LIGHT follow-up): `Environment3D.auto_exposure_min` / `auto_exposure_max` clamp the auto
  exposure factor (defaults 0.03 / 32, PostFx's, so scenes are unchanged), and `render::Atmosphere::sky_sun_direction` /
  `sky_sun_light` let a sun other than the DirectionalLight light the sky (a moon holding the light at dusk); unset, the
  light is the sky's sun as before.
- 09_openworld dusk, sky IBL and auto exposure (M-OPENWORLD-LIGHT follow-up): with a DayCycle and the atmosphere sky,
  `Kit3DExtract` keeps the atmosphere on when the moon takes the light (its sky follows the sun, so the hand-off no
  longer jumps from a dark sky to a flat fog colour and the clouds stay), fades a fog-coloured twilight gradient in
  under the sky as the sun sets, and scales the sky IBL's diffuse to the DayCycle's ambient (shade no longer black).
  Forward3D honours `Sky::texture_additive` under the atmosphere. 09_openworld turns on `sky_ibl` and `auto_exposure`
  (clamped to 0.8..2, so the night stays dark). Scenes without a DayCycle are unchanged.
- Kit (M-OWPAUSE): `UiFlowDo::SaveSlot` and `LoadSlot` (slot name in `field`, empty: `quick`) save and load from a `UiFlowRules` rule, also while the game is held. Sample: `09_openworld` has an Esc pause menu (resume, save, load, options with volume and look speed, quit). Record: `docs/milestones/M-OWPAUSE.md`.
- Sample (M-OWRADIO): `09_openworld` has a car radio: Q cycles two synthesized stations (Music bus) while seated, via a Luau script and `ScriptVars`. Record: `docs/milestones/M-OWRADIO.md`.
- Editor, M-PANELSHOT (step 1): `mce_editor -editor.panel_shots <dir>` brings every panel to the front in turn, writes one image per panel, and fails on a blank shot or a GL validation error.
- CI, M-PANELSHOT: the integration run uploads the editor's per-panel images (`panel-shots` artifact); the PR gate prints how many it wrote.
- M-PARTICLEFLOOR plan: keep the butterfly, dusk bat and snow sparkle emitters above the ground with a pure floor helper (steps 32a to 32c).
- M-PARTICLEFLOOR step 32a: the pure `particle_floor_center_y` helper (`mce/kit/particle_floor.h`) for emitter boxes whose floor sits at the assumed ground; nothing uses it yet.
- M-PARTICLEFLOOR step 32b: the butterfly, dusk bat and snow sparkle emitters no longer spawn below the ground: their box floor sits 1.6 m under the camera (draw only; no state or saved data changes).
- M-PARTICLEFLOOR step 32c: the user guide notes the ground-level boxes and the milestone, the M-BUTTERFLY and M-BAT follow-ups and the ROADMAP row are closed.
- M-PARTICLEQ planned: a real `particle_scale` knob in `QualitySettings` replacing the recognised-Low guess in `Kit3DExtract`, steps 28a to 28c; the milestone record and the ROADMAP row.
- Render (M-PARTICLEQ step 28a, PR 992): `QualitySettings::particle_scale` (0..1, default 1; Low 0.5, Medium and High 1), the share
  of rate and `max_particles` a render-side weather emitter keeps. Seam only: nothing reads it yet. Record:
  `docs/milestones/M-PARTICLEQ.md`.
- Kit (M-PARTICLEQ 28b): the six opt-in weather particle emitters (leaves, fireflies, pollen, dust, flocks, butterflies) read `QualitySettings::particle_scale` instead of guessing the Low tier; `is_low_quality` is removed and Low output is unchanged. Record: `docs/milestones/M-PARTICLEQ.md`.
- M-PARTICLEQ done: the six opt-in weather emitters scale with `QualitySettings::particle_scale` (Low 0.5) instead of a recognised-Low guess; the milestone record is closed with follow-ups and the six sibling records' open follow-up is marked done.
- M-PARTICLEUSER planned: a saved `r.particles` cvar scaling `particle_scale` and rain and snow routed through it, steps 29a to 29c; the milestone record and the ROADMAP row.
- M-PARTICLEUSER 29a: a saved `r.particles` cvar (0..1, default 1) multiplies the tier's `particle_scale`; test in `test_particle_quality.cpp`.
- M-PARTICLEUSER 29b: the weather rain and snow emitter (a ParticleEmitter3D with Precipitation3D) keeps `particle_scale` of its rate and budget in `Kit3DExtract`, render-side only; Low now halves rain and snow too.
- M-PARTICLEUSER done: a saved `r.particles` cvar scales the weather particles and rain and snow follow `particle_scale`; the milestone record is closed and the M-PARTICLEQ follow-ups are marked done.
- Kit (M-PAYSPRAY 1): `PaySpray3D`, a garage that clears the wanted level of an offender who can pay, event `Sprayed3D`. Record: `docs/milestones/M-PAYSPRAY.md`.
- Kit (M-PEDCRASH): pedestrians run from a vehicle crash (a contact of 5 m/s or more involving a `Vehicle3D`) like from a shot. Record: `docs/milestones/M-PEDCRASH.md`.
- Kit (M-PEDCRASH): pedestrians in the path of a fast vehicle run from it. Record: `docs/milestones/M-PEDCRASH.md`.
- Kit (M-PEDDEAD): a `Pedestrian3D` whose `Health3D` is dead stops (`PedestrianMode::Down`), lies about for 10 s and is replaced in the crowd's count (`CrowdStats::down`). Closes an M-OPENWORLD E1 open item. Docs: `docs/engine/kit.md`.
- Kit (M-PEDFLEE): a hurt pedestrian runs from its attacker for 5 s (`PedestrianMode::Flee`, 2.5x speed, ignores lights). Record: `docs/milestones/M-PEDFLEE.md`.
- Kit (M-PEDFLEE 2): pedestrians within 30 m of a `WeaponFired3D` run from the muzzle for 5 s. Record: `docs/milestones/M-PEDFLEE.md`.
- Kit (M-PEDFLEE 3): panic spreads from a running pedestrian to neighbours within 8 m and dies out. Record: `docs/milestones/M-PEDFLEE.md`.
- Tests (M-PEDFLEE 4): the 09_openworld city test checks that shots send walkers running and no shots do not. Record: `docs/milestones/M-PEDFLEE.md`.
- Kit (M-PEDFLEE 5): traffic cars give way to a fleeing pedestrian on the road, as to a crossing one. Record: `docs/milestones/M-PEDFLEE.md`.
- Windows: `test_cook` "fbx: a 3-bone skin with a rotation clip" passes (M-PLATFORM-CI step 4): the test's FBX writer stored
  key times (46186158000 ticks per second) in `long`, which is 32-bit on Windows and wrapped the one-second key to a wrong
  time. It uses `long long` now. Test-only; the importer was correct.
- Windows: `test_core` no longer aborts (0xc0000409) in the convar settings tests; they wrote to the nonexistent
  `/tmp` instead of the platform temp directory (M-PLATFORM-CI step 4).
- CI: `.github/workflows/platforms.yml` builds and tests the `msvc-release` (Windows) and `macos-release` presets on hosted runners nightly and on demand; GPU and slow tests are excluded. Windows build fixes found by its first runs (MSVC warnings, UMBRELLA header deps, `net_arena` and `Undelivered` portability). See `docs/milestones/M-PLATFORM-CI.md`.
- CI: `.github/workflows/android.yml` builds the Ember Step APK (host cook, NDK r28, Gradle) on a hosted Ubuntu runner nightly and on demand and uploads it as an artifact. See `docs/milestones/M-PLATFORM-CI.md`.
- Windows: a Luau script with a syntax error no longer crashes the cook, the editor or `mce_cook --pack`
  (M-PLATFORM-CI step 4, script group). `mce_script_compiler` now builds with exceptions and the STL's normal
  `std::exception` on MSVC, like Luau itself; the engine policy's `_HAS_EXCEPTIONS=0` gave Luau's
  `ParseError` two layouts in one binary.
- macOS and Windows hosted runners: `sdk_install` accepts the newer CTest summary line, and `sample_steam_demo` builds
  the Steam depot of the host platform instead of always `linux-x64` (M-PLATFORM-CI step 5).
- CI: the Windows and macOS hosted-runner jobs use `msvc-release-hosted` / `macos-release-hosted` test presets that exclude `gpu` and `slow`; a command-line `-LE` did not override the preset's own `slow` filter, so GPU tests ran on runners without OpenGL 4.5.
- Tests: `test_mcp_agent` skips the four-way split-screen case on Windows and macOS (it opens a window and crashed with "Could not load EGL library" on hosted runners); Linux still runs it.
- Tests: the kit `*_extract` tests kept a pointer into a temporary frame (use after free); the frame now outlives the pointer. They read zeros on macOS.
- net_arena: the sample defined a second `headless` convar that MSVC shadowed by the engine's, so `-headless 1` ran the windowed path and the test hung on the missing OpenGL (Windows). It now reads the engine's convar. `test_move3d` lap tolerances leave room for AppleClang FMA drift.
- CI: `.github/workflows/release.yml` packages Ember Step as a zip for Linux, Windows and macOS on hosted runners and, on a `v*` tag, attaches them to a GitHub release. See `docs/milestones/M-PLATFORM-CI.md`.
- GitHub Pages for the docs (M-PLATFORM-CI 6d): `.github/workflows/pages.yml` builds `docs/` with MkDocs (`mkdocs.yml`, `docs/index.md`); the deploy job waits for the repository variable `PAGES_ENABLED=true` and Pages source "GitHub Actions".
- Pages workflow can be started by hand (`workflow_dispatch`) and deploys from master on any non-PR trigger (M-PLATFORM-CI 6d).
- M-POLLEN plan (docs only): `docs/milestones/M-POLLEN.md` plans an opt-in `Pollen` kit component that makes pale specks drift on the wind around the camera on spring days (strength from the `Season` spring window, daylight and dry weather), drawn as one camera-following particle emitter with no shader and no state; steps 24a to 24d. Follow-up of M-FIREFLIES and M-LEAFFALL.
- Spring pollen as data, M-POLLEN step 24a: the optional `Pollen` component (a spring window that wraps the year start, a manual floor, day gate, rate, spawn box, size, lifetime, fall speed, wind follow, colour, particle budget, seed, strength) and the pure `pollen_amount` and `pollen_look` in `mce/kit/pollen.h`. There is no system and nothing is stored; nothing reads it yet (24b to 24d), so existing scenes are unchanged; the `12_weather` scene carries a `Pollen`. Guide 9.19v.
- Pollen feed, M-POLLEN step 24b: `Kit3DExtract` reads the first `Pollen` (with the first `Season` and `WorldClock`, the night fade from the environment's time of day as the firefly block, the rain of the first `Weather` and the scene wind as the leaf block; phase 0 without a clock, the manual floor without a `Season`) and, at an amount above 0, adds one local alpha-blended `render::ParticleEmitter` from `pollen_look` (id `0xFFFF0003`, in a box around the camera following it, no collision), counted in `stats_.particle_emitters`. `Pollen`, `Season`, `WorldClock`, `Weather` and every `ParticleEmitter3D` are never written; a scene with no `Pollen`, `enabled` 0, `strength` 0 or an amount of 0 (night, rain, outside spring) adds nothing and renders as before. The Low tier halves the rate and the particle budget. No shader or render-struct change.
- Luau pollen, M-POLLEN step 24c: `weather.set_pollen{enabled=, spring_start=, spring_full=, spring_end_full=, spring_end=, manual=, day_only=, min_daylight=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, fall_speed=, wind_follow=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `Pollen` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `Pollen` raises a named error and writes nothing; it never adds the component), the getters `weather.pollen_<key>()` (`weather.pollen_color()` returns `r, g, b`) and the read-only `weather.pollen_drifting()`, the pollen amount 0..1 from the kit helper on the first `Season` at the first `WorldClock`'s day and hour with the night fade of the `Environment3D` hour and the rain (the same amount the renderer draws; the manual floor with no `Season`, the fixed start phase with no clock). Typed in `mce.d.luau`. `samples/12_weather` logs `pollen:` every 150 ticks beside `fireflies:`; its expectations move, nothing else.
- M-POLLEN done: the user guide gets "Pollen drifts." in `08-3d.md` (the opt-in `Pollen` component, drawn as one camera-following alpha-blended particle emitter on spring days, with the Luau `weather.set_pollen` API from 9.19v); the milestone record is closed with follow-ups.
- Docs (M-PROGRESS): plan for progression and goals in 09_openworld. Record: `docs/milestones/M-PROGRESS.md`.
- Kit (M-PROGRESS 1): `Progress3D` counts kills, missions, rides and melee hits; `Goal3D` pays a cash reward once when a counter reaches its target and pushes `GoalDone3D`. Record: `docs/milestones/M-PROGRESS.md`.
- Sample (M-PROGRESS 2): 09_openworld has five goals with cash rewards and a "GOALS n / 5" HUD line. Record: `docs/milestones/M-PROGRESS.md`.
- Docs (M-PROGRESS 3): the progression milestone is closed and struck through in the open-world gaps list. Record: `docs/milestones/M-PROGRESS.md`.
- Editor, M-QUICKOPEN (planned): Ctrl+P will open a search box that finds an asset, an entity, a panel or a command by a few letters.
- Editor, M-QUICKOPEN 1: `QuickOpen` ranks assets, entities, panels and commands by a fuzzy match on their labels (every letter in order, word starts and runs score higher); the Ctrl+P popup follows.
- Editor, M-QUICKOPEN 2: Ctrl+P opens a search box over the project assets, the scene's entities, the panels and the main commands; Up/Down pick, Enter runs (an asset opens as a double-click in Assets does), Esc closes.
- editor: radial_duplicate and the MCP tool entity_radial_duplicate copy a group around a centre point, as a ring or an arc, in one undo step (M-RADIAL).
- editor: Edit > Radial duplicate... copies the selection around a centre point as a ring or an arc (M-RADIAL).
- M-RAINBOW plan (docs only): `docs/milestones/M-RAINBOW.md` adds an opt-in `Rainbow` component (a primary and secondary bow opposite the sun after rain, with pure level, band intensity and spectral colour helpers) fed to the renderer through a `render::RainbowSky` seam PR, a sky-shader step (Opus-written with independent Opus review) with additive bows in the sky pass that the water also reflects, and Luau `weather.set_rainbow`; steps 17a to 17e. Follow-up of M-GROUNDMIST, which deferred the rainbow.
- An opt-in rainbow as data, M-RAINBOW step 17a: the optional `Rainbow` component (strength, band width, secondary bow, minimum wetness, maximum sun elevation) and the pure `rainbow_level`, `rainbow_intensity` and `rainbow_color` in `mce/kit/rainbow.h`. There is no system and nothing is stored; nothing reads it yet (17b to 17d), so existing scenes are unchanged; the `12_weather` scene carries a `Rainbow`. Guide 9.19o.
- Rainbow render data, M-RAINBOW step 17b (seam): `render::RainbowSky` (`level`, `band_width`, `secondary`, `anti_solar`, `enabled`) with `Scene3D::set_rainbow()` / `rainbow()`, the quality field `QualitySettings::rainbow` (Low off), `apply_quality(quality, rainbow)` with clamping and `anti_solar` normalisation, and the convar `r.rainbow` (0 = the frame without the bows). Data only: nothing draws or fills it yet (the kit feed is the next 17b PR, the sky shader is 17c).
- Rainbow feed, M-RAINBOW step 17b (kit half): `Kit3DExtract` fills `render::RainbowSky` from the first `Rainbow` (level from `rainbow_level` with the sun elevation, the first `Weather`'s wetness and rain, and the cloud coverage; anti-solar direction from the sun; through `apply_quality`); the default (off) carrier with no `Rainbow`, `enabled` 0, level 0, an equirect sky texture or non-finite inputs; no other component or `Environment3D` is written. Nothing draws it yet (step 17c).
- Render: the sky pass draws `render::RainbowSky` (`Scene3D::set_rainbow()`) as an additive primary bow at 42 degrees from the anti-solar point (red outside, violet inside) and a fainter, colour-reversed secondary at 51 degrees with no emission between them (`rainbow_layer`, the shader copy of `kit::rainbow_intensity` / `kit::rainbow_color`, box-filtered over the pixel's footprint, shared with the water's reflection), after the aurora and under the clouds and the fog; level 0, `enabled` false and the Low tier draw byte-identical frames, `PassU` stays 1536 bytes (`p_rainbow` and `p_rainbow2` from the free slots, 10 left), new goldens `rainbow_sky` and `rainbow_water`. (M-RAINBOW 17c)
- Luau rainbow, M-RAINBOW step 17d: `weather.set_rainbow{strength=, band_width=, secondary=, min_wetness=, max_sun_elevation=, enabled=}` writes the first `Rainbow` (every key optional, clamped to the component's Range; an unknown key, a non-number or a scene without a `Rainbow` raises a named error and writes nothing; it never adds the component), the getters (`weather.rainbow_strength()`, `weather.rainbow_max_sun_elevation()`, ...) and the read-only `weather.rainbow_level()` from the kit helper with the extract's sun elevation, wetness, rain and cloud cover (0 without a `Weather`). Typed in `mce.d.luau`, guide 9.19o and 27.3. `samples/12_weather` (whose Weather entity already carries a `Rainbow`) logs `rainbow:` every 150 ticks; only its expectations move.
- M-RAINBOW step 17e (docs and close): guide sections 9.19o and 8.3 rainbow text, the `12_weather` sample entry and the milestone record; docs only.
- M-RAINFX milestone record (puddle ripples, rain splashes and distance-delayed thunder, opt-in), planned in `docs/milestones/M-RAINFX.md`.
- Rain ripple render data, M-RAINFX step 7a: `render::Ripples` (`strength`, `density`, `speed`, `ring_width`, `enabled`) with `Scene3D::set_ripples()` / `ripples()`, the quality field `QualitySettings::rain_ripples` (Low turns it off), `apply_quality(quality, ripples)` with clamping and the convar `r.rain_ripples` (0 = the ripple-less frame). Data only: nothing draws it yet (the shader is step 7b, the kit component step 7c).
- Rain ripples draw, M-RAINFX step 7b: `Scene3D::set_ripples()` with a strength above 0 (and `enabled`) rings the
  puddles: a world-anchored grid of 0.5 m cells (periodic over 256 m like the puddles, so a floating-origin rebase
  keeps the drops in place), `density` the share of cells holding a drop, each drop landing at a hashed point once
  per hashed period (0.75 to 1.5 s at `speed` 1) and sending out two concentric rings that grow to 0.4 m and fade.
  The rings tilt the water's normal (and roughen it a little at their crests) and are multiplied by the puddle mask:
  no wetness, no puddles or the Low tier draw the ripple-less frame byte for byte, and ground outside the puddles is
  untouched. Snow over a puddle stills it. The clock is the scene's (`Scene3D::set_time`), never the wall clock.
  Main pass only: reflection probes and the irradiance volume capture still water. Every existing golden unchanged;
  new golden `ripple_plaza`. The `unit01` and noise-cell clamps are shared between `apply_quality` and the pass
  upload (`src/engine/render/src/unit_clamp.h`).
- Rain ripples in the kit, M-RAINFX step 7c (part 1): new `RainRipples` component (`mce/kit/rain_ripples.h`, one per scene: `strength` 1, `density` 0.5, `speed` 1, `ring_width` 0.15, all saved, no system), registered by `install_weather`. `Kit3DExtract` hands the scene `render::Ripples` (strength = `strength` x `Weather.intensity`, through `apply_quality`) only when it has a `Weather`, a `WetSurfaces` and a `RainRipples` and it rains; every other scene keeps ripples at strength 0 and its state hash is unchanged. `RainSplash` and `ThunderDelay` follow in step 7e. User guide 9.19a.
- Delayed thunder, M-RAINFX step 7e (`ThunderDelay` only; `RainSplash` moves to 7f): the optional `ThunderDelay` component
  (`speed_mps` 343, `volume` 1, `clip`) turns each `LightningStruck` into a one-shot `PlaySfx` that starts
  `ceil(distance / speed_mps / dt)` ticks later, quieter with distance (`volume / (1 + d / 100 m)`, floor -60 dB).
  Up to 8 strikes in flight (a ninth is dropped), saved so a save mid-storm resumes on the same state hash. Scenes
  without a `ThunderDelay` sound as before. Guide 9.19a.
- Rain splashes, M-RAINFX step 7f (the rest of 7c): the optional `RainSplash` component (`rate` 1, `height_m` 0.15,
  `life_seconds` 0.25, `radius_m` 25, `seed`) on an entity with a `ParticleEmitter3D` fires one seeded burst per tick
  at a random point within `radius_m` of the primary camera while it rains (`round(4 * intensity * rate)` particles).
  The system `kit_rain_splash` runs after `kit_precipitation`, creates no entities and saves its burst counter.
  Scenes without a `RainSplash`, in clear weather or without a camera are unchanged. Guide 9.19c.
- Luau rain effects and the weather sample ripples and splashes, M-RAINFX step 7d (milestone closed): `weather.ripples_strength()`, `ripples_density()`, `ripples_speed()` and `ripples_ring_width()` read the first `RainRipples` (`mce/kit/rain_ripples.h`) and `weather.set_ripples{strength=, density=, speed=, ring_width=}` writes them; `weather.splash_rate()`, `splash_height()`, `splash_life()`, `splash_radius()` and `splash_seed()` read the first `RainSplash` (`mce/kit/rain_splash.h`) and `weather.set_splash{rate=, height=, life=, radius=, seed=}` writes them; `weather.thunder_speed()` and `thunder_volume()` read the first `ThunderDelay` (`mce/kit/thunder_delay.h`) and `weather.set_thunder{speed=, volume=}` writes them. Every key is optional and values are clamped to the component's Range; an unknown key (the engine-written `counter`, `pending` and the clip included), a non-number (NaN included) or a scene without the component (or a world without weather) raise a named Luau error and write nothing. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Weather entity carries a `RainRipples` and a `ThunderDelay` (no clip: the sample has no sfx asset, so no thunder sounds), and a new `Splash` entity carries a `RainSplash` on a `ParticleEmitter3D` (entity count 11 to 12); the headless test pins the entity count and the script logs `rain fx:` every 150 ticks. The scene's state hash changes (new components and entity, 600 ticks ecb6635fa5c95956, 2700 ticks 822f500a69651bee); `RainRipples`, `ThunderDelay` and `RainSplash` leave `sample_coverage.allow`. User guide 18 and 27.3.
- Editor, M-RECENT 1: `RecentList` keeps the most recently used scene files (newest first, no duplicates, capped) and saves them as one path per line; File > Open Recent follows.
- Editor, M-RECENT 2: File > Open Recent lists the project's last ten scenes (opened or saved), newest first, and opens one on a click; the list is kept per project in `.mce/recent_scenes.txt`.
- Kit (M-REPAIRSHOP): `RepairShop3D` and `repair_vehicle`: a stopped car is mended (a wreck drives again) and its driver's wanted level drops for cash while no police sees it; event `Repaired3D`. Sample: two repair pads in `09_openworld`. Record: `docs/milestones/M-REPAIRSHOP.md`.
- editor: Duplicate offset puts the copy of a child whose parent was not selected at the original's world position plus the offset, not at its local position (found by a new fuzz, M-RESETDUP).
- editor: the Reset transform fuzz test judges the identity with the same tolerance as the command, which turned the clang-release integration run green again (M-RESETFIX).
- Editor, M-RESETXFORM: Edit > Reset transform puts the selected entities' position, rotation and scale back to the identity.
- Test, M-SAVECOMPAT: save and replay files are pinned by frozen v1 bytes, so a change to the on-disk layout without a format version bump fails a test.
- `sample_daynight_gpu` and `sample_weather_gpu` no longer time out when several windowed GPU tests share one Xvfb: the second and later windows lost focus, the player paused the sim on focus loss (`pause_on_focus_loss`) and the capture tick was never reached. Both tests now run `-pause_on_focus_loss 0` (as the other capture tests do) and `-sim.fast_forward 1 -sim.max_catchup 32`. Test-only change.
- Test hardening: the morph-bake flood test in `test_cook_gltf_ext` measures CPU time (limit 5 s) instead of wall-clock (1 s), so a loaded
  `local_ci --task` run no longer fails it, while a refusal that reads the deltas first (tens of CPU seconds) is still caught.
- Purchases and ads checked on the phones (M-MONETIZE, SBA-26): StoreKit 2 is now built into iOS by default (`-DMCE_STOREKIT=OFF` leaves it out); `scripts/ship.py shop --target ios|android` packages the shop demo for the Simulator and the emulator; `cmake/mobile/ios/storekit_test/run.py` runs a Simulator app under a `.storekit` configuration. Fixes from the run: iOS Swift backends build with the Ninja presets, a StoreKit purchase is no longer reported twice, a purchase sheet, ad, consent form or ATT prompt no longer leaves the game on the pause overlay (new `AppEnteredBackground` platform event), and Android `mce_args` keep quoted arguments together.
- 09_openworld: the three mission target men play the idle clip instead of standing in the bind pose (an `Animator` on their model; M-OPENWORLD E9).
- Traffic light lamps, M-SIGNALHEADS step 56b (SBA-128): the kit `SignalHead` component (`mce/kit/signal_head.h`) next to a `LocalTransform` and a `MeshRef` lights its lamp (`Red`, `Amber` or `Green`) when its approach shows that colour, read from the road lane running to the junction; system `kit_signal_heads` after `roads_clock` writes only the entity's own `MeshRef` tint and emissive tint; pure `signal_approach_light` and `signal_lamp_look`; no render change. User guide 29.3.
- Luau `signal` table, M-SIGNALHEADS step 56c (SBA-128): `signal.enabled`, `signal.lamp`, `signal.approach`, `signal.state` (the light the lamp's approach shows now, or "none") and `signal.set{enabled=, approach_x=, approach_z=}` over an entity's `SignalHead`, typed in `definitions.cpp`; bad input raises a named error and writes nothing. User guide 27 and 29.3.
- Visible traffic lights in `samples/09_openworld`, M-SIGNALHEADS step 56d (SBA-128): every approach of the nine signalised junctions has a pole with a housing and red, amber and green lamps (`SignalHead`); the lamp matching the lane's real light is lit, so cars now stop at a light you can see. New `materials/signal.mcmat`; `test_mcp_openworld` checks exactly one lamp of each trio is lit.
- M-SIGNALHEADS plan (docs only): traffic light heads that show the signal (`SignalHead`, Luau `signal`, heads in `samples/09_openworld`), steps 56a to 56d.
- M-WHEELSPIN plan, step 57a (SBA-129): `docs/milestones/M-WHEELSPIN.md` scopes car wheels that turn and steer (kit lifetime of wheel entities, glb split in the generator, wheels on every car prefab of `09_openworld`). Docs only.
- Car wheel models, M-WHEELSPIN step 57b (SBA-130): destroying an entity with `Vehicle3D` now also destroys the wheel entities it names (`wheel_fl` .. `wheel_rr`) and their children, so a removed car no longer leaves wheels behind; removing only the component keeps them. User guide 9 (physics).
- Car body and wheel models, M-WHEELSPIN step 57c (SBA-131): `samples/09_openworld/tools/car_split.py` splits each Kenney car glb into a body without wheels and one wheel centred on its origin (written to `assets/models/cars/` by `gen_assets.py`, not used by the scene yet; deterministic, triangle counts add up to the original; their mesh hashes are recorded in the cook mesh golden).
- Car wheels that turn, M-WHEELSPIN step 57d (SBA-132): every car in `09_openworld` (player's and parked cars, traffic prefab, police) is a body model plus four wheel entities named in `Vehicle3D`, so wheels spin, steer and follow the suspension; `Vehicle3D` track, axles and wheel size match the model and the body stands on the road. `test_mcp_openworld` checks a wheel rotates while driving.
- Seat transitions, M-SEATMOVE step 58a (SBA-133): `VehicleSeat3D::transition` (seconds, default 0 = instant) makes boarding glide the rider from where it stood to the seat and leaving glide it from the seat to the exit point before the controller returns; `Rider3D` gains the engine-written `phase`, `phase_time`, `from_pos`, `to_pos`, `from_rot`, `to_rot`. User guide chapter 9, `docs/milestones/M-SEATMOVE.md`.
- Seat transitions in the city, M-SEATMOVE step 58b (SBA-134): the player's car and the parked cars of `09_openworld` have `VehicleSeat3D.transition` 0.35, so the rider glides into and out of the seat; `test_mcp_openworld` checks the boarding and leaving phases. User guide 18, M-OPENWORLD-GAPS.
- `ui_preview` without the whole project, M-UI-DATA2 step 4 (SBA-156): when the project does not cook (a broken
  scene, say) or has no saved scene, the preview cooks only the document and the theme, fonts, sheets and
  textures it references and starts an empty scene, so a UI screen can be drawn and checked at any time;
  `document_only: true` asks for it. User guide 14. M-UI-DATA2 is done.
- Fix (#377): a `CharacterController3D` keeps its speed when only the entity's rotation changes. A `NavAgent3D` with
  `face_motion` turns the entity every tick, which used to zero the controller's velocity and restart its
  `acceleration` ramp each tick, so patrolling sentries crawled; only a moved position resets it now.
- Stale documents and the close of M-WORKFLOW step 5 (SBA-184, #381): the user guide now describes `ParticleEmitter3D`, the SDK form of
  shipping (`mce build`, `mce ship`), that `CameraRail3D.points`, `TimelinePlayer.bindings` and `Blackboard.entities` must be written
  in full, the sky, decal, `BoxCollider3D` and point-light shadow conventions and the three importer rules; `engine_capabilities`
  lists UI documents and scene changes as data. `ui_preview` named the wrong document in its reply (it read a freed asset record
  after the cook); the renderer logs once when decals are dropped past 64 or 3 textures; the `asset_write` refusal and the
  `scene_save` conflict refusal name their way out. A test with two servers on one scene pins that both saves land.
- Nav mesh bakes carry an integrity hash and their layers are checked, M-FUZZ step 2b (SBA-186): `test_fuzz` found
  that a bake with damaged layer bytes crashed Detour's contour builder (division by zero). `.mcnav` version 2
  ends with an FNV-1a 64 of the bytes before it, and `navmesh_blob_valid` (also behind `NavMesh3D::load`) decodes
  every tile layer and refuses a bad header, tile coordinates, area id or a connection that leaves the grid, is not
  mutual or joins a non-walkable cell, even when the hash was made right again; the importer refuses a hash
  mismatch, and a version-1 file asks for a re-bake (the sample's `nav_13.mcnav` was upgraded).
- The font importer refuses damaged fonts instead of crashing, M-FUZZ step 3b (SBA-187): `.ttf` files are checked
  (table directory, metrics, the cmap subtable stb_truetype reads, glyph data, kern) before stb_truetype sees them, a
  glyph with an inverted or oversized box is an error, and a glyph whose outline rises above its box is skipped with a
  warning. OpenType fonts with CFF outlines are refused with "not a TrueType/OpenType font"; use plain TrueType outlines.
- Fuzzing covers the command line and console, `.mcperf` captures, the WebSocket transport and scene instantiate, M-FUZZ
  step 3c (SBA-187): `test_fuzz_misc`, `test_fuzz_websocket` (raw TCP peers on loopback) and `test_fuzz_scene` found no
  crash. The importer fuzz now runs `.mpg` files by default, since the MPEG decoder overflow is fixed.
- Fuzzing covers the importers, M-FUZZ step 3b (SBA-187): `test_fuzz_importers` mutates committed sources of 25
  extensions (valid JSON with one value swapped as well as raw bytes) and calls each importer; no crash. It found
  that the glTF importer asserts on a wrongly typed accessor value and that a damaged `.ttf` crashes the font
  importer's atlas bake (stb_truetype); the font is fixed in the next entry.
- Fuzzing covers saves, replays, input recordings, replication, rollback and relay packets and Luau source, M-FUZZ
  step 3a (SBA-187): `test_fuzz_player_data`, `test_fuzz_net` and `test_fuzz_script` found no crash in those paths.
  They did find that Luau's bytecode loader trusts its input (an assert in debug, an out-of-bounds read in release);
  the case is skipped unless `MCE_FUZZ_BYTECODE=1` and the options are listed in `docs/milestones/M-FUZZ.md`.
- Video: a damaged `.mpg` no longer reads past the decoder's picture (heap-buffer-overflow found by M-FUZZ in
  pl_mpeg's macroblock copy, where a half-pel motion vector read one row or column past the bound that upstream
  checks). pl_mpeg is patched at fetch time (`cmake/patch_pl_mpeg.cmake`) until upstream has a fix; `test_render`
  keeps one such stream as a regression case.
- M-FUZZ step 4 (SBA-188): the fuzz tests are labelled `fuzz` with a 600 s timeout, and in the ASan stage a UBSan report fails them (`cmake/ubsan.supp` holds pl_mpeg's shift); `check_walls.py` fails a `ChunkType` without a fuzz reader and an importer without a fuzz source (allow-lists carry reasons); new road-network and convar-defaults fuzz cases and OBJ and meshopt-glTF corpora (FBX, MTL and glTF seed from `samples/import_demo`); the road cook's use-after-free on a valid network was found by this gate's ASan run (fixed in GH-538); user guide 5.10.
- Web stage, SBA-189: the browser smoke gives the canvas screenshot 180 s (a 3D sample's frame takes about a minute
  under SwiftShader, so `04_diorama`, `04_cubes` and `05_ashen_court` timed out at 30 s), and `crash::add_context` /
  `remove_context` exist in a browser build, so a project that uses the script host links for the web again.
  The Kindle replay baseline (`tests/web/baselines.json`) moves to `fb72acbe8baa8b11`: the old value predates that
  link fix, and the hash is the same drawn and headless on two runs.
- Luau 2D physics, M-SCRIPT2 step 1 (SBA-190): `mce.force2d`, angular velocity, `awake2d` / `set_awake2d`, `set_enabled2d`, `overlap_point2d`,
  `raycast_all2d`, `circle_cast2d` / `box_cast2d`, and `impulse2d` at a point; a test now fails when a registered `mce` function is not
  declared in `mce.d.luau`.
- Luau: `mce.find_path(from, to, options?)` plans a walk around the static colliders (grid cached until the level changes) and returns
  an array of vectors, or nil when the target is blocked or unreachable.
- Luau: `mce.save` / `load` / `has_save` (save slots), `mce.set_time_scale` / `time_scale`, `mce.shake` and `mce.burst`.
  `mce.load` is applied by the host after the tick through `scene::apply_change`.
- Luau: 3D physics from scripts (`overlap_sphere3d`, `overlap_box3d`, `sphere_cast3d`, `velocity3d`, `set_velocity3d`,
  `angular_velocity3d`, `set_angular_velocity3d`, `impulse3d`, `teleport3d`) and `find_path3d` over the baked navmesh.
- Dungeon (Luau): two chasers per level plan a walk to the player with `mce.find_path`; guide recipes for chasers, hit-stop,
  save slots and 3D pickups.
- Pursuit: a 3D script-only demo (chase over a navmesh, `mce.find_path3d`, `mce.overlap_sphere3d`), played by the script determinism stage.
  `mce.find_path3d` now lists the corners after `from`, like `mce.find_path`.
- Security: Luau bytecode is trusted only from the game's own pack. `MountOptions::allow_code` defaults to false (Script entries
  are dropped at mount with a warning); the player's game pack and the project's own cook ask for true, mods, base packs and
  fetched config do not.
- Camera look fields, M-VISUAL3 step 3a (SBA-199): `Environment3D` gains `vignette`, `vignette_smoothness`,
  `film_grain`, `grain_size`, `chromatic_aberration`, `lens_dirt` / `lens_dirt_intensity` and `tonemapper`
  (0 ACES fit, 1 AgX, 2 Khronos PBR Neutral); `Camera3DComponent` gains `focus_distance` (0 = the environment's
  `dof_focus_distance`). They reach `PostFx::lens` and `PostFx::tonemapper`; the tonemap shader that draws them is
  step 3b, so a frame does not change yet. Save/replay hashes of worlds that carry `Environment3D` change (the struct grew from 440 to 496 bytes); no golden in the
  repo pinned them.
- Decal limit warning, M-VISUAL3 step 6 (SBA-199): when a frame drops visible `Decal3D`s (more than 64, or more than 3
  distinct textures) the player logs one warning naming both limits and the workaround (pack the textures into an atlas
  and give each decal its `uv_rect`): new `Kit3DExtract::note_built(const Scene3D&)`, which also fills
  `Kit3DStats::decals_dropped`. Nothing changes for scenes within the limits.
  `perf_run`, `.mcperf` captures and `perf_compare` inputs carry `decals_dropped` (older captures read 0).
- `Foliage3D` / `TerrainFoliage3D` variation and wind fields, M-VISUAL3 step 6 (SBA-199), data seam: `tint_variation`,
  `wind_height`, `wind_gust`, `wind_flutter` on both components and `mesh_1`..`mesh_3` with `mesh_weights` on
  `Foliage3D` (up to four kinds in one scatter). The defaults keep today's data and frames; the renderer reads the
  fields in the next change, so setting them has no effect yet.
- Foliage variation and wind, M-VISUAL3 step 6 (SBA-199), renderer: `render::InstanceBatch` gains `tint_variation` (a
  copy's colour is `tint` x a mix from white toward it by a hash of the copy's origin) and `wind_ext` (wind height,
  gust, flutter); `Foliage3D` / `TerrainFoliage3D` feed them from `tint_variation`, `wind_height`, `wind_gust` and
  `wind_flutter`. With `wind_height` H the sway profile is `(h / H)^2`, so a 5 m tree no longer bends 25 times a 1 m
  bush; gusts travel along `wind_direction` at 3 m/s; flutter is 4-6 Hz leaf jitter per vertex. `Foliage3D.mesh_1..3`
  with `mesh_weights` scatter up to four kinds at once, one batch per kind (`scatter_foliage` itself is unchanged and
  the split is a hash of each copy's origin, deterministic in `seed`). Every vertex shader that feeds the main
  fragment shader writes a `v_tint` varying (white outside batches). All defaults take today's exact expressions: every
  existing golden is byte-identical. New golden `foliage_variation`.
- Automatic instancing, M-VISUAL3 step 5a (SBA-199): copies of one rigid submesh with the same material and tint
  (`MeshRef`s and `StaticInstances3D` copies alike) now draw as one instanced draw per pass in the main pass, the SSAO
  and velocity prepasses, every sun cascade and every local-light shadow tile, with the same pixels. `Scene3D` gains
  `DrawRun`, `InstancingSettings` / `set_instancing`, `opaque_runs()` and `caster_runs()`, and the counters
  `runs_instanced`, `draws_instanced` and `not_instanced_{blended,terrain,skinned,moving,single,disabled}`;
  `Forward3DStats` gains `runs_instanced`, `draws_instanced`, `shadow_runs_instanced`, `shadow_draws_instanced`,
  `instancing_overflow` and `instancing_bytes`; `Forward3DDesc` gains `instancing`, `instancing_budget` and
  `geometry_ring_bytes` (the frame's instancing uploads stay under a quarter of the geometry ring, the main pass
  reserved first), `InstancingSettings::max_count` (`kMaxInstancesPerRun`) splits longer runs, and `-r.instancing 0`
  turns it off. On by default (every existing golden is byte-identical with it on); the showcase's main-pass draws fall
  by about a third and its shadow draws by about 30 %. New golden `instanced_props`.
  `perf_run`, `.mcperf` captures and `perf_compare` inputs carry `runs_instanced` and `draws_instanced`.
- HDR sky and image-based light, M-VISUAL3 step 4 (#409): `.hdr` (Radiance) and `.exr` (OpenEXR, tinyexr) cook to a linear
  RGBA16F texture that keeps values above 1 (clamped to 65504, NaN/Inf to 0, mips averaged in float); the sidecar takes
  `max_size` (default 2048, a power of two), `exposure` (EV) and `mips`, and `"srgb": true` on an HDR file is a cook error.
  `Environment3D.sky_texture` and `ibl_texture` take them as is. `Environment3D.sky_rotation_deg` turns the sky texture and
  its image-based light about +Y (an HDRI aligned by hand; 0 draws the same frame as before). New tinyexr dependency,
  cook-only, behind its own wall.
- HDR/EXR cook hardening, M-VISUAL3 step 4b (SBA-199): a `.hdr` or `.exr` over 64 megapixels (8192 x 8192) is refused from its
  header with a cook error that says to downscale the source, before any pixel is decoded; truncated `.hdr` files are
  refused instead of padded; the decoder's buffer is used in place (no second full-size copy).
- Material height maps, M-VISUAL3 step 2a (SBA-199): `.mcmat` takes `textures.height`, `height_scale` (0..0.5) and
  `parallax_steps` (`[min, max]`, 4..64), cooked into `MaterialExt` (importer version 2). The kit packs the normal and
  height maps into one 2-layer array under a new texture key (`MaterialOverride::parallax`, `parallax_normal`), and a
  height map that does not match the normal map logs one warning and draws without parallax. The shader that marches
  it is the next step; until then the keys cook and extract but do not change a frame.
- Per-shot camera look over MCP, M-VISUAL3 step 3c (SBA-199): `render_frame` / `render_sheet` take `camera.focus` (meters
  or `"target"`), `camera.exposure` and an `environment` object of `Environment3D` overrides, validated against the
  reflected fields. The player reads them as `r.dof_focus`, `r.exposure_scale` and `r.env_override` (parsed once per
  change). Nothing in the saved scene changes.
- Parallax occlusion mapping draws, M-VISUAL3 step 2b: a material with a `height` map and `height_scale` (step 2a) now
  shows depth that shifts with the view on floors, walls and paths. It fades out at 30 m on High and 15 m on Medium
  and is off on Low (`QualitySettings::parallax_distance`, `parallax_max_steps`); materials without a height map draw
  byte-identical frames.
- `StaticMerge3D`, M-VISUAL3 step 5b (SBA-199): put it on an entity and the rigid `MeshRef` children (and their
  children) merge at runtime into one mesh per material per cell of `cell_size` metres (default 32), drawn in their
  place, so a modular kit of different pieces sharing a colormap costs draws = materials x cells per pass instead of
  one per piece. Animated, blended, transmissive, parallax and `interpolate` children stay separate; moving a child
  in the editor, or bumping `version`, re-merges and retires the old mesh; removing or disabling the component restores
  the per-child draws. New `render::build_merged_mesh(Span<const MergeSource>, Array<byte>&)` (`render/static_merge.h`:
  world placement, normals by the inverse transpose, re-quantization over the merged bounds, one submesh per merge key,
  per-level LOD union, 32-bit indices past 65536 vertices), `kit/static_merge3d.h`, `Kit3DExtract::set_static_merge`
  (the editor viewport turns it off so selection and picking stay per entity) and `Kit3DStats::merged_groups`,
  `merged_children`, `merged_cells`. Nothing changes for scenes without the component (every existing golden is
  byte-identical). New golden `static_merge_kit`; chapter 8 says when to use it against automatic instancing and
  `Foliage3D`.
  `perf_run`, `.mcperf` captures and `perf_compare` inputs carry `merged_groups` and `merged_children`.
- `render::build_merged_mesh`, M-VISUAL3 step 5b (SBA-199): merges many different rigid meshes into one cooked mesh
  payload (`render/static_merge.h`) with one submesh per material, placed by their world matrices, quantized over one
  shared box so the geometry stays watertight across materials, per-level LOD union and 32-bit indices past 65535
  vertices. Blended, transmissive, parallax and skinned sources are left out and counted in `MergeStats`. New golden
  `static_merge_kit`.
- Camera look in the tonemap pass, M-VISUAL3 step 3b (SBA-199): the `Environment3D` fields from 3a now draw. `vignette`
  darkens the corners in linear light, `chromatic_aberration` fringes red and blue toward the edges, `film_grain`
  adds animated mid-tone grain after the grade (FXAA reads its luma before it), `lens_dirt` is lit by bloom, and
  `tonemapper` 1 / 2 select AgX / Khronos PBR Neutral instead of the ACES fit. All off by default: a scene that asks for
  none draws the same frame. The grain and the fringe follow `access.motion_scale`. New goldens `filmic_lens` and
  `tonemap_agx`.
- M-VISUAL3 demo and close (SBA-199): `samples/06_showcase` gains the profiles `visual3` and `visual3off` and a fourth shot,
  "meadow": a parallax cobble floor, the filmic lens, a cooked HDR dusk sky, a yard of 40 crates drawn by automatic
  instancing, a 25-piece modular wall merged into one mesh (`render::build_merged_mesh`, what `StaticMerge3D` runs) and a
  windy meadow of two kinds with colour variation, with the main pass's draw counts printed by `-sheet`. The sample's device
  uses the player's 4 MiB uniform ring. `StaticMerge3D` leaves `sample_coverage.allow`; the milestone record
  `docs/milestones/M-VISUAL3.md` is closed with the per-step table, the known limits and the sheet.
- 09_openworld traffic and walkers on screen (SBA-213): pedestrians with a kinematic `RigidBody3D` walk again. The crowd
  runs after the body sync, stands such a walker on its capsule (its origin is the body's centre) and drives the body by
  velocity, so contacts see a walking speed and far walkers glide between steps; a walker turns round at a parked car
  instead of shoving it. Before, the physics write-back put them back on their spawn point every tick, so they never moved
  and never visibly fled. `samples/09_openworld` starts its camera looking along the avenue, so the traffic and the crowd
  are in the first frame; `drive.input` walks forward to the car.
- Crowd walkers with a body (SBA-214): a walker crossing a junction that meets a car walks back to the kerb instead of
  waiting in front of it for good, and a far walker's long step is swept, so it no longer passes through a thin body.
- Perf record for the camera chain on `09_openworld` (SBA-215): +38 % entities cost 0.12 ms of sim per tick (p50 1.3 to 1.4 ms of a
  16.6 ms budget); no fix needed. `docs/milestones/M-OPENWORLD-PERF.md`.
- Brake lights, M-TAILLIGHT (SBA-216): kit `BrakeLight3D` on a tail lamp (a `ChildOf` the car with a `PointLight3D`) lights while the
  car brakes; every car in `samples/09_openworld` has one. `docs/milestones/M-TAILLIGHT.md`.
- Reverse lamps, M-TAILLIGHT follow-up (SBA-217): `BrakeLight3D` gains `reverse`, `brake_color` and `reverse_color`; the tail lamp turns white
  while the car reverses and is not braking (`Vehicle3D.gear` < 0). `BrakeLight3D` is 48 bytes. 09_openworld cars use it.
- Horn scare, M-HORNSCARE (SBA-218): pedestrians within 12 m of a car that honks run away from it for 2 s (and the panic spreads), through `kit_crowd`'s
  existing fear mechanism. `docs/milestones/M-HORNSCARE.md`.
- LIGHTS indicator, M-HUDLIGHTS (SBA-219): `DriveReadout3D.lights` is 1 while the car's headlights are on; the 09_openworld HUD shows "LIGHTS" in a car
  while they are. `DriveReadout3D` is 16 bytes. `docs/milestones/M-HUDLIGHTS.md`.
- Flashing light bars, M-SIRENLIGHTS (SBA-220): kit `LightFlasher3D` alternates two colours on a `PointLight3D`; the 09_openworld police cars carry a
  red and blue one on the roof. `docs/milestones/M-SIRENLIGHTS.md`.
- Light bars follow the siren, M-SIRENGATE (SBA-221): `LightFlasher3D::follow_siren` keeps a police light bar dark until the car's siren is audible. `docs/milestones/M-SIRENLIGHTS.md`.
- Tail lamps glow while the headlights are on, M-TAILGLOW (SBA-222): `BrakeLight3D::headlight_idle`. `docs/milestones/M-TAILGLOW.md`.
- High-beam headlights, M-HIGHBEAM (SBA-223): the Lights action cycles Auto, On, High, Off; `VehicleLights3D::high_scale`. `docs/milestones/M-HIGHBEAM.md`.
- HUD shows HIGH BEAM, M-HIGHHUD (SBA-224): `DriveReadout3D.lights` is 2 on high beam; 09_openworld has a HIGH BEAM text. `docs/milestones/M-HIGHHUD.md`.
- Blinking turn signals, M-TURNSIGNAL (SBA-225): kit `TurnSignal3D`; every 09_openworld car has left and right amber lamps. `docs/milestones/M-TURNSIGNAL.md`.
- Hazard lights, M-HAZARD (SBA-226): kit `VehicleHazards3D` and the `Hazard` action make both turn signals blink. `docs/milestones/M-HAZARD.md`.
- HUD shows HAZARD, M-HAZARDHUD (SBA-227): `DriveReadout3D.hazard`; 09_openworld has a HAZARD text. `docs/milestones/M-HAZARDHUD.md`.
- Front turn signals, M-FRONTSIGNAL (SBA-228): every 09_openworld car also has left and right amber signals at the front corners. `docs/milestones/M-FRONTSIGNAL.md`.
- Hazards after a crash, M-CRASHHAZARD (SBA-229): `VehicleHazards3D::crash_speed` switches the hazard lights on after a hard hit. `docs/milestones/M-CRASHHAZARD.md`.
- Flash to pass, M-HORNFLASH (SBA-230): `VehicleLights3D::flash_s` makes a honk flash the headlights High. `docs/milestones/M-HORNFLASH.md`.
- Brake strobe, M-BRAKESTROBE (SBA-231): `BrakeLight3D::strobe_decel` strobes the tail lamp on a hard stop. `docs/milestones/M-BRAKESTROBE.md`.
- Brake light follows the pedal, M-BRAKESOFT (SBA-232): `BrakeLight3D::soft_scale` dims the lamp for a light touch of the brake. `docs/milestones/M-BRAKESOFT.md`.
- Indicators linger, M-SIGNALLINGER (SBA-233): `TurnSignal3D::linger_s` keeps a turn signal blinking after the steering straightens. `docs/milestones/M-SIGNALLINGER.md`.
- Rain no longer lights a night sky, M-WEATHERNIGHT (SBA-234, fix): the weather fog colour is dimmed to at most 1.25 times the base fog. `docs/milestones/M-WEATHERNIGHT.md`.
- Worn asphalt texture, M-ROADWEAR (SBA-235, content): lighter weathered road with patches and sealed cracks in the open-world sample. `docs/milestones/M-ROADWEAR.md`.
- Lawn variation, M-GRASSVAR (SBA-236, content): dry patches and worn spots on the open-world grass texture. `docs/milestones/M-GRASSVAR.md`.
- Worn road markings, M-PAINTWEAR step 1 (SBA-237, content): lane lines and crosswalks get a tiling wear texture (duller zones and chips) in the open-world sample. `docs/milestones/M-PAINTWEAR.md`.
- Open-world sample: chips in the road-marking paint are now real holes (alpha-masked paint texture), so the road shows through. Data only.
- Planned visual milestone M-HEADLIGHT (docs only): reflective road paint under headlights, step 3 of M-PAINTWEAR. ROADMAP rows for M-ROADWEAR, M-GRASSVAR, M-PAINTWEAR and M-HEADLIGHT.
- Material format: an optional `retro_reflect` key (0..1, M-HEADLIGHT step 1, SBA-240) stores a reflective-paint factor in bits 24..31 of the material flags; 0 or absent is unchanged. No shader term yet. `docs/milestones/M-HEADLIGHT.md`.
- Open-world sample prep: materials with `retro_reflect` > 0 (reflective paint) now brighten under a local light whose axis meets the eye (M-HEADLIGHT step 2, SBA-241). A material without it, and every existing golden, draws as before. `docs/milestones/M-HEADLIGHT.md`.
- Open-world sample: lane lines and crosswalks are reflective paint (`retro_reflect` 0.8 white, 0.6 yellow, M-HEADLIGHT step 3, SBA-242): a car's headlights light them up from the driver's seat at night. Data only. `docs/milestones/M-HEADLIGHT.md`.
- Retro-reflection night capture note (docs only).
- M-NIGHTSHOT: night_shot.sh capture variant (MCE_NIGHT_SHOT) showing the headlight retro-reflection from the driver seat.
- M-NIGHTSHOT 2: wet variant of the night capture (MCE_NIGHT_SHOT=wet), the retro paint term is unchanged by rain.
- M-WETRETRO: wet roads throw a headlight back up to 60% less from retro-reflective paint (one shader line, wetness 0 unchanged).
- M-VISUAL4: open-world visual audit and the milestone record (ground cover first); docs only.
- M-VISUAL4 step 1: GroundCover3D design note (docs only).
- M-VISUAL4 1: grass tufts over the open-world park lawns with the existing Foliage3D (data only).
- M-VISUAL4 2: life density measured, no change needed (docs only).
- M-VISUAL4 3: manhole covers and asphalt patches on every open-world road (Decal3D, data only).
- M-VISUAL4 4: `NIGHT=beam` capture mode (volumetric fog and a side camera) shows the headlight beam; committed content unchanged.
- M-VISUAL4 6: every open-world tree gets its own tone (MeshRef tint from a position hash, data only).
- Window interior mapping (M-VISUAL4 step 5, SBA-254): a material with `"interior_cells": 1 | 2 | 4` (`.mcmat`) or the glTF material extra `mce_interior_cells` shows a room behind each glossy (glass) texel of that window grid: the view ray is slab-tested against a per-cell room box (hashed wall tint and depth, floor, ceiling, back wall) in the forward mesh shader, and the window's own emission lights the room. Off by default (0): every other material draws byte for byte as before. The open-world sample's upper-floor facades use it. `docs/milestones/M-VISUAL4.md`.
- M-VISUAL5 step 4 measured: the daytime upper-window tone reads fine, recorded without a content change.
- M-VISUAL5 closed: grass step marked done, next candidates listed.
- M-VISUAL6 milestone record added (shopfront glass, lawn variation, kerb wear).
- M-VISUAL6 steps 1 and 3 recorded (shopfront interior analysed, kerb chips tried, neither shipped); step 2 lawn bands marked done.
- Open world: mowing bands over the lawn (every other 5 m band of the ground is a slightly lighter tinted slab), content only (M-VISUAL6 step 2).
- M-VISUAL6 3: a pale concrete gutter strip along both kerbs of every road in the open-world city (content only, no shader change).
- M-VISUAL7 recorded: open-world lot forecourts and edges, tree variety, shopfront rooms (docs only).
- M-VISUAL7 steps 1 and 2 recorded as tried, not shipped (lot apron, slab hedge).
- M-VISUAL7 3: street trees vary in proportion and one oak in eight turns early (content only, no layout change).
- M-VISUAL7 2: a bush hedge row along every block edge of the open-world city (Foliage3D, content only).
- M-VISUAL8 1: grass tufts on the open-world building lots, a strip behind each hedge row (Foliage3D, content only).
- M-VISUAL8 2: tried dry-yellow lot tufts, not shipped (recorded in docs/milestones/M-VISUAL7.md).
- M-VISUAL8 3: sparse white and yellow wildflower tufts in the open-world lot lawns (Foliage3D, content only).
- M-VISUAL8 4: the lot hedge rows use smaller, denser and brighter bushes so they read as one hedge (content only).
- M-VISUAL9 1: tried interior rooms behind shopfront panes with a square 12 m shop tile, not shipped, recorded (docs/milestones/M-VISUAL7.md).
- M-VISUAL9 2: window rooms get less daylight (0.4 to 0.15 of the room albedo) so they read as dim rooms behind glass at noon; the lit-window lamp term is unchanged (render, shader constant).
- M-VISUAL9 3: dim interior rooms behind the shopfront panes (a square 12 m shop tile, mce_interior_cells 4 on shop_a and shop_b; content only).
- M-VISUAL10 1: tried a lighter asphalt tint, not shipped, recorded (docs/milestones/M-VISUAL7.md).
- M-VISUAL10 2: lighter, neutral grey asphalt colour map for the open-world roads (texture regrade, content only).
- editor core, mcp: new tool `entity_jitter` gives the selected entities a bounded, repeatable random move, turn and size (M-SCATTER).
- editor: Edit > Randomize... gives the selection a random move, turn and size within ranges, with a repeatable seed (M-SCATTER).
- Editor, M-SCENEDIFF step 1: `diff_scenes` / `format_diff` compare two scene documents by entity id and reflected field.
- Editor, M-SCENEDIFF step 2: `mce scene diff <before> <after>` prints what changed between two scenes and exits 1 when they differ.
- MCP, M-SCENEDIFF step 3: `scene_diff` returns what changed between two scenes, or between a saved scene and the open one.
- Editor, M-SCENEFIND step 1: `find_entities` / `format_hits` find the entities of a scene document by name, component or prefab link.
- Editor, M-SCENEFIND step 2: `mce scene find <scene>... [--name] [--component] [--prefab]` prints the entities that match.
- MCP, M-SCENEFIND step 3: `scene_find` tool returns the entities of the open scene (or a saved one) that match a name part, a component or a prefab link.
- Editor, M-SCENEFMT step 1: `mce scene fmt <scene>... [--write]` checks that scenes are in the canonical text, or rewrites them.
- Editor, M-SCENELINT step 1: `lint_scene` / `format_lint` find empty and duplicate sibling names, zero scale, non-finite transforms and missing parents in a scene document.
- Editor, M-SCENELINT step 2: `mce scene lint <scene>...` prints the mistakes in scenes and exits 1 when there are findings.
- MCP, M-SCENELINT step 3: `scene_lint` returns the mistakes in the open scene or in a saved scene.
- Editor, M-SCENEMIGRATE: a scene can load a component under its old name when a rename row says so; the table is empty until a format bump needs it.
- Editor, M-SCENEMIGRATE: a scene can also load a field under its old name when a rename row says so; `mce_scene_fmt --write` rewrites such files in the current spelling.
- Editor, M-SCENEREFS: `scene_lint` / `mce scene lint` also report a reference to an entity the scene lacks.
- Editor, M-SCENESTATS step 1: `scene_stats` / `format_stats` summarize a scene document (entities, depth, prefab instances, components in use, position bounds).
- Editor, M-SCENESTATS step 2: `mce scene stats <scene>...` prints what each scene holds.
- MCP, M-SCENESTATS step 3: `scene_stats` tool returns what the open scene (or a saved one) holds.
- Scene tabs, M-SCENETABS step 1: `SceneTabs` in editor core keeps several scene files open; switching parks unsaved changes in the autosave file and restores them. The Scenes panel follows in step 2.
- Scenes panel, M-SCENETABS step 2 (closes the milestone): a tab per open scene; opening another scene parks unsaved changes in the autosave file instead of asking, and the tab brings them back; Quit asks while any tab has changes.
- `scripts/ci/check_docs.py` (walls) checks that every member of the Luau API tables (`mce.*`, `mission.*`, ...) is named in the scripting guide or `docs/engine/script.md`, M-SCRIPTDOC.
- `mce.log(msg, level?)` takes "info" (default), "warn" or "error"; warnings and errors count in `.mctest` log checks, M-SCRIPTLOG.
- `mce profile <project>`, M-SCRIPTPROF step 1: each scene script's updates, average and peak steps against its budget (also `run_headless`'s `scripts`).
- A script that runs out of its step budget now fails with the line that spent it (`spin:2: step budget exceeded (200000 per tick)`), M-SCRIPTPROF step 2.
- `mce.log` lines read `[<name>] script: <message>`, naming the script that wrote them, M-SCRIPTPROF step 3.
- `mce inspect --trace <entity>:<Component.path>` (with `--every N`) samples fields during the headless run and prints them as a table, M-SCRIPTPROF step 4.
- Planned: M-SCRIPTTEST (record only), `.mctest` checks for entity counts and script step budgets.
- `.mctest` and `playtest` get a `{"count": "<Component>", <op>: n}` check: how many live entities (spawned ones included) have the component, M-SCRIPTTEST step 1.
- `.mctest` and `playtest` get a `{"script": "a.luau", "metric": "peak_steps", <op>: n}` check on a scene script's step profile, M-SCRIPTTEST step 2.
- M-SEASONS plan (docs only): `docs/milestones/M-SEASONS.md` adds an opt-in `Season` component (a season phase from the `WorldClock` day count over a configurable year length, with pure `season_phase`, `season_foliage_tint` and `season_snow_bias` helpers) that `Kit3DExtract` applies to the `Foliage3D` / `TerrainFoliage3D` batch tint and the drawn snow cover without mutating components or adding a shader, plus Luau `weather.set_season` and `weather.season_phase()` and a `12_weather` log line; steps 19a to 19d. Follow-up of M-DAYNIGHT, M-WINDSWAY, M-SNOWCOVER, M-WEATHER and M-GROUNDMIST.
- An opt-in season as data, M-SEASONS step 19a: the optional `Season` component (year length in days, start phase, spring, autumn and winter foliage tints, winter density, snow cover and cold bias, strength) and the pure `season_phase`, `season_foliage_tint`, `season_foliage_density` and `season_snow_bias` in `mce/kit/season.h`. There is no system and nothing is stored; nothing reads it yet (19b to 19d), so existing scenes are unchanged; the `12_weather` scene carries a `Season`. Guide 9.19q.
- Season feed, M-SEASONS step 19b: `Kit3DExtract` multiplies the tint (rgb only) of the `Foliage3D` and `TerrainFoliage3D` batches by `season_foliage_tint` after the foliage look and the wind sway, and raises the local `render::SnowCover` by the season's drawn cover floor and lee shift (before the quality tier, so `r.snow_cover 0` still wins; only with a `Weather` and a `SnowCover`). The simulated `SnowCover` and every authored component are not written; a scene with no `Season`, `enabled` 0, `strength` 0 or in summer renders as before. Density thinning is dropped: the terrain scatter order is row-major, so a prefix of the copies is not an unbiased thinning (recorded in `docs/milestones/M-SEASONS.md`).
- Luau seasons, M-SEASONS step 19c: `weather.set_season{enabled=, year_days=, start_phase=, spring_tint={r,g,b}, autumn_tint={r,g,b}, winter_tint={r,g,b}, winter_density=, snow_cover_bias=, cold_bias=, strength=}` writes the first `Season` (every key optional, clamped to the component's Range, tints 0..4 per channel; an unknown key, a non-number, a tint that is not a table of three numbers or a scene without a `Season` raises a named error and writes nothing; it never adds the component), the getters `weather.season_<key>()` (the three tints return `r, g, b`) and the read-only `weather.season_phase()` from the kit helper on the first `WorldClock`'s day and hour (the fixed `start_phase` with no clock). Typed in `mce.d.luau`. `samples/12_weather` sets `year_days` 1 on its `Season` (its 600 s day would make a 12-day year too slow to show) and logs `season:` every 150 ticks; only its expectations move.
- M-SEASONS step 19d (docs and close): guide section 9.19q completed and the 08-3d Seasons paragraph, the milestone record and its follow-ups; docs only.
- M-SEASONTOUR plan (docs only): `docs/milestones/M-SEASONTOUR.md` plans a data-only `samples/14_seasons` that runs one whole year in 60 s (a 2 s `WorldClock` day and a 30-day `Season`, 3600 ticks at 60 Hz) so one run shows the foliage tint and thinning of every season, the `SnowCover` frost, a lake that freezes and thaws (`WaterIce`) and autumn leaves that fall because the season reaches autumn (`LeafFall` with `manual` 0), under a slowly orbiting camera, with a Luau `season:` log every 150 ticks that the headless test pins at the four season centres; no engine code, no new asset; steps 22a to 22c. Follow-up of M-SEASONS, M-FREEZE and M-LEAFFALL.
- One-minute-year sample, M-SEASONTOUR step 22b: `samples/14_seasons` is a data-only game (assets plus one Luau script, no C++, no new asset) that plays a whole year in 60 s (3600 ticks): trees whose `Foliage3D` canopies follow the `Season`, a pond that freezes and thaws (`WaterIce`), a `SnowCover` frost and autumn leaves that fall only because the season reaches autumn (`LeafFall` with `manual` 0), under a camera that orbits once per year; `ctest -R seasons` pins the `season:` log at the four season centres and the `state_hash` of two plays, and two `slow` windowed captures write the autumn and winter frames. User guide 9.19t and the 18-samples row.
- Editor, M-SELALL: Ctrl+A selects every entity of the scene and Ctrl+I the ones that are not selected; both are in Edit > Select.
- Editor, M-SELHISTORY 1: `SelectionHistory` remembers the entities you selected (64 entries, same twice is one, entries ahead drop on a new selection) and steps back and forward over the ones that still exist; Alt+Left / Alt+Right follow.
- Editor, M-SELHISTORY 2: Alt+Left / Alt+Right (and Edit > Previous selection / Next selection) step through the entities you selected; deleted entities are skipped and the history is per open scene.
- Editor, M-SELMATCH: the Hierarchy filter box has a "Select N matches" button that selects every entity whose name matches.
- Editor, M-SELRELATED: Alt+Up / Alt+Down / Alt+Shift+Down select the parents, children or all descendants of the selection; Edit > Select adds Siblings.
- Editor, M-SELSETS 1: `SelectionSets` keeps nine numbered groups of selected entities and recalls the ones that still exist; Ctrl+Shift+1..9 / Alt+1..9 follow.
- Editor, M-SELSETS 2: Ctrl+Shift+1..9 stores the selection in a numbered set and Alt+1..9 selects it again; Edit > Selection sets lists them.
- Editor, M-SELSIMILAR: Edit > Select > Similar selects every entity with the same components as the primary selection.
- Sequence form, M-SEQEDIT step 1: `SequenceForm` in editor core turns a `.mcseq` into an editable step list and back, saving only through the cook-first write. The Sequence panel follows in step 2.
- Sequence panel, M-SEQEDIT step 2 (closes the milestone): a double click on a `.mcseq` in Assets opens the Sequence panel (step list with add, remove and reorder, per-kind fields, sound and prefab pickers, loop, Save cooks first, Revert).
- Kit (M-SHOTFX): `FireOn::Fired` (a `WeaponFired3D` names its weapon and its `aim_from` camera). Sample: the 09_openworld player's shots show a muzzle flash and a small view kick. Record: `docs/milestones/M-SHOTFX.md`.
- M-SHOTMARKS plan: pooled bullet-hole decals for the open-world sample (docs/milestones/M-SHOTMARKS.md).
- kit: `BulletHole3D` and system `kit_bullet_holes`: a ring of decals shows where shots land (not placed in a scene yet).
- 09_openworld: a ring of 24 bullet-hole decals marks where shots land on walls, cars and the ground.
- M-SHOTMARKS closed: milestone file, the three limit notes and the roadmap row updated.
- Claude skill `mce-gamedev` (SKILL.md and references) under `docs/skills/mce-gamedev/`: how to make a game with the engine over MCP, formats, kit components, Blender/glTF rules, CC0 sources, performance budgets, determinism and CI rules.
- `mce-gamedev` skill: police, wanted and road-following pitfalls added to `docs/skills/mce-gamedev/references/`.
- Editor, M-SNAPSEL: Edit > Snap to grid rounds the selected entities' world X and Y to the snap step.
- M-SNOWCOVER milestone record (snow that settles on up-facing surfaces while it snows and melts after, opt-in), planned in `docs/milestones/M-SNOWCOVER.md`.
- Snow cover render data, M-SNOWCOVER step 6a: `render::SnowCover` (`cover`, `coverage`, `noise_scale`, `wind_bias`, `noise_enabled`) with `Scene3D::set_snow_cover()` / `snow_cover()`, the quality fields `QualitySettings::snow_cover` / `snow_noise` (Low keeps the whitening and drops the noise breakup), `apply_quality(quality, snow)` and the convar `r.snow_cover` (0 = the snowless frame). Data only: nothing draws it yet (the shader is step 6b, the kit component step 6c).
- Snow cover in the kit, M-SNOWCOVER step 6c: new `SnowCover` component (`mce/kit/snow_cover.h`, one per scene: `strength`, `build_seconds`, `melt_seconds`, `coverage`, `noise_scale_m`, `wind_bias`, and the engine-written saved `snow_q`/`cover`), registered by `install_weather` with the system `kit_snow_cover` (after `kit_weather`), which grows the cover in integers while `Weather.current` is snow and melts it afterwards. `Kit3DExtract` hands the scene `cover * strength` (through `apply_quality`) only when it has both a `Weather` and a `SnowCover`; every other scene stays bare and its state hash is unchanged (`Weather` is untouched). User guide 9.19.
- Snow cover draws, M-SNOWCOVER step 6b: `Scene3D::set_snow_cover()` with a cover above 0 whitens up-facing
  surfaces (ground, roofs, box tops, terrain, the top of a sphere) under a world-anchored noise mask (the puddles'
  integer-hash value noise, periodic over 256 m, so a floating-origin rebase keeps the patches in place): albedo goes
  toward 0.9 white, roughness toward 0.8, metallic toward 0, and the normal map flattens. `coverage` is the share of
  the ground that whitens at full cover, `noise_scale` the patch cell in meters, and `wind_bias` favors slopes facing
  downwind (+x, the way the weather's snow drifts) over windward ones. Snow wins over puddles and the wet darkening
  under it. The Low tier (`noise_enabled` false) draws an even layer of the same mean cover instead of the patches.
  Walls stay bare; unlit materials are untouched; reflection probes and the irradiance volume capture the snowless
  scene. Cover 0 draws byte-identical frames (every existing golden unchanged); new golden `snow_plaza`.
- Weather and SnowCover durations no longer divide by zero (M-SNOWCOVER, SNOWCOVER-4): `transition_seconds`, `dry_seconds`, `auto_change_seconds` and `SnowCover.build_seconds` / `melt_seconds` set to `+Inf` or a huge value (`FLT_MAX`) are clamped to 2^31 ticks instead of overflowing `llround` and wrapping a denominator to 0 (SIGFPE while it snowed). Values in range, and 0 / NaN / negative (one tick), behave as before, so state hashes do not change.
- Luau snow cover and the weather sample snows, M-SNOWCOVER step 6d (milestone closed): `weather.snow_cover()` reads the engine-written cover (0..1) of the first `SnowCover` (`mce/kit/snow_cover.h`); `weather.snow_strength()`, `snow_build()`, `snow_melt()`, `snow_coverage()`, `snow_scale()` and `snow_wind()` read the authoring fields and `weather.set_snow{strength=, build=, melt=, coverage=, scale=, wind=}` writes any of them (every key optional, values clamped to the component's Range). An unknown key (`cover` is engine-written), a non-number (NaN included) or a scene without a `SnowCover` (or a world without weather) raise a named Luau error and write nothing. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Weather entity carries a `SnowCover` (build 4 s, melt 10 s, no new entity, count stays 11), the cover builds to 0.372 by tick 2250 while the snow is in effect and melts after, the script logs `snow:` every 150 ticks and the headless test pins it. The scene's state hash changes (new component, 600 ticks 54b18dd8cfa09bcc, 2700 ticks 90548a5682bd9818); `SnowCover` leaves `sample_coverage.allow`. User guide 18 and 27.3.
- M-SNOWSPARKLE plan: an opt-in `SnowSparkle` kit component that adds glints over settled snow as one render-side emitter (steps 31a to 31d).
- Snow sparkle as data, M-SNOWSPARKLE step 31a: the optional `SnowSparkle` component (a settled-snow-cover gate, a low-sun elevation band, a manual floor, rate, spawn box, size, lifetime, colour, particle budget, seed, strength) and the pure `snow_sparkle_amount` and `snow_sparkle_look` in `mce/kit/snow_sparkle.h`. There is no system and nothing is stored; nothing reads it yet (31b to 31d), so existing scenes are unchanged; the `12_weather` scene carries a `SnowSparkle`. Guide 9.19za.
- Snow sparkle feed, M-SNOWSPARKLE step 31b: `Kit3DExtract` reads the first `SnowSparkle`, `SnowCover` (`cover * strength`), the sun elevation, cloud and rain and, at an amount above 0, adds one local additive `render::ParticleEmitter` from `snow_sparkle_look` (id `0xFFFF0008`, a flat box around the camera, rate and budget scaled by `particle_scale`), counted in `stats_.particle_emitters`; nothing is written, and a scene with no `SnowSparkle`, `enabled` 0, `strength` 0 or an amount of 0 (no snow cover and no manual floor, high sun, cloud, rain) renders as before.
- Luau snow sparkle, M-SNOWSPARKLE step 31c: `weather.set_snow_sparkle{enabled=, cover_low=, cover_full=, sun_low=, sun_high=, manual=, rate=, box_xz_m=, height_m=, size_m=, lifetime_s=, color={r,g,b}, max_particles=, seed=, strength=}` writes the first `SnowSparkle` (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not a table of three numbers or a scene without a `SnowSparkle` raises a named error and writes nothing; it never adds the component), the getters `weather.snow_sparkle_<key>()` (`weather.snow_sparkle_color()` returns `r, g, b`) and the read-only `weather.snow_sparkle_active()`, the snow sparkle amount 0..1 from the kit helper with the cover of the first `SnowCover`, the sun elevation of the `Environment3D` hour, the cloud kind factor times the intensity and the rain of the first `Weather` (the same amount the renderer draws). Typed in `mce.d.luau`. `samples/12_weather` logs `snow_sparkle:` every 150 ticks beside `dusk_bat:`; its expectations move, nothing else.
- M-SNOWSPARKLE step 31d: the user guide has a "Snow sparkles" paragraph and the milestone and the ROADMAP row are closed.
- Tests: `player_soak` runs `mce_player -headless` for 1500 ticks under a capture and fails when the live heap allocation count grows (new milestone M-SOAK, step 1).
- Tests: `scene_demo_soak`, `extras_2d_soak` and `stream_demo_soak` play a shipped pack for 1500 ticks under a capture and fail when the live heap allocation count grows (M-SOAK step 2).
- Tests: an editor soak opens, edits, undoes and switches scenes 200 times and fails when the live heap allocation count grows (M-SOAK step 3; the milestone is done).
- M-SOAK step 4: a real-GPU soak on a rented RTX 4090 (GL and sdlgpu, 60000 frames each over two water scenes): no leak in the heap allocation count or the card memory; the sdlgpu frame-time rise is the card clock falling; recorded in the milestone.
- Source panel, M-SOURCEEDIT: any JSON source file opens as text in a Source panel (a double click on a kind with no panel of its own, or Edit source... in the Assets menu). The cook checks the text as you type and lists problems with line and column; Save writes only text the cook accepts.
- Screen-space reflections reach rougher surfaces by default (M-REFLECT2 follow-up 4): the default `ssr_max_roughness`
  (`Environment3D` and `render::ScreenSpaceReflections::max_roughness`) is 0.6 instead of 0.5; `ssr_roughness_fade` stays
  0.2. Surfaces up to roughness 0.4 take the full reflection and it fades out by 0.6, so a 0.5 surface now shows a soft
  reflection (the GPU round r8 measured the gather clean there without TAA, for about +0.003 ms). Scenes with SSR on and
  materials between 0.4 and 0.6 (`06_showcase`, `09_openworld`) change look; set `ssr_max_roughness` 0.5 for the old one.
- mcp: new tool `scene_find_stacked` lists entities that are exact copies of each other on one spot, such as an array duplicate with a step of zero (M-STACKLINT).
- Kit (M-STATUS 1): `StatusEffects` (up to 8 timed effects on `Health3D`: `Regen`, `Poison` through `apply_damage`, `Armor`, `MaxHealth` bonuses applied as a remembered change), events `ApplyStatus` / `ClearStatus` in and `StatusApplied` / `StatusEnded` / `StatusRefused` out, system `kit_status`. Installed by `install_stock`. Docs: `docs/engine/kit.md`.
- Kit, Luau (M-STATUS 2): a consumable with `regen` + `regen_seconds` or `armor_boost` + `boost_seconds` stats starts the matching effect on use (refused, not consumed, when the user cannot carry it); new Luau global `status` with `add`, `has` and `clear`, typed in the definitions.
- Sample (M-STATUS 3): `samples/12_loot` drinks an elixir (`regen`, `armor_boost` stats) and takes a poisoned goblin strike; `loot_test.cmake` pins the `status:` lines and the run is 150 ticks. Closes M-STATUS.
- Player (M-STATUS HUD): Text widgets named `status_1` to `status_8` show the entity's active status effects and item cooldowns with the time left (`elixir 3.5s`); `ItemGridFeed`, user guide chapter 12.
- Strings grid, M-STRINGSED step 1: `StringsGrid` in editor core loads every locale table of a project into one key by locale grid and saves each edited table back as CSV (comment rows and extra columns kept), only through the cook-first write; `validate_and_save_source` now cooks non-native sources too. The Strings panel follows in step 2.
- Strings panel, M-STRINGSED step 2 (closes the milestone): a double click on a `.csv` string table in Assets opens the Strings panel, every locale in one key by locale grid (filter, missing only, in-place cells, add and remove key, Save cooks each changed table first, Revert).
- M-SUNSHAFTS plan: screen-space sun light shafts (god rays: a radial accumulation toward the sun from the opaque
  prepass depth and a bright-sun mask, faded by elevation and by the sun leaving the screen, as a post pass before the
  flare and bloom), `render::SunShafts`, `r.sun_shafts`, an opt-in `SunShafts3D` component with `kit3d.h` untouched
  (steps 45a to 45f); nothing is built yet.
- Sun shafts seam, pure helpers and quality, M-SUNSHAFTS steps 45a and 45b: `render::SunShafts` (`enabled` off by default, `intensity`, `length`, `decay`, `threshold`, `cap`, `visibility`, `scatter_m`) and `PostFx::shafts` in `scene3d.h`, `Forward3DStats::sun_shafts` / `sun_shafts_strength`, the private `shafts_pipe_`, `shafts_comp_pipe_`, `shafts_buf_` (released in `shutdown`) and the `record_sun_shafts` declaration in `forward3d.h`; `mce/render/sun_shafts.h` (`sun_shafts_project`, `_elevation_fade`, `_view_fade`, `_medium`, `_tint`, `_soft_clamp`, `_samples`, `_hash`, `_frame`; narrow header, no `scene3d.h`), `QualitySettings::sun_shafts` (off on Low) and `sun_shafts_samples` (0 / 16 / 32), the convar `r.sun_shafts` (0 = the frame without the pass) and the `PostFx::shafts` clamps (NaN to the default) in `apply_quality(quality, shadows, post)`. Nothing draws it yet (the pass is 45c), every frame is unchanged.
- Sun shafts pass and `SunShafts3D`, M-SUNSHAFTS steps 45c and 45d: with `PostFx::shafts.enabled` and the sun in front of the camera above the horizon, Forward3D adds god rays right after the exposure histogram and before the lens flare (after TAA, depth of field and motion blur; before the underwater look, the lens rain, the haze, bloom and the tonemapper): a half-resolution pass walks from every pixel toward the sun over the HDR frame and the half-resolution opaque prepass (16 samples on Medium, 32 on High, a fixed per-pixel jitter), counting only sky samples brighter than `threshold` (the sun disk; opaque geometry occludes, clouds dim the disk), and a full-resolution composite adds the soft-clamped rays (never above `cap` per channel), veiled by distance on geometry. The pass backs off to 0.4 where the volumetric fog is drawn and fades out under water; fills `Forward3DStats::sun_shafts` / `sun_shafts_strength`. The setting off, the Low tier, `r.sun_shafts 0`, a sun behind the camera or below the horizon and render-to-texture views record nothing, so the frame is unchanged bit for bit. The optional `SunShafts3D` component (`mce/kit/sun_shafts.h`: `enabled`, `intensity`, `length`, `decay`, `threshold`, `cap`, `cloud_follow`, `scatter_m`; the first enabled one by entity index is read) switches it on through the Kit3DExtract feed (cloud cover dims it by `cloud_follow`); the sun and the fog are the scene's own. The default `threshold` 1 is measured: the sky stays at or under 0.65 HDR luminance and the disk at 6 (atmosphere, sun 4 degrees up) to 23.6 (gradient sky). Limits: the pass needs the prepass pipeline (SSAO, SSR, contact shadows or the edge outline on at startup; one log warning otherwise); screen space only (an off-screen or transparent caster casts no shaft, and the rays leave with the disk at the border); an orthographic view is unsupported.
- M-SUNSHAFTS: the accumulation shader drops NaN luminance so one bad HDR texel cannot become a streak; the review follow-ups are recorded in the milestone.
- Sun shafts sample and docs, M-SUNSHAFTS steps 45e and 45f: `kit3d_tour` has the `tour_shafts` scene (`samples/kit3d_tour/gen_shafts.py`: a sun 4 degrees above the horizon ahead of the camera, a row of nine tall trunks and a wall with a gap between the camera and the sun, light exp² fog, a `SunShafts3D`), the headless test `sample_kit3d_tour_shafts_headless` and the GPU capture `sample_kit3d_tour_shafts_gpu`; user guide section 8 describes the sun shafts pass (the bright-sun mask and occlusion, the order against the flare, bloom and the underwater look, the tiers, `r.sun_shafts`, the `SunShafts3D` component, the volumetric fog back-off and the limits) and the `PostFx` and `Forward3DStats` rows; M-SUNSHAFTS is done.
- M-SUNSHAFTS: the sun shafts buffer is recreated by the first view that draws shafts, so a window view recorded after a render-texture view keeps half-resolution shafts after a resize (they no longer fall back to full resolution or vanish with the edge outline on).
- editor: a fuzz now drives scene tabs through random open, switch, edit, save and close sequences (M-TABSFUZZ); no defect found.
- Asset thumbnails, M-THUMBS step 1: `mce/editor/asset_thumb.h` draws a small picture of an asset on the CPU (textures downscaled over a checker, audio as a waveform, meshes flat-shaded from a three-quarter view, a plain tile for other kinds); the same asset always gives the same pixels.
- MCP `asset_thumbnail` (M-THUMBS step 2): a picture of one asset (a texture, a sound's waveform, a mesh) as PNG, or a contact sheet of a whole folder, drawn on the CPU. Read-only.
- Assets panel thumbnails, M-THUMBS step 3: a **Grid** checkbox shows the catalog as thumbnails (textures, audio waveforms, meshes, plain tiles by type). A cache draws a few per frame on the CPU and redraws a picture when its file changes.
- M-THUMBS is done: asset thumbnails in the Assets panel grid and the MCP `asset_thumbnail` tool, drawn on the CPU. Follow-ups (Ogg audio, prefab previews, lit material previews) are listed in the milestone record.
- M-TRACERS plan: tracer lines for shots in the open-world sample (docs/milestones/M-TRACERS.md).
- kit: `Tracer3D` and system `kit_tracers`: a ring of boxes draws a short line along every shot (not placed in a scene yet).
- 09_openworld: a ring of 16 tracer boxes draws a short bright line along every shot.
- M-TRACERS closed: the tracer line is struck from the open limits of M-SHOTFX and the open-world gaps list.
- Docs (M-TRAFFICAVOID): design note for traffic going around a wreck by taking the free neighbouring lane. Record: `docs/milestones/M-TRAFFICAVOID.md`.
- Kit (M-TRAFFICAVOID): a traffic car stuck behind a stopped car nobody drives (a wreck) takes a free lane beside it on a road with two lanes in its direction. Record: `docs/milestones/M-TRAFFICAVOID.md`.
- Kit (M-TRAFFICAVOID): cars dodging a wreck in the same tick no longer choose the same gap in the neighbouring lane. Record: `docs/milestones/M-TRAFFICAVOID.md`.
- Kit (M-TRAFFICAVOID): a car that went round a wreck returns to the lane it left once it is clear (new saved field `TrafficDriver3D::home`). Record: `docs/milestones/M-TRAFFICAVOID.md`.
- Docs (M-TRAFFICAVOID): design note for passing a wreck through the oncoming lane on one-lane roads. Record: `docs/milestones/M-TRAFFICAVOID.md`.
- Kit (M-TRAFFICAVOID): `TrafficDriver3D::offset`, a saved sideways offset inside the lane that pure pursuit steers for (nothing sets it yet). Record: `docs/milestones/M-TRAFFICAVOID.md`.
- Kit (M-TRAFFICAVOID): on a one-lane road a car stuck behind a wreck now passes it through the oncoming lane when that is empty, and comes back. Record: `docs/milestones/M-TRAFFICAVOID.md`.
- Kit (M-TRAFFICAVOID): test for several cars passing a wreck in a row; the milestone is closed. Record: `docs/milestones/M-TRAFFICAVOID.md`.
- M-TRANSLUCENT plan: opt-in thin-surface translucency (leaves, grass, paper, wax and ears lit from behind glow with
  their own colour) and wrap lighting (a soft terminator for skin-like surfaces) as two material properties, `.mcmat`
  `translucency` / `wrap` and glTF `KHR_materials_diffuse_transmission`, for the sun, point and spot lights and the
  back side's ambient, render-side only (steps 41a to 41h); nothing is built yet.
- Translucency seam, M-TRANSLUCENT step 41a (TRANSLUCENT-2): `MaterialFlags` reserves bits 8..15 (translucency) and 16..23 (wrap) of
  `MaterialChunk::flags` as quantized 0..1 factors, with the accessors in `mce/asset/material_translucency.h`;
  `Forward3DDesc::translucency` and `Forward3DStats::translucent_draws` are added. Data only: nothing reads them yet, every existing
  material reads 0 (off) and no cooked format changes.
- Translucency helpers and material cook, M-TRANSLUCENT steps 41b and 41c (TRANSLUCENT-3): `mce/render/translucency.h` (`wrap_diffuse`, `wrap_extra`, `translucency_back`, `translucency_object`, `translucency_frame`, `kTranslucencyDistortion` / `kTranslucencyPower` / `kTranslucencyScatter`; narrow header), `QualitySettings::translucency` (every tier), `translucency_ambient` and `translucency_scatter` (off on Low) and the convar `r.translucency` (0 = plain diffuse). The `.mcmat` importer reads `translucency` and `wrap` (0..1, out of range is a cook error) and the glTF importer reads `KHR_materials_diffuse_transmission` (`diffuseTransmissionFactor`; its colour factor and textures warn once and are not used), accepts `KHR_materials_volume` and reads the material `extras` `mce_translucency` / `mce_wrap`; the values are cooked into the material's flags word. Nothing draws them yet (the shaders are 41d and 41e); a material without the keys cooks to the same bytes as before.
- Thin-surface translucency and wrap lighting drawn, M-TRANSLUCENT steps 41d and 41e (TRANSLUCENT-4): a material with `translucency` lets a share of its diffuse through from the back, tinted by its own colour (a leaf, a petal, a paper screen or a lamp shade lit from behind glows), as `KHR_materials_diffuse_transmission` mixes it (a front-lit translucent leaf is no brighter than before), for the sun (with its own back shadow, so a leaf behind another leaf stays dark, and the sun's cookie), for point and spot lights (their shadow and cookie included) and, on Medium and High, for the ambient seen through the back (the sky's SH9 irradiance, the hemisphere gradient or the irradiance volume along the inverted normal). On Medium and High a forward-scatter lobe brightens the glow where the view looks into the light. A material with `wrap` wraps the diffuse of the sun and the local lights past the terminator (a soft edge for skin, wax, cloth, fruit). Metal does not transmit, snow on its upper face damps it seen from either side, unlit and terrain materials ignore it; instanced foliage batches draw it as the single draws. `Forward3DStats::translucent_draws` counts the draws that carry it; `r.translucency 0` or `Forward3DDesc::translucency = false` draws the plain frame bit for bit. No new texture, buffer, pass or sampler; an off draw pays one per-draw compare.
- Translucency in the editor, the tour and the guide, M-TRANSLUCENT steps 41f to 41h: the Material panel gets `Translucency` and `Wrap` sliders (`MaterialForm::translucency` / `wrap`, written to the `.mcmat` keys of the same names); `kit3d_tour` gets a fourth scene `scenes/tour_translucent.mcscene` (a low sun behind a `Foliage3D` row of alpha-masked leaf cards with `KHR_materials_diffuse_transmission`, a paper screen, a paper lantern around a `PointLight3D`, and wax, plain and `extras.mce_wrap` spheres; named to sort after `tour`, so the default run and its hash are unchanged), its assets from the deterministic `samples/kit3d_tour/gen_translucent.py`, `sample_kit3d_tour_translucent_headless` and a `slow` GPU capture `sample_kit3d_tour_translucent_gpu`; chapters 5 and 8 document translucency and wrap, and the glTF extension names are checked against the Khronos READMEs (`KHR_materials_diffuse_transmission` is still a Release Candidate there).
- M-UNDERWATER plan: the camera under water (per-channel absorption and fog from the prepass depth, a gentle screen
  wobble and a minimal surface-from-below lid with no pop when crossing the surface, as a post pass before bloom that
  reads the existing water carrier), `render::Underwater`, `r.underwater`, no new kit component (steps 44a to 44f);
  nothing is built yet.
- Underwater seam, pure helpers and quality, M-UNDERWATER steps 44a and 44b: `render::Underwater` (`enabled`, `strength`, `wobble`, `fog_scale`, `band`) and `PostFx::underwater` in `scene3d.h`, `Forward3DStats::underwater` / `underwater_submersion`, the private `underwater_pipe_` (released in `shutdown`) and the `record_underwater` declaration in `forward3d.h`; `mce/render/underwater.h` (`underwater_band`, `underwater_submersion`, `underwater_sigma`, `underwater_transmittance`, `underwater_scatter`, `underwater_light`, `underwater_window`, `underwater_lid_distance`, `underwater_frame`; narrow header, no `scene3d.h`), `QualitySettings::underwater` (all tiers) and `underwater_detail` (0 / 1 / 2), the convar `r.underwater` (0 = the frame without the look) and the `PostFx::underwater` clamps (NaN to the default) in `apply_quality(quality, shadows, post)`. Nothing draws it yet (the pass is 44c), every frame is unchanged.
- Underwater pass, M-UNDERWATER step 44c: with a water plane on (`Scene3D::water()`) and the camera below its mean level (plus a crossing band wider than the swell), Forward3D turns the frame into an underwater picture right after the flare and before the lens rain, the heat haze and bloom (after TAA, depth of field, motion blur and the exposure histogram, so the look neither enters the TAA history nor pumps the exposure): per-channel Beer-Lambert absorption over the distance from the half-resolution opaque prepass (red first), the water's scatter colour as fog, a gentle whole-cycle screen wobble (one octave at Medium, two at High), and, for up-going rays that meet the surface first, a lid with a bright Snell window straight up and a dark fog-coloured mirror beyond the critical angle. The crossing blends with the submersion, so it has no pop. Low (or a renderer without the prepass pipeline, said once) draws a flat tint with no prepass. Fills `Forward3DStats::underwater` / `underwater_submersion`. No water, the camera above the band, `PostFx::underwater.enabled` false, strength 0, `r.underwater 0` or a render-to-texture view record no pass and create nothing, so the frame is unchanged bit for bit; the pipeline is compiled on the first frame that needs it. Kit-side check (44d, no component): the existing `Water` feed reaches the pass's inputs unchanged and nothing is written to the world.
- Underwater sample and docs, M-UNDERWATER steps 44e and 44f: `kit3d_tour` has the `tour_underwater` scene (`samples/kit3d_tour/gen_underwater.py`: a calm `Water` at level 0 over the tour's terrain moved 6 m down, a pillar that rises through the surface, three spheres at about 3, 8 and 20 m that show the red-first fade and the fog, the camera 2 m below the surface), the headless test `sample_kit3d_tour_underwater_headless` and the GPU capture `sample_kit3d_tour_underwater_gpu`; user guide section 8 describes the underwater pass, the wave-free test and crossing band, tiers, `r.underwater`, tuning through the `Water` colours and the limits; M-UNDERWATER is done.
- M-UNDERWATER cleanup (UNDERWATER-5): the underwater pipeline is now created at startup in `create_pipelines` (like the lens
  rain) instead of on the first dive, so a refused shader is per renderer rather than per process and the first dive has no
  compile hitch; the off path still records and creates nothing. Stale `record_underwater` comment in `forward3d.h` fixed
  (comment-only change to a wide header, include fan-out unchanged at 183 TUs). No frame changes.
- Editor, M-UNIQUENAMES: Edit > Make names unique gives entities that share a name a numbered suffix (Wall, Wall (2), Wall (3)); one undo step.
- Kit (M-VEHICLEHIT): `VehicleRam3D` makes a moving `Vehicle3D` hurt the `Health3D` bodies in front of it (behind it when reversing), with the driver as instigator. Record: `docs/milestones/M-VEHICLEHIT.md`.
- Tests (M-VEHICLEHIT): `tests/kit/test_gta_slice.cpp` runs the open-world loop across modules (car runs a civilian over, police witness, wanted level, chase).
- M-VISUAL12 1: smooth Blender `hedge.glb` (320 triangles, continuous normals) for the 09_openworld lot-edge hedge rows, replacing the jagged alpha-card `bush` there (content only; new cook golden row).
- Docs (M-WASTED): milestone record for the busted and wasted respawn flow (design only, no code yet).
- Kit (M-WASTED 1): `Respawn3D` and `RespawnPoint3D`: a dead (wasted) or arrested (busted) player wakes up at the nearest hospital or station with full health and no wanted level (`Respawned3D`). Record: `docs/milestones/M-WASTED.md`.
- Kit (M-WASTED 2): the respawn wait shows "WASTED" or "BUSTED" as a caption (`Respawn3D::caption`). Record: `docs/milestones/M-WASTED.md`.
- M-WATER plan (docs only): `docs/milestones/M-WATER.md` adds an opt-in `Water` component (a camera-following water plane with summed Gerstner waves as pure functions of position and time) fed to the renderer through a `render::WaterSurface` seam PR, a water shader step (Opus-written with independent Opus review) with animated normals, fresnel sky reflection, depth tint and shore foam, a `water_height_at` query and Luau `water.*` for gameplay; steps 15a to 15e.
- An opt-in water surface as data, M-WATER step 15a: the optional `Water` component (level, extent, wave count,
  amplitude, wavelength, steepness, wind direction and follow, speed, shallow and deep colour, depth scale, reflectivity,
  roughness, foam) and the pure `water_wave_set`, `water_height`, `water_normal` and `water_phase_speed` in
  `mce/kit/water.h` give a Gerstner wave height and normal at any position and time. There is no system and nothing is
  stored; nothing reads it yet (15b to 15d), so existing scenes are unchanged. Guide 9.19k.
- Water render data, M-WATER step 15b (seam): `render::WaterSurface` (`level_y`, `half_extent`, `wave_count`, `amplitude`, `wavelength`, `steepness`, `wind_dir`, `time`, `speed_scale`, `shallow_color`, `deep_color`, `depth_scale_m`, `reflectivity`, `roughness`, `foam_amount`, `foam_width_m`, `enabled`, default disabled) with `Scene3D::set_water()` / `water()`, the quality field `QualitySettings::water` (Low keeps a flat, foamless plane), `apply_quality(quality, water)` with clamping and `wind_dir` normalisation, and the convar `r.water` (0 = no plane). Data only: nothing draws it yet (the shader is step 15c, the kit feed the second half of 15b).
- Water feed, M-WATER step 15b (kit half): `Kit3DExtract` fills `render::WaterSurface` from the first `Water`: the authored
  level, extent, waves, colours and foam, `time` as the value `set_time` gets in the same extract wrapped with
  `water_wrap_time` in f64, and the main direction from `wind_dir_deg` or, when `wind_follow` is above 0 and the scene has a
  `WindDirection`, from its heading; the result goes through `apply_quality` (Low flat and foamless, `r.water 0` no plane).
  Nothing is set without a `Water`, when disabled or with a non-finite level; `Environment3D`, fog, sky and the light are
  never touched. Nothing draws the plane yet (step 15c).
- Render: the main pass draws `render::WaterSurface` (`Scene3D::set_water()`, M-WATER 15c): a flat, camera-following
  square (16 x 16 cells, centre snapped to whole cells) at `level_y` (world height; the floating origin's y is taken
  off), drawn after the opaques and before the sky and the blended draws, depth-tested and depth-written. New shaders
  `kWaterVS` / `kWaterFS`; the sky's cloud, star and moon code moved into the shared `MCE_GLSL_SKY_LAYERS` (the sky pass
  is unchanged), which the water's reflection calls. Shading: the Gerstner normal of `kit::water_normal` (the kit's wave
  tables expanded on the CPU, the floating origin and the wrapped clock folded into one f64 phase per wave), each wave
  fading to flat under 8 pixels per wavelength, two small fixed detail ripples; Schlick fresnel (F0 0.02, times
  `reflectivity`) between the body tint and the reflected sky (gradient or texture at the `roughness` lod, clouds, moon
  and stars, horizon haze); a GGX glint from the frame's light whose width grows with the faded waves; the body from
  `shallow_color` to `deep_color` by the optical depth along the view ray to the opaques behind, read from the half-size
  prepass shared with SSAO (run for the water when nothing else ran it); shore foam within `foam_width_m` of that
  surface, in moving stripes broken by the crests; fog last. Without the prepass pipelines, and for the Low tier's flat,
  foamless plane, a distance tint and no foam. New pass uniforms `p_water` .. `p_water5` and `p_wave[8]` after
  `p_moon2` (PassU stays 1280 bytes). The pipeline is made on the first frame with water. Every existing golden
  unchanged on GL and SDL GPU; new goldens `water_calm`, `water_sea`, `water_night`; pixel tests in
  `test_render3d_water_gl`. (M-WATER 15c)
- Luau water, M-WATER step 15d (Luau half): the `water` table over the first `Water` (`mce/kit/water.h`). `water.set{level=, half_extent=, wave_count=, amplitude=, wavelength=, steepness=, wind_dir=, wind_follow=, speed_scale=, shallow_color={r,g,b}, deep_color={r,g,b}, depth_scale=, reflectivity=, roughness=, foam_amount=, foam_width=, enabled=}` writes it (every key optional, clamped to the component's Range; an unknown key, a non-number, a colour that is not three numbers or a scene without a `Water` raises a named error and writes nothing; the setter never adds the component), the getters carry the key names (`water.level()`, `water.shallow_color()` returns `r, g, b`, ...), and the read-only `water.height_at(x, z)`, `water.normal_at(x, z)` (`x, y, z`) and `water.submerged(x, y, z)` evaluate the drawn waves at the scene time `tick * dt` with the renderer's main direction, so a float follows exactly what is on screen. New kit helpers `water_height_at` / `water_normal_at` (a `Water`, a position and a raw scene time). Typed in `mce.d.luau`, guide section 9.19m. The sample is the next step.
- New sample `samples/13_water`, M-WATER step 15d (sample half): a no-code sea with a shore. A default `Water`, a sloped sand island whose top crosses the water level (depth tint and foam), a fixed `Environment3D` sun and sky, and a crate that `water.luau` keeps on `water.height_at(x, z)` and tilts to `water.normal_at(x, z)` every tick, logging `water:` every 150 ticks. Tests `sample_water_headless_600` (600 and 2700 ticks: same hash twice, the crate rides 0.1 m above the surface within the wave amplitude, `submerged` true under and false on the island) and the slow `sample_water_gpu` smoke frame. `samples/12_weather` is untouched. Guide sections 9.19m and 18.
- Fix a stale water plane (WATERFIX): `Scene3D::begin` never cleared the water carrier and the kit extract only set it when an enabled `Water` existed, so after a `Water` was removed, disabled, given a non-finite level or its entity destroyed, the previous frame's plane (and the caustics and underwater look that follow it) kept drawing in the same `Scene3D`. `Kit3DExtract::extract` now resets the carrier to the disabled default every frame before the `Water` feed; a frame with an enabled `Water` is unchanged bit for bit.
- M-WEAPONFEEL plan: reload, dry-fire and weapon-switch feedback for the open-world sample (docs/milestones/M-WEAPONFEEL.md).
- kit: `Weapon3D` pushes `WeaponReloadStarted3D`, `WeaponReloaded3D` and `WeaponDry3D`; `EventSfx3D` gains reload, reloaded, dry and switch clips (168 to 280 bytes).
- 09_openworld: the player's EventSfx3D also plays sounds for reload start and end, an empty-gun click and a weapon switch.
- M-WEAPONFEEL closed: milestone file and the open-world gaps list updated.
- Kit (M-WEAPONSTAT): worn items' `damage` stats add to a `Weapon3D` on the same entity as a remembered change (`Equipment::damage_applied`), applied once and given back on unequip. Docs: `docs/engine/kit.md`.
- Kit (M-WEAPONSWITCH 1): `Loadout3D` and `WeaponPreset3D` (`mce/kit/loadout3d.h`): switch the player's single `Weapon3D` between up to three presets with per-slot ammo; `WeaponSwitched3D` event. No sample change yet. Record: `docs/milestones/M-WEAPONSWITCH.md`.
- Sample (M-WEAPONSWITCH 2): 09_openworld has a pistol, an SMG and a shotgun on `Loadout3D` (keys 1 to 3, X / Z, D-pad up / down); the HUD shows the weapon name. Record: `docs/milestones/M-WEAPONSWITCH.md`.
- Kit (M-WEAPONSWITCH 3): `AmmoShop3D` restocks the `Loadout3D` weapons in the backpack and a `Confiscate3D` arrest cuts their reserve too. Record: `docs/milestones/M-WEAPONSWITCH.md`.
- M-WEATHER milestone record (follow-up of M-DAYNIGHT): weather state, environment response, precipitation and lightning, Luau and a demo, planned in `docs/milestones/M-WEATHER.md`. M-GPU-VERIFY notes that long windowed `-capture_ticks` runs stalled under a loaded CI run.
- Weather state, M-WEATHER step 1: `Weather` (`mce/kit/weather.h`), one per scene: `target` kind (clear, overcast, rain, storm, snow), `transition_seconds`, and the engine-written `current`, `intensity`, `wind` and `wetness`, all exact integer ratios (saved, replay-stable); optional seeded random schedule (`auto_change_seconds`, `seed`); event `WeatherChanged`. System `kit_weather` runs after `kit_timed_light`. Opt-in, writes no environment fields yet; user guide 9.19.
- Weather to environment, M-WEATHER step 2: `kit_weather` now modulates the `Environment3D` resource (sun intensity and colour, ambient, exposure, fog density and colour) by the current kind and `intensity`, on top of the day cycle's values and without drift (`Weather` gains read-only `env_valid`, `env_base`, `env_applied`). Clear weather leaves the environment bit-identical; clearing restores the authored values. Wind stays in `Weather.wind`. Table in the header and user guide 9.19.
- Precipitation and lightning, M-WEATHER step 3: `Precipitation3D` (on a `ParticleEmitter3D` entity) drives rain and snow from the `Weather` kind, intensity and wind and follows the primary camera; `Lightning` schedules seeded strikes in storms from an integer hash, flashes the sun and ambient light through `Weather.flash_mul` (new, read-only; no drift) and pushes `LightningStruck {thunder_delay_ticks}`. Opt-in; scenes without them are unchanged. Table in `precipitation.h` and user guide 9.20.
- Luau `weather` global, M-WEATHER step 4a: thin over the first `Weather` component (`mce/kit/weather.h`), no state of its own. `weather.kind()` (kind in effect) and `weather.target()` as strings, `weather.set(kind, transition_seconds?)` writes `Weather.target` (and `transition_seconds`), `weather.intensity()`, `weather.wind()`, `weather.wetness()`. A world without a Weather, an unknown kind or a NaN raise a named Luau error. Typed in `mce.d.luau`; user guide 27.3.
- Sample `samples/12_weather`, M-WEATHER step 4 (milestone closed): a data-only street with a `Weather` (10 s transitions) over a noon `WorldClock` with a `DayCycle`, a `Precipitation3D` on a `ParticleEmitter3D`, a `Lightning` (seed 7) and a Luau forecast (`weather.set` rain at tick 60, storm 600, snow 1500, clear 2100; logs the weather every 150 ticks). Tests: `tests/script/test_weather_demo.cpp` (sun bits at tick 0, clear bit-identical to a run without the forecast, rain/storm/snow intensity and emitter rate, storm darker than clear, two strikes for the pinned seed, environment back to the clear bits, state hash), `sample_weather_headless_600`, GPU smoke `sample_weather_gpu` (one frame at tick 1500, `slow`). `Weather`, `Precipitation3D` and `Lightning` leave `sample_coverage.allow`.
- M-WEATHERAUDIO milestone record (rain and wind ambience beds driven from the weather, opt-in, user-supplied clips), planned in `docs/milestones/M-WEATHERAUDIO.md`.
- Rain and wind ambience beds, M-WEATHERAUDIO step 10a: the optional `WeatherAudio` component (`rain_source`,
  `wind_source`, `rain_db`, `wind_db`, `fade_seconds` 3, `enabled`) and the system `kit_weather_audio` (after
  `kit_weather`) drive `AudioSource::gain_db` of two author-placed looping sources from `Weather`: rain level = kind
  weight (clear 0, overcast 0.15, rain/storm 1, snow 0.35) x intensity, wind level = `Weather.wind`, each a saved
  integer ramp (`rain_q`, `wind_q` out of 2^24), gain = max dB + 20 log10(level) floored at -60. Sources are never
  started or stopped and `Weather` is not written; a world without `Weather`, `WeatherAudio` or audio resources is
  untouched. Guide 9.19f.
- Luau rain and wind beds and the weather sample's `WeatherAudio`, M-WEATHERAUDIO step 10c (milestone closed): `weather.rain_level()` and `weather.wind_level()` (read-only, the engine-written `rain_q` and `wind_q` as 0 to 1), `weather.audio_rain_db()`, `weather.audio_wind_db()`, `weather.audio_fade()` and `weather.audio_enabled()` read the first `WeatherAudio` (`mce/kit/weather_audio.h`) and `weather.set_audio{rain_db=, wind_db=, fade=, enabled=}` writes it. Every key is optional and values are clamped to the component's Range (`enabled`: any non-zero number is 1); an unknown key, a non-number (NaN included) or a scene without the component (or a world without weather) raise a named Luau error and write nothing. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Weather entity carries a `WeatherAudio` pointing at two clip-less looping `AudioSource` entities (Rain Bed and Wind Bed, so the sample stays silent) and the script logs `audio:` every 150 ticks (entity count 12 to 14). The scene's state hash changes (600 ticks dc236463f3739995, 2700 ticks 0e772206f8671297, each identical on two runs of the built `mce_player`); `WeatherAudio` leaves `sample_coverage.allow`. User guide 9.19f, 18 and 27.3.
- M-WETSURFACE milestone record (wet surfaces from `Weather.wetness`: darker porous albedo, sharper reflections and puddles, opt-in), planned in `docs/milestones/M-WETSURFACE.md`.
- Wet surfaces render data, M-WETSURFACE step 5a: `render::WetSurfaces` (`wetness`, `darken`, `roughness`, `puddles`, `puddle_scale`, `puddles_enabled`) with `Scene3D::set_wet_surfaces()` / `wet_surfaces()`, the quality fields `QualitySettings::wet_surfaces` / `wet_puddles` (Low keeps the darkening and drops puddles), `apply_quality(quality, wet)` and the convar `r.wet_surfaces` (0 = the dry frame). Data only: nothing draws it yet (the shader is step 5b, the kit component step 5c).
- Wet surfaces draw, M-WETSURFACE step 5b: `Scene3D::set_wet_surfaces()` with a wetness above 0 darkens porous
  (rough, non-metal) albedo, lowers dielectric roughness toward `WetSurfaces::roughness` and, unless the tier drops
  them (Low), collects puddles on up-facing surfaces from world-anchored value noise (integer hashing, periodic over
  256 m so a floating-origin rebase keeps them in place): darker, roughness 0.03, the normal map flattened. Terrain
  takes the same path, unlit materials and metals' albedo do not; reflection probes and the irradiance volume capture
  the dry scene. Wetness 0 draws byte-identical frames (every existing golden unchanged); new golden `wet_plaza`.
  `apply_quality(q, wet)` now clamps wetness, puddles, darken and roughness to 0..1 and the puddle cell to 0.25..256 m.
  Nothing sets it from the weather yet (the `WetSurfaces` kit component is step 5c).
- Wet surfaces in the kit, M-WETSURFACE step 5c: new `WetSurfaces` component (`mce/kit/wet_surfaces.h`, one per scene: `strength`, `darken`, `wet_roughness`, `puddles`, `puddle_scale_m`), registered by `install_weather`. `Kit3DExtract` hands the scene `Weather.wetness * strength` (through `apply_quality`) only when the scene has both a `Weather` and a `WetSurfaces`; every other scene stays dry and its state hash is unchanged (`Weather` is untouched). User guide 9.19.
- Luau `weather` wet surfaces, M-WETSURFACE step 5d: thin over the first `WetSurfaces` (`mce/kit/wet_surfaces.h`). `weather.wet_strength()`, `weather.wet_darken()`, `weather.wet_puddles()` and `weather.wet_puddle_scale()` read the fields; `weather.set_wet{strength=, darken=, puddles=, puddle_scale=}` writes any of them (every key optional, values clamped to the component's Range). An unknown key, a non-number or a scene without a `WetSurfaces` raise a named Luau error and write nothing. Typed in `mce.d.luau`; user guide 27.3.
- Sample `samples/12_weather` turned wet, M-WETSURFACE step 5d (milestone closed): the `Weather` entity carries a `WetSurfaces` (strength 4, darken 0.5, puddles 0.6), so the street darkens and puddles as `Weather.wetness` rises in the rain and storm (the strength lifts the slow wetness of 0.165 at the storm's tick 1500 to 0.66). The scene's state hash changes (a new component, the entity count stays 11); `WetSurfaces` leaves `sample_coverage.allow`. User guide 18.
- M-WINDDIR milestone record (one scene wind direction for foliage sway and the snow lee side, opt-in), planned in `docs/milestones/M-WINDDIR.md`.
- Wind direction state in the kit, M-WINDDIR step 8a: new `WindDirection` component (`mce/kit/wind_direction.h`, one per scene: `degrees`, `drift_degrees_per_minute`, and the engine-written saved `angle_q`/`frac`/`seeded`), registered by `install_weather` with the system `kit_wind_direction` (after `kit_weather`), which keeps the heading as an integer in 1/65536 degree and advances it by a fixed-point drift. `wind_direction_vector()` gives the render-only unit vector. Nothing reads it yet; a scene without it is unchanged. User guide 9.19d.
- Render: `render::SnowCover` gains `wind_dir` (xz, default +x), normalized to unit length by `apply_quality`
  (NaN, inf or a near-zero vector fall back to +x). Data seam only: no shader reads it yet, every frame is unchanged.
  (M-WINDDIR 8b)
- Render: the snow's lee bias follows `render::SnowCover::wind_dir` (`dot(ng.xz, wind_dir)` in place of the
  hard-wired `ng.x`), uploaded as the new `p_snow2` pass uniform (written only when cover > 0). The default (1, 0)
  draws byte-identical frames (every existing golden unchanged, `snow_plaza` included); a wind toward -x moves the
  extra snow to the -x-facing slopes. New golden `snow_plaza_west` (an even layer at coverage 0.6, wind -x).
  (M-WINDDIR 8c)
- Wind direction in the extract, M-WINDDIR step 8d: `Kit3DExtract` sets `render::SnowCover::wind_dir` from the scene's
  `WindDirection` and rotates each `Foliage3D` / `TerrainFoliage3D` batch's `wind_direction` by the heading relative to
  +x when the scene has a `Weather` and a `WindDirection`. Batch fields only (no re-scatter); a scene without a
  `WindDirection` is byte-identical. Snowfall particles still fall as before.
- Luau wind direction and the weather sample's turning wind, M-WINDDIR step 8e (milestone closed): `weather.wind_degrees()`, `weather.wind_drift()` and `weather.wind_heading()` read the first `WindDirection` (`mce/kit/wind_direction.h`; the heading is the engine-written `angle_q` in degrees, 0 up to 360) and `weather.set_wind_direction{degrees=, drift=}` writes the authored heading and drift. Every key is optional and values are clamped to the component's Range; an unknown key (the engine-written `angle_q`, `frac` and `seeded` included), a non-number (NaN included) or a scene without the component (or a world without weather) raise a named Luau error and write nothing. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Weather entity carries a `WindDirection` (degrees 0, drift 6 degrees a minute) and the script logs `wind dir:` every 150 ticks (entity count stays 12). The scene's state hash changes (600 ticks 5463334e203a41ea, 2700 ticks bb09296188893bfb, each identical on two runs of the built `mce_player`); `WindDirection` leaves `sample_coverage.allow`. User guide 18 and 27.3.
- Rain and snow particles follow the scene wind direction, M-WINDDIR step 8f: `kit_precipitation` leans the `Precipitation3D` emitter direction and gravity along the first `WindDirection`'s unit vector (`direction = (x*inv*u.x, -inv, x*inv*u.y)`, `gravity = (g*wind*u.x, -v, g*wind*u.y)`) instead of +x only, when a `Weather` and a `WindDirection` both exist; with no `WindDirection` the written bits equal the old formula (a test compares them). Tests in `tests/kit/test_precipitation_wind.cpp`. Sample `samples/12_weather` (it has a `WindDirection`, turning 6 degrees a minute) changes its state hash: 600 ticks 2844c6e99fa787cf (was 5463334e203a41ea), 2700 ticks 3eaf9918c1799c87 (was bb09296188893bfb), each identical on two runs of the built `mce_player`. No test pins these hashes. User guide 9.19d and 9.20.
- M-WINDGUST plan (docs only): `docs/milestones/M-WINDGUST.md` adds an opt-in `WindGust` component and system that produce seeded, integer-state gusts modulating an effective wind for foliage sway, cloud drift, snow bias, rain slant and the wind audio bed without changing `Weather.wind`; steps 12a to 12d.
- Wind gusts, M-WINDGUST step 12a: the optional `WindGust` component (strength, gap/rise/fall/peak ranges, seed,
  `affects` mask, integer gust state with explicit pads) and the system `kit_wind_gust` (after `kit_wind_direction`)
  produce a deterministic, saved gust level from the seed; the pure `effective_wind(Weather, WindGust*, bit)` in
  `mce/kit/wind_gust.h` returns `Weather.wind` bit-identically unless a gust applies. `Weather` is never written and no
  consumer reads the gust yet (12b, 12c), so existing scenes are unchanged. Guide 9.19h.
- Wind gusts, M-WINDGUST step 12b: `Kit3DExtract` reads the optional `WindGust` (read only) so foliage sway uses
  `effective_wind` (sway bit) and the snow lee bias becomes `clamp(wind_bias * (1 + strength * gust), 0, 1)` (snow bit).
  Cloud drift is not gusted: the render side computes the offset as `speed * time`, so a speed change would jump the
  layer. A scene without a `WindGust` (or with the bit clear, `enabled` 0 or a zero level) extracts bit-identically.
  Guide 9.19h.
- Wind gusts, M-WINDGUST step 12c: `kit_precipitation` (rain and snow slant) and `kit_weather_audio` (wind bed target)
  read `effective_wind` with the rain and audio bits. Both already run after `kit_wind_gust` (registration order), so a
  gust arrives in the same tick. The wind fed to the emitter is rounded to 1/64 only while a gust applies; without a
  `WindGust` (or with the bit clear, `enabled` 0 or a zero level) emitters and gains are bit-identical. Guide 9.19h.
- Luau wind gusts and the weather sample's `WindGust`, M-WINDGUST step 12d (milestone closed): `weather.gust_strength()`, `gust_min_gap()`, `gust_max_gap()`, `gust_min_rise()`, `gust_max_rise()`, `gust_min_fall()`, `gust_max_fall()`, `gust_min_peak()`, `gust_max_peak()`, `gust_seed()`, `gust_affects()` and `gust_enabled()` read the first `WindGust` (`mce/kit/wind_gust.h`) and `weather.set_gust{strength=, min_gap=, max_gap=, min_rise=, max_rise=, min_fall=, max_fall=, min_peak=, max_peak=, seed=, affects=, enabled=}` writes it; `weather.gust_level()` (`gust_q` over 2^24) and `weather.effective_wind()` (the gusted wind with every consumer bit applied) are read-only. Every set key is optional and clamped to the component's Range (`seed` and `affects` rounded down; `enabled`: any non-zero number is 1); an unknown key (gust_q included), a non-number (NaN included) or a scene without the component (or a world without weather) raise a named Luau error and write nothing, and the setter never adds the component. Typed in `mce.d.luau`. Sample `samples/12_weather`: the Weather entity carries a `WindGust` (defaults), so sway, rain slant and the wind bed gust, and the script logs `gust:` every 150 ticks (entity count stays 14; the `audio:` wind levels at ticks 450, 1500 and 2400 follow the gusted wind). The scene's state hash changes (600 ticks e5999f2b1dddc366, 2700 ticks 5ba2343321b19fbf, each identical on two runs of the built `mce_player`); `WindGust` leaves `sample_coverage.allow`. Clouds stay out of the milestone (dropped in 12b). User guide 9.19h, 18 and 27.3.
- M-WINDSWAY milestone record (foliage sway follows `Weather.wind`, opt-in, applied at extract), planned in `docs/milestones/M-WINDSWAY.md`.
- Foliage sways with the weather's wind in the kit, M-WINDSWAY step 1: new `WindSway` component (`mce/kit/wind_sway.h`, one per scene: `amplitude_gain` 4, `frequency_gain` 1.5, `gust_gain` 0.6, `flutter_gain` 3), registered by `install_weather`. Only a scene with both a `Weather` and a `WindSway` changes: `Kit3DExtract` scales the `Foliage3D` and `TerrainFoliage3D` batches' amplitude, frequency, gust and flutter by `Weather.wind` (`1 + (gain - 1) * wind`); the foliage components are never written and the scatter cache is not invalidated. Every other scene extracts exactly as before. User guide 9.19.
- Luau `weather` wind sway, M-WINDSWAY step 2: thin over the first `WindSway` (`mce/kit/wind_sway.h`). `weather.sway_amplitude()`, `weather.sway_frequency()`, `weather.sway_gust()` and `weather.sway_flutter()` read the four gains; `weather.set_sway{amplitude=, frequency=, gust=, flutter=}` writes any of them (every key optional, values clamped to the component's Range). An unknown key, a non-number (NaN included) or a scene without a `WindSway` (or a world without weather) raise a named Luau error and write nothing. Typed in `mce.d.luau`; user guide 27.3.
- Sample `samples/12_weather` sways, M-WINDSWAY step 2 (milestone closed): the `Weather` entity carries a `WindSway` (default gains: amplitude 4, frequency 1.5) and a `Foliage3D` patch (60 copies of the building box, no new entity, entity count stays 11), so the patch sways 1.3 times its authored amplitude in clear weather and 2.9 times in the storm. The script logs the factor per weather kind and the headless test pins it. The scene's state hash changes (new components); `WindSway` leaves `sample_coverage.allow`. User guide 18.
- Windows test fixes, M-PLATFORM-CI step 4: `.gitattributes` checks text out with LF (the byte-for-byte tests
  `import_demo_reimport` and the scene round trip failed on CRLF checkouts); `cli_test` runs its fake `mce_mcp` through
  a `.cmd` on Windows; `run_transcript.py` reads server pipes with a thread there (`select` takes only sockets); the
  terrain editor test closes its stream before undo rewrites the file.
- Windows test fixes, M-PLATFORM-CI step 4: the cook writes each output through a temp name of its own (process id and
  counter) and accepts a content-addressed file another process wrote first, so two editor servers cooking one project
  no longer fail with "cannot write cooked output"; the `playtest` event check matches MSVC type names, which carry a
  `struct ` prefix.
- Test bots that act, M-WORKFLOW step 6c (#391): `playtest` / `.mctest` bots take `hold` (actions held the whole run, a
  crouch walk), `hold_when` (`[{action, entity, field, value}]`, held while a component field check is true: crouch while
  `Perceiver.sees` is 1), `stop_when` (stand still while a field check is true) and a `walk_to` waypoint
  `{at, wait, press: [actions]}` that presses once on arrival. A stealth test no longer needs a custom C++ system writing
  `InputState`. User guide 14 describes them.
- Perceiver forward and `perception_debug_lines`, M-WORKFLOW step 6a (#391): the new MCP tool `perception_debug_lines`
  plays the saved scene headless and reports each `Perceiver`'s world eye, forward, `yaw_deg`, range, angle, what it sees and
  the debug lines (cone edges, arc, line to the target); `kit::perceiver_views` gives C++ the same eye and forward. User guide
  13 now says where the cone points: the world rotation of the entity that holds the `Perceiver`, so `NavAgent3D`
  `face_motion` plus a second system turning a child doubles the yaw.
- Cook: a scene or prefab is re-cooked when the C++ default of a component field it omits changes
  (the scene importer's `schema_hash()` now includes the default-constructed bytes of each type; before, only
  the field layout counted and a baked old default stayed in `cooked/`). (M-WORKFLOW 6b, #391)
- Console: `console::set_defaults(path)` makes the `name value` lines of a file the convars' defaults, and the player
  reads `defaults.cfg` beside its pack (or `-defaults <path>`) before the saved options load, so a project can
  ship its own defaults while a player's saved choice and the command line still win and a default is never written to
  `settings.cfg`. (M-WORKFLOW 7, PR 4a, #382)
- Assets: a project's `.mcdefaults` (convar name -> true/false, number or text) cooks to a new chunk type, `CHNK_CVARS`
  (`ConvarDefaults`), the "name value" lines `console::set_defaults` reads; `asset_create` knows the kind. Cook side
  only: the player applies it in the next PR, so existing packs and runs are unchanged. (M-WORKFLOW 7, PR 4b-1, #382)
- Player: the pack's convar-defaults chunk (`.mcdefaults`) is applied at start-up on every platform, before
  `defaults.cfg`; a project with two `.mcdefaults` files is a cook error naming both; a pack without the chunk starts
  as before; a mod's pack is data and its defaults are ignored. Undertow ships `ui.reference_height = 720`.
  (M-WORKFLOW 7, PR 4b-2, #382)
- Docs: user guide 27.3 says one `mce.get`/`mce.set` call may span fields of several components (now tested) and
  points to `ScriptVars` for state between ticks; guide 12 says why one scene holding the title and the level
  shows the title again on Retry, and to split them. (M-WORKFLOW 7, PR 1, #382)
- Scenes: `scene::find_entity(world, name)` finds a live entity by the name its scene gave it (the cook already kept
  the names; `instantiate` dropped them). Names live in the `EntityNames` resource, so no component is added and
  the state hash is unchanged; a scene change clears them. The Luau binding `mce.find` comes in a later step.
  (M-WORKFLOW 7, PR 9, #382)
- Kit: `UiFlow.keep_audio` (with `pause`) keeps the sound going under a pause or title screen: the audio bridge and
  `SfxTrigger` run on held ticks while the game stays held (a new `audio::PauseMix` resource carries the flag; a pause hold without it stays silent). Off by
  default, so existing scenes and replays are unchanged. (M-WORKFLOW 7, PR 6+7, #382)
- Scripts: `mce.find(name)` returns the entity a scene gave that name, or `nil` (the first live one in scene order if
  several share it; entities spawned at run time have no name). It reads the `EntityNames` resource, so it changes
  nothing and a run hashes the same. (M-WORKFLOW 7, PR 10, #382)
- Player: the convar `ui.overlay_theme` (a `.mcuitheme` GUID, default empty) gives the subtitles, sound captions and
  the cutscene skip prompt the theme's Body font (else Title font) instead of the built-in pixel font; a theme that
  does not load is logged and the pixel font stays. `ThemeData::overlay_font()` picks the font. (M-WORKFLOW 7, PR 3, #382)
- Scripts: `ScriptSystem.during_cutscenes` (default off) keeps a script running while a cutscene holds the game;
  a pause hold still stops it, and a flagged script runs after the others of its phase. Scenes that do not set it
  behave and hash as before. (M-WORKFLOW 7, PR 8, #382)
- UI: the convar `ui.reference_height` (default 0 = off) makes `mce_player` grow the UI with the window's short side
  over the height the UI was authored for, so a UI built for 720 is not tiny at 1080p; the display's own scale still
  wins where it is larger. `ui::compute_ui_scale` takes the height as an optional last argument. (M-WORKFLOW 7,
  PR 2, #382)
- Kit: `UiFlowRules` (next to `UiFlow`) shows, hides, toggles a screen, loads a scene or quits on a signal (sequence
  emit, timeline key, behavior-tree emit, `mce.signal`) or when a component field becomes equal to, above or below a
  value, in up to eight scene-data rules that also run on held ticks. `UiFlow` and existing scenes are unchanged.
  (M-WORKFLOW 7, PR 5, #382)
- Assets: a glTF sidecar's `"animations_from": ["animations/lib.glb"]` binds the clips of a shared animation library
  to the mesh's nodes by bone name at cook, so one library serves every character with the same skeleton without
  merging it into each glTF; the library is a dependency, a clip of the mesh wins a name clash, bones the mesh lacks
  are skipped with a count, and a library that matches no bone is an error. Kit3D now says once, when a scene has
  MeshRef entities and draws none, how many are hidden, have no mesh set, have no Transform, are culled or whose mesh
  is not loaded. (M-WORKFLOW 8, #409)
- Sample (M-WORLDEDGE): `09_openworld` has four invisible walls on the map edge. Record: `docs/milestones/M-WORLDEDGE.md`.
- Kit (M-WRECKFIRE): `FireOn::Died`; `ParticleBurst` drives a `ParticleEmitter3D` (`keep_emitting` for lasting smoke); `SfxTrigger` plays at the entity with `AudioSpatial`. Sample: every `09_openworld` car burns, smokes, sounds and shakes the camera when it dies. Record: `docs/milestones/M-WRECKFIRE.md`.

## 0.9.0 (2026-10-13)

The first version bump since M0 (0.0.1, 2026-10-07). Everything the ROADMAP lists up to the v1.0 tier is built;
the v1.0 gate's human-only checks (non-programmer double-click test, 2-hour editor session) are still open, and
1.0.0 waits on them.

- MVP (M0–M4): ECS and determinism harness, asset cook and hot reload, the 2D stack, the 3D gate, shipping.
- v0.5 (M5a–M7): the 3D renderer, 3D physics, play-in-editor, Ember Step and Ashen Court.
- v1.0 (M8–M9): runtime UI, project template and generator, packaging v2, editor maturity, Kindle (UC-D).
- Off-tier: editor MCP server (M4.5), macOS/Metal, iOS/Android (SDL GPU backend), skinned animation,
  networking, visual-novel kit, 3D kit, scene streaming, data mods.
- Versioning: `scripts/bump_version.py` sets the version everywhere, `local_ci.sh`'s walls stage checks the
  copies agree, and this changelog starts here (docs/VERSIONING.md).
