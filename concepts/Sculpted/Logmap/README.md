# Logmap • Sculpted

Reconstruct for concept review only. Victor’s Lime Logs on Emerald Mosaic.png governs the entire design. Preserve framing, palette, geometry and relief. Infer only covered joins. Deliver an editable SVG, brief, reproducible proofs and review ZIP. Victor decides on revisions or acceptance before any promotion.

## Registration and observations

`reference.png` is the original 1254 × 1254 RGBA file, SHA-256 `8e0669d638c83b7cb18f50e702da4818026b9485020cf595f2ea53924c862bef`. Coordinates increase right and down from the top left. Alpha above zero spans [0,0,1253,1254) including isolated noise. Half coverage spans [118,122,1131,1135), 81% of each axis, centered at (624.5,628.5). Margins clockwise from top are 122,123,119,118. The bright shoulder weights the upper left. No fitting or translation.

| y | Half-alpha x interval |
|---|---|
|124|340–910|
|180|209–1041|
|270|143–1107|
|400 and 850|118–1131|
|980|141–1108|
|1080|216–1032|
|1130|328–920|

The first landmarks are the common x=248 starts, staggered ends at 1006, 847 and 698, and clear gaps of 58 and 61. Vertical extents are 403–533, 591–713 and 774–894. Next are the bright shoulder at (282,142), the step near (620,312) and the curved corner pieces. Channels are about 9–13 px. The dark central field continues under the logs. Its joins to the stepped header, right shoulder and lower stem are inferred. Each log shades the field and neighboring raised tiles below it.

At x=320 the shoulder crests near y=151 (#b3f5a8), falls to #39be39 at 250 and #0c6c08 at 307. The upper log catches #f4fcc5 at 414, rolls through #b2f854 at 465 to #4bb111 at 528 and returns to #53be13 at 531. At x=900 the same face reaches #85eb41 at 465. A tight dark contact (#010b02 at 320,535) recovers to #022a12 by y=580. Light comes from above left.

## Editing and review

Edit the named contours in `icon.svg`. The shell clips the mosaic. The basin, nine raised pieces and three log entries share their respective paths across paint, shadow and clipping. The top entry has a slightly fuller upper arc. When changing a length, adjust its inset ridge and reflection gradients as well. The long and short shadow strokes sit behind each log, above the receiving tiles. The bottom return and top reflection are separate from the diffuse face. No bitmaps, tracing, fonts or filters are used.

Run from the icons checkout on macOS with Swift, Pillow and jsonschema. The ZIP contains the study and static proofs. Regeneration also uses the checkout's scripts/render.swift and the Alertmap, Clustermap and Mermaido Sculpted masters. The schema command assumes the adjacent skills checkout.

```sh
cd ~/Developer/icons
study=concepts/Sculpted/Logmap
python3 -c 'from jsonschema import validate; import json, sys; validate(*[json.load(open(f)) for f in sys.argv[1:]])' "$study/icon.json" ../skills/macos-icon-creator/schema/icon-brief.schema.json
python3 "$study/review.py"
unzip -t build/Sculpted/Logmap/Logmap-review.zip
```

Tested on macOS 27.3 build 26C62 with AppKit NSImage, Swift 6.4.4 and Pillow 13.0.0. The helper copies the renderer into the isolated build folder and adds two native vector passes. It checks XML references, IDs, canvas, reference checksum, alpha, dimensions and archive bytes. Review sheets use the original coordinates throughout.

- **comparison.png** pairs the reference with the recommended reconstruction at 512 px.
- **sizes.png** shows actual sizes on white and charcoal. **details.png** enlarges registered crops twice with nearest-neighbor sampling.
- **delta.png** takes the greater absolute RGB channel difference over black and white at 1254, then multiplies by five and clamps. Black indicates agreement.
- **family.png** places Logmap beside Alertmap, Clustermap and Mermaido, with simulated Dock rows, grayscale and silhouettes.

## Findings

Compared direct AppKit, original-canvas and double-canvas paths at 16, 32, 64, 128, 256, 512 and 1024 px, plus native framing at 1254. Prefer a fresh 2508 × 2508 vector render followed by one independent alpha-aware Lanczos reduction per target. Direct rendering shows stippled edges on the header and contacts. At larger sizes the 1254 pass retains some of that pattern. The larger pass smooths it while preserving the upper glints and narrow returns.

At 16 px the three lengths read before the tiles and some seams disappear. At 32 px the bright header separates clearly. At 64 and 128 px the lime steps remain distinct from Alertmap's bell even in grayscale. Logmap has a slightly smaller footprint. Larger views show more regular ridges and smoother tile faces than the reference. The largest visible differences follow curved tile edges, contact shading and reflections at the rounded ends. The source's irregular grain and stray alpha specks are omitted. The reduced reconstruction matches the source half-alpha box. Faint Lanczos fringes reach the boundary at 16 and 32 px while the solid edges remain inset.

The skill's cross sections and matched detail crops exposed an overly bright bevel on the dark tiles and a band below the lines. Reducing the bevel light and replacing offset filled shadow layers with graduated strokes softened those transitions. The comparison across render paths helped separate raster stippling from geometry. The simulated Dock is a composition check only. Other SVG engines, compiled assets, Icon Composer and installed appearances are unverified.
