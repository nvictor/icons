# Hues · Music study 1

Reconstruct the approved Music-v2/Hues.png in editable SVG. Keep the original framing, colors, relief and subject. Only hidden geometry and the way light is modeled are inferred. Independent review is pending.

## Registration

Original and reference.png SHA-256 `edbc0a57cb15235b92f7338f4d0cd8d944c5e3d6e50a747fcbecf3cdc2501586`. RGBA 1254 × 1254, origin upper left, positive right and down. No scaling or translation. Nonzero alpha (0, 0, 1248, 1254) includes isolated noise. Half-alpha bounds [64,76,1184,1191) cover 89.3% × 88.9% with center (624.0,633.5). Margins in left/top/right/bottom order are 64/76/70/63. The SVG follows the connected body.

| Coordinate | Row span, inclusive | Column span, inclusive |
|---|---|---|
| 125 | 208-1043 | 206-1051 |
| 150 | 175-1076 | 174-1083 |
| 200 | 129-1120 | 130-1129 |
| 250 | 101-1149 | 103-1158 |
| 300 | 82-1167 | 86-1176 |
| 350 | 70-1178 | 78-1186 |
| 400 | 65-1183 | 76-1190 |
| 625 | 64-1183 | 76-1190 |
| 900 | 68-1178 | 78-1185 |
| 970 | 85-1161 | 91-1167 |
| 1050 | 125-1121 | 130-1124 |
| 1100 | 166-1078 | 175-1076 |

## Construction and review

The three luminous swatches and silver pivot supersede the earlier note concept. The side pieces run behind the front swatch from shoulders around (284,337) and (965,336). I inferred the covered ends below the two crossings near (470,500) and (775,500). The front widens to x=460–789 near y=298 and tapers toward (619,1094). The pivot spans roughly x=581–657 at y=1007. The tiny wedges above the overlaps remain open.

At x=620 the center changes from #fcfb62 at y=240 through #7df56a at 600 to #05d7cd at 960. A continuous front face hides the rear contours. Colored light on the case and a separate shadow across the wings keep that overlap readable. Restricting the shadow near the top removed a dark outline around the yellow crown.

The glow distribution differs, particularly above the side swatches. The overlap shadows are softer and the radial metal reflections more regular. At 16 px the pivot reduces to a dot. At 32 px the fan and center blade carry recognition. The fan remains legible in grayscale and occupies more area than the other two Music icons. Its upright center distinguishes it from Mermaido’s split tail. Direct 256 px shows slight stippling near the top glow. Both reductions smooth it. The 2508 pass keeps the thin pivot rim clean at 1024 px.

## Reproduce

From the icons checkout on macOS with Swift, Python 3, Pillow, jsonschema and adjacent skills checkout, run

```sh
python3 concepts/Sculpted/Hues/review.py
```

The helper checks the reference hash, SVG IDs, local paints, clips, required layers, viewBox, bitmap exclusion and current brief schema. It adapts scripts/render.swift inside build/Sculpted/Hues/. I also validated the brief with Draft 2020-12. The SVG revision has SHA-256 `31caaf16e95e3e9f2610d450379a71dcda1f152f9bf71b4a39b75acb2a6d5338`.

Inspected AppKit NSImage on macOS 27.3 (26C62), Swift 6.4.4, device RGB and Pillow 13.0.0. Direct files are `renders/<size>.png`. Two independent vector renders at 1254 and 2508 feed `from-1254/<size>.png` and `from-2508/<size>.png`. **Recommend AppKit at 2508 × 2508, then one alpha-aware Lanczos reduction per target.** No chained resizes. Rows below give inspected half-alpha margins in pixels.

| Size | Direct | From 1254 | From 2508 |
|---|---|---|---|
| 16 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 |
| 32 | 1/2/2/1 | 2/2/2/2 | 2/2/2/2 |
| 64 | 3/4/3/3 | 3/4/4/3 | 3/4/4/3 |
| 128 | 6/8/7/6 | 7/8/7/6 | 7/8/7/6 |
| 256 | 13/15/14/13 | 13/16/14/13 | 13/16/14/13 |
| 512 | 26/31/28/26 | 26/31/29/26 | 26/31/29/26 |
| 1024 | 52/62/57/51 | 52/62/57/51 | 52/62/57/51 |
| 1254 | 64/76/70/63 | 64/76/70/63 | 64/76/70/63 |

Compared registered compositions, native small strips, 1024 crops, light and dark backdrops and 5× absolute RGB differences using the per-channel maximum over white and black. The shared grayscale and simulated Dock sheets retain native proportions. No exposed joins, hollow shadow bands or clipped solid contours seen. At 16 px the outside row or column reaches 58/255 even in direct output due to the narrow native margin. At 32 px the direct edge is clear and reductions reach 4/255. Fine ringing differs from a cut contour.

The ZIP contains static proofs. Other SVG engines, compiled catalogs, ICNS, Icon Composer appearances, installed Finder and actual Dock rendering remain untested. No export transform or promotion.
