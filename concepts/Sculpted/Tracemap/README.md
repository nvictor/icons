# Tracemap

Reconstruct the standalone Sculpted Purple Treemap Trace.png. Keep its native framing, tile overlaps, lavender wave, three nodes and lighting. Infer hidden joins only. Check registered geometry, material, seven sizes and four-map optical fit. Deliver editable SVG, brief and review ZIP for independent review. Stop before adoption.

## Registration

Original bytes verified by cmp. SHA-256 `1c13b1d1263e1cca4dcc55d294e5a72d527743b5e23b52484e4157efa66ec787`. RGBA 1254 × 1254, origin upper left, right and down positive. No transformation. Nonzero bounds [0,1,1226,1254) include specks. Half-alpha [86,87,1166,1170) gives 86% coverage along both axes, center (626,628.5), margins left/top/right/bottom 86/87/88/84. The pale crest pulls attention slightly right and up.

| y | Half-alpha x span |
|---|---|
|90|332–920|
|150|190–1062|
|250|115–1134|
|400|87–1165|
|900|90–1161|
|1050|148–1104|
|1165|328–911|

Vertical spans at x=100, 200, 350, 800 and 1100 are 294–953, 142–1108, 89–1168, 87–1169 and 191–1055. Preserve the almost straight sides and 11–14 px channels. First match the unequal trace exits, the valley around (383,766), rise through x=530 (y=538–657), fall through x=810 (555–693) and three nodes centered at (275,731), (668,459) and (969,757). The housing receives the tiles. The bright stepped field overlaps the short header and lower stem. The trace shades the mosaic and the nodes shade both. The covered field step, tile joins under the trace and bends beneath the nodes are inferred.

At x=380 the upper-left face goes from #c97dfb at y=109 through #8b3ad7 at 200 to #6e27c0 at 400. The trace rolls from #dd94fc at 750 to #b45bf7 at 780, with #030019 at 800 recovering to #1f0b47 by 820. At x=668 the crest goes from #fbe0fc at 400 to #d491f7 at 500. Its shadow goes from #310b62 at 550 to #7023bc at 650. Key light from upper left, with lavender return below.

## Construction and verification

Edit the named contours in icon.svg. Each tile reuses one path for its contact, face and clipped bevel. The trace uses a continuous closed outline with unequal widths and extends beyond the shell clip. Its displaced fills describe the highlight and shadow roll. Each span has independent radial light, lower reflection and cast shadow. No tracing, bitmap layers, fonts or filters.

Run from the icons checkout with macOS, Swift, Python 3, Pillow and jsonschema. Rebuilding requires scripts/render.swift, the three sibling Sculpted masters and the adjacent skills checkout for schema validation. The ZIP includes static proofs for independent review.

```sh
cd ~/Developer/icons
study=concepts/Sculpted/Tracemap
python3 -c 'import json,jsonschema,sys;jsonschema.validate(*[json.load(open(p)) for p in sys.argv[1:]])' "$study/icon.json" ../skills/macos-icon-creator/schema/icon-brief.schema.json
python3 "$study/review.py"
unzip -t build/Sculpted/Tracemap/Tracemap-review.zip
```

Tested with AppKit NSImage on macOS 27.3 (26C62), Swift 6.4.4 and Pillow 13.0.0. The helper adapts a local copy of the renderer in build, checks the original checksum, SVG IDs, references, canvas and alpha, then verifies each ZIP member against disk. The brief passed the skill schema.

- comparison.png pairs the original and selected render at 512 px. sizes.png compares all paths at 16 through 256 on white and charcoal.
- details.png magnifies five registered 160 × 134 crops twice. delta.png takes the greater per-channel absolute difference over black and white at 1254 px, amplified fivefold.
- family.png compares the four Sculpted masters at identical scale with measured bounds, simulated Dock rows, grayscale and silhouettes.

## Findings

Inspected 16, 32, 64, 128, 256, 512 and 1024 px across direct, native 1254 and fresh 2508 AppKit renders. The direct output shows stippling along bevels and trace highlights. Some persists at 1024 from the native pass. Prefer the 2508 vector pass with one alpha-aware Lanczos reduction per target. Its 1254 proof matches the reference half-alpha box. At 16 and 32 the faint resampling fringe reaches the canvas edge while the solid contour stays inset.

The skill's flat comparison exposed a tile corner at the rise. Moving the join behind the trace fixed it. Cross sections showed a false second ridge from displaced strokes. Clipped fills made the roll continuous. The two exits meet the shell cleanly. Remaining differences include smoother faces without the original grain, more uniform bevels, stronger local shadows on the trace beside the nodes, and small shifts in the slopes and lower corners. The original stray alpha noise is omitted.

At 16 the crest and side nodes survive while some seams merge. At 32 the line reads continuously. At 64 and 128 the four subjects separate even in grayscale. The upper-left light and recessed channels hold the group together. At 128 the half-alpha footprints are Tracemap 110 × 110, Alertmap 105 × 108, Clustermap 109 × 111 and Logmap 103 × 104. Tracemap looks close to Clustermap and larger than Logmap, though its thin foreground carries less mass than the cube. Retain the approved framing for review. Other renderers, compiled assets, Icon Composer and installed Dock appearances remain unverified.
