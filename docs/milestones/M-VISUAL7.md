# M-VISUAL7: open-world lots, plots and trees (milestone record)

Added 2026-11-28, owner: the M-VISUAL routine 2 thread, from a fresh look at the day frame `notes/audit-day-2.png` (150 frames of `scenes/city.mcscene` on llvmpipe, after M-VISUAL4..6) and the earlier audit `assessments/acik-dunya-gorsel-denetimi-2026-11-26.md`, whose six items are all done (M-VISUAL4). No side-by-side with another game was made. Each step is measured on a fresh frame before and after, and a step that leaves the frame unchanged is recorded as tried, not shipped. Content-only steps first; render-core work waits for review.

| # | Step | State |
|---|---|---|
| 1 | Building lots meet the sidewalk as bare lawn: the buildings stand straight on grass with no forecourt, path or edging. Add a paved forecourt strip along each building front and a short path to the sidewalk (thin `paving` slabs) | | tried 2026-11-28, not shipped as written: a lot is about 78 m wide and its building fills nearly all of it (building up to lot width minus 8 m), so a paved apron slab (8 m steps, 13 meshes) covers the whole lot and turns the park-like lawn into a grey plaza; a forecourt needs a thin ring (four strips) or a front-only strip, which needs the building's front side first |
| 2 | Lot edges have no hedge, fence or wall against the sidewalk, so the lawn runs into the paving. A low hedge or fence row along the lot edge, built from the existing `bush` prop or a thin slab | | tried 2026-11-28, not shipped: a 1 m tall green-tinted `grass` slab hedge on all four sides of every block (64 slabs, 4 meshes, `notes/hedge-after.png`) reads as a slightly different strip of lawn with a dark side in the day frame, not as a hedge; it needs a real hedge texture or the `bush` prop in a row (many instances) to show  Done 2026-11-30 as bushes, not slabs: one `Foliage3D` per block side scatters the `bush` model (scale 0.55..0.8, about one per 1.1 m, culled past 70 m, no collider) 0.8 m inside the lot edge, so the lawn edge reads as a hedge row (`notes/hedge2-after.png`; 64 new `Hedge` entities, no new mesh) |
| 3 | Street trees share one trunk colour and one leaf mass (M-VISUAL4 6 varied the tone only). Vary the trunk and crown scale per tree | done 2026-11-28: street trees get their own tall/narrow or low/wide proportion (0.85..1.15 by a position hash, `tree_shape`) and about one oak in eight an early yellow-orange crown tone, both from position hashes so the layout does not move (`notes/trees-after.png`; content only) |
| 4 | Shopfront glass with a room behind each pane: needs a non-square interior cell grid in `MCE_GLSL_INTERIOR` and a new material parameter (see M-VISUAL6 step 1); render core, review before merge, deferred | deferred |

## M-VISUAL8 (continuation, 2026-11-30)

Fresh day frame `notes/audit-day-3.png` after #1387. Content-only steps; record and merge as for M-VISUAL7.

| # | Step | State |
|---|---|---|
| 1 | Building lots are bare dark lawn (only the park lawns had grass tufts). Strip of the park tuft mesh, half the park density, 3..13 m inside each block edge behind the hedge | done 2026-11-30 (`lot_grass`, 256 `Lot` strips; `notes/lotgrass-after.png`; no new mesh) |
| 2 | Lot lawn is one green. Sparse dry-yellow tufts (the same tuft mesh, tint 1.5/1.25/0.45, 0.08 per m2) among the lot grass | tried 2026-12-01, not shipped: at that density and the day exposure the yellow tufts are not told apart from the green ones in the frame (`notes/drygrass-after.png`); it needs a flower or dry-grass mesh of its own (new golden row), or a lawn material with a colour map |
| 3 | Wildflowers: the same tuft mesh in the white and yellow paint materials (not the green grass material, which tinted the dry tufts away), 0.05 per m2 over the lot strips | done 2026-12-01 (`notes/flowers-after.png`; 512 new `flowers` entities, no new mesh) |
| 4 | Hedge reads jagged and dark up close (the `bush` model is alpha-masked leaf cards from Blender, which this container does not have, so a new smoother mesh is not possible here) | done 2026-12-01 as parameters: scale 0.4..0.55, one bush per 0.55 m, tint 1.7/2.3/1.3 (`notes/hedge4-after.png`); a new hedge mesh waits for Blender (Mac) |
