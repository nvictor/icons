# Grooves · Music study 1

Reconstruct the approved Music-v2/Grooves.png in editable SVG. Keep the original framing, colors, relief and subject. Only hidden geometry and the way light is modeled are inferred. Independent review is pending.

## Registration

Original and reference.png SHA-256 `960874f06bea95458335d30c3ea6dfd58c459896a6567a6d707e7d1c6168e367`. RGBA 1254 × 1254, origin upper left, positive right and down. No scaling or translation. Nonzero alpha (0, 0, 1253, 1254) includes isolated noise. Half-alpha bounds [123,119,1126,1144) cover 80.0% × 81.7% with center (624.5,631.5). Margins in left/top/right/bottom order are 123/119/128/110. The SVG follows the connected body.

| Coordinate | Row span, inclusive | Column span, inclusive |
|---|---|---|
| 125 | 323-929 | 342-920 |
| 150 | 254-1000 | 259-1007 |
| 200 | 190-1060 | 190-1075 |
| 250 | 155-1094 | 152-1112 |
| 300 | 134-1115 | 131-1133 |
| 350 | 125-1124 | 121-1142 |
| 400 | 123-1125 | 119-1143 |
| 625 | 123-1125 | 119-1143 |
| 900 | 124-1124 | 121-1141 |
| 970 | 136-1113 | 137-1125 |
| 1050 | 178-1071 | 190-1074 |
| 1100 | 230-1018 | 260-1004 |

## Construction and review

The four pads take priority. Their left edges are at 252 and 639, with top edges at 428 and 729. Keep the 26–27 px vertical channel and 19 px row gap. Corner radii are about 77 above and 71 below. Above them sit the red lamp at (345,298), buttons at x=489 and 623, and dial at (884,297). The ivory pointer rises to the right. I inferred the circular seat under the lamp and the uninterrupted dial under the pointer.

At x=430 the upper lip is #fca5ac at y=440, the pad turns #f73f46 at 640 and the channel reaches #0e1211 at 720. I put the shadows behind all four pads after the neighboring edges darkened too much. Keep the contact shading separate from the reflected strip on each pad.

The lamp halo is wider, the pointer has a softer contact and the molded faces are smoother than the textured original. The reference has a finer, brighter ridge across the dial. At 16 px four pads still separate, but the buttons recede and the device can read as a grid. At 32 px the illuminated strip and pointer help identify a drum machine. The layout stays distinct from Alertmap’s irregular tiles in grayscale. Direct 16 px places more solid coverage on the upper left. Both reductions keep similar channels. The 2508 pass gives the small circular controls smoother edges.

## Reproduce

From the icons checkout on macOS with Swift, Python 3, Pillow, jsonschema and adjacent skills checkout, run

```sh
python3 concepts/Sculpted/Grooves/review.py
```

The helper checks the reference hash, SVG IDs, local paints, clips, required layers, viewBox, bitmap exclusion and current brief schema. It adapts scripts/render.swift inside build/Sculpted/Grooves/. I also validated the brief with Draft 2020-12. The SVG revision has SHA-256 `2df76b116c0b87e6a9f893a26fc342536c8c4fbf32fd10d7244d884d936e60b0`.

Inspected AppKit NSImage on macOS 27.3 (26C62), Swift 6.4.4, device RGB and Pillow 13.0.0. Direct files are `renders/<size>.png`. Two independent vector renders at 1254 and 2508 feed `from-1254/<size>.png` and `from-2508/<size>.png`. **Recommend AppKit at 2508 × 2508, then one alpha-aware Lanczos reduction per target.** No chained resizes. Rows below give inspected half-alpha margins in pixels.

| Size | Direct | From 1254 | From 2508 |
|---|---|---|---|
| 16 | 1/1/1/1 | 2/2/2/1 | 2/2/2/1 |
| 32 | 3/3/3/3 | 3/3/3/3 | 3/3/3/3 |
| 64 | 6/6/6/5 | 6/6/7/6 | 6/6/7/6 |
| 128 | 12/12/13/11 | 13/12/13/11 | 13/12/13/11 |
| 256 | 25/24/26/22 | 25/24/26/22 | 25/24/26/22 |
| 512 | 50/48/52/45 | 50/49/52/45 | 50/49/52/45 |
| 1024 | 100/97/104/90 | 100/97/105/90 | 100/97/105/90 |
| 1254 | 123/119/128/110 | 123/119/128/110 | 123/119/128/110 |

Compared registered compositions, native small strips, 1024 crops, light and dark backdrops and 5× absolute RGB differences using the per-channel maximum over white and black. The shared grayscale and simulated Dock sheets retain native proportions. No exposed joins, hollow shadow bands or clipped solid contours seen. Edge alpha peaks at 3/255 after reduction at 16 and 32 px. Direct edges are clear. Fine ringing differs from a cut contour.

The ZIP contains static proofs. Other SVG engines, compiled catalogs, ICNS, Icon Composer appearances, installed Finder and actual Dock rendering remain untested. No export transform or promotion.
