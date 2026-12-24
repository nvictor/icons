# Alertmap • Sculpted

Concept for review. The supplied 1254 × 1254 transparent PNG is the authority. Coordinates below are in its original canvas, measured from the top left.

## Observations before construction

The substantial outline spans roughly (109,95) to (1140,1160). The top flattens near x=400. The sides straighten around y=380. The lower corners turn inward around y=890. The visible plate is slightly taller than wide and centered left of the canvas. The lime tile starts farther in than the left column below it. The three corner wedges and lime shoulder follow the case with different radii.

| Tile | Left, top | Width × height |
|---|---|---|
| Lime shoulder | 181,122 | 388 × 279 |
| Teal header | 584,122 | 310 × 141 |
| Jade corner | 906,130 | 167 × 132 |
| Emerald field | 696,278 | 385 × 336 |
| Grass column | 142,417 | 152 × 280 |
| Leaf behind dome | 309,417 | ~250 × 280 |
| Teal foot | 139,715 | 112 × 243 |
| Shaded inset | 263,715 | ~166 × 243 |
| Pine behind skirt | ~445,630 | ~558 × 328 |
| Turquoise rail | 1017,630 | 91 × 329 |
| Lower left | 169,971 | 260 × 159 |
| Lower center | 445,971 | 474 × 159 |
| Lower right | 935,971 | 152 × 147 |

Edges concealed by the bell are inferred. The lower center appears continuous upward behind the clapper. Dark gaps are typically 15–17 px. The plate rim catches a diffuse green glint above the recessed seams. Tile crowns rise into a soft bright roll then fall sharply into shadow below. At x=400 the lime runs from #90d45e at y=130 through #4c9e2b at 250 to #246010 at 395. At x=190 the lower teal falls from #125d45 to #053d33.

The key comes from above left. The 130 px cap peaks at (626,275), with a pale spot near (595,302). It sits behind a dome crest at (625,361). The dome opens from x=465–779 at y=420 to 399–843 at 530. A narrow oblique peach reflection rides the left shoulder over a broader blush. The near-vertical body at x=383–858 at y=620 bends outward below y=700. Diffuse coral turns crimson on the right before a thin warm return at the silhouette.

The lip reaches x=292–950 near y=847. Its bright ridge fades toward the right. At x=620 the face rolls from #fc746f at y=843 to #e8322c at 865 and #850700 at 892. A shallow arch in the underside overlaps a rounded clapper spanning x=512–731 down to y=1020. Contact red rapidly recovers to #fb5148 at y=960. The bell casts a broad low shadow across the tiles with a much tighter dark band under the flare and a separate halo beneath the clapper.

## Editing

The SVG is the master. Its 19 named outlines, 43 groups and 114 gradients are self-contained. The supplied image is stored separately for review. No bitmap tracing, embedded images, external resources or SVG filters are involved.

- Edit a tile outline in `defs` once. Its face, bevel clip and shadow reuse the same geometry. Adjust its named face, falloff, side, heel, sky and bevel gradients independently. Gradient coordinates are in canvas units.
- The back-to-front order is foundation, treemap, cast shadows, upper cap, pendant, bell, surface grain. The clapper is the pendant. The bell uses a continuous `mantle` contour to avoid hairlines between adjoining surfaces. Move its outer nodes to change the silhouette. Keep the `dome` and `flare` shading clips aligned with it. The body, dome, reflected light and flared lip have separate paint groups.
- The narrow specular ellipse and broader peach reflection share a slant. Change them together to move the key light. The ridge and the displaced undercut describe the lip’s curved cross section. The red shadow on the clapper is independent of the green-black shadow behind it.
- Hide `surface-grain` to inspect smooth shading. The repeated `satin` group contains generated short vector strokes and faint circular marks independent of the source pixels. The texture approximates the irregular original.

## Reproduce the review

Run from the icons repository root on macOS with Swift, AppKit, Python 3 and Pillow. The collection views read the repository's existing AppKit proofs in `build/<App>/icon`. On a clean checkout generate those first with `scripts/review.py` as described in the repository README.

```sh
PY="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"
"$PY" concepts/Sculpted/Alertmap/review.py
```

[Generated review](../../../build/Sculpted/Alertmap/) stays in the ignored build tree. The helper adapts the repository renderer in that tree to add a 1254 px pass and isolate the concept. The original renderer and approved proofs are untouched.

- [Quick comparison](../../../build/Sculpted/Alertmap/comparison.png) reduces both 1254 px images to 512 px with Lanczos. [White](../../../build/Sculpted/Alertmap/light.png) and [charcoal](../../../build/Sculpted/Alertmap/dark.png) preserve the original resolution. All pairs put the reference on the left.
- [Detail sheet](../../../build/Sculpted/Alertmap/details.png) and 2× crops of the [dome](../../../build/Sculpted/Alertmap/dome.png), [lip](../../../build/Sculpted/Alertmap/lip.png), [clapper](../../../build/Sculpted/Alertmap/clapper.png), [tiles](../../../build/Sculpted/Alertmap/tiles.png) and [seams](../../../build/Sculpted/Alertmap/seams.png) use matched regions.
- [Difference](../../../build/Sculpted/Alertmap/difference.png) shows the larger absolute RGB difference per channel after compositing on white and black, amplified 5× and clamped. Black means agreement. It includes edge coverage and avoids counting invisible RGB data.
- [Direct renders](../../../build/Sculpted/Alertmap/renders/) cover 16, 32, 64, 128, 256, 512, 1024 and 1254 px. [Collection](../../../build/Sculpted/Alertmap/collection.png), [grayscale](../../../build/Sculpted/Alertmap/collection-gray.png) and [simulated Dock](../../../build/Sculpted/Alertmap/dock.png) put Sculpted second, immediately after approved Alertmap.

## Findings

I inspected the seven requested direct sizes, the matched 1254 px render through paired views, detail crops and differences, the small light and dark strips, and the collection views. At 16 px the bell reads first but the darkest seams merge. The cap separates more clearly at 32 px. At 64 and 128 px the lip and clapper read as separate volumes. Alongside the collection this icon has a darker base and a larger, more prominent bell. The grayscale view preserves that distinction.

The first pass buried the lower tiles in black. Reducing the broad shadow and adding a separate contact band preserved depth. Cross sections through the dome guided small contour changes. The lip needed a wider radial undercut to remove a straight band. Fine grain reduced the polished appearance. Mean absolute error per channel across the full canvas fell from approximately 5.53 to 3.35 on white and 4.88 to 3.17 on black, in 8-bit levels. Transparent margins lower these averages. They do not measure perceived similarity.

The strongest residuals follow the outer contour, corner tiles, bevel transitions and reflected light along the lip and clapper. The reference has softer edge coverage, more irregular texture and a less uniform ridge. AppKit retained the clip paths, transformed gradients and layered strokes. Magnification reveals some stepping in the rim and bevels. No missing effects were apparent. Other SVG engines, Icon Composer, compiled catalogs and installed app appearances remain unverified.

## Skill assessment

The current macos-icon-creator skill covers source authority, review isolation, native inspection and size checks well. It gives insufficient construction guidance for matching a sculpted surface from a single proof. Suggested additions for a future revision follow.

1. Record silhouette landmarks, visible tile extents and occluded assumptions before drawing. Sample small neighborhoods along both axes through the highlights and shadows. Keep the original canvas registration.
2. Separate diffuse color, broad reflection, narrow specular light, edge return and undercut. Measure the width and location of each transition. A thin bright stripe alone makes the lip look flat.
3. Separate short contact occlusion from the wide cast shadow. Tune their opacity on the darkest visible tile. Check how repeated translucent strokes accumulate in the destination renderer.
4. Share contour paths across fill, clipping and shadows. Try offset, graduated strokes and elliptical gradients when filter support is uncertain. Check a full-size native crop for banding before adding grain.
5. Compare source-sized renders on black and white, inspect amplified differences and revisit actual sizes. A texture can improve appearance while increasing pixel error. Keep the visual judgment and the numerical result separate.

No skill files or approved sources were changed.
