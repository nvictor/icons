# Bars · Music study 1

Reconstruct the approved Music-v2/Bars.png in editable SVG. Keep the original framing, colors, relief and subject. Only hidden geometry and the way light is modeled are inferred. Independent review is pending.

## Registration

Original and reference.png SHA-256 `dea40c63435acb29e325abd082e2add3e5ebc60d0facf8d8058c4c3d7e95f75c`. RGBA 1254 × 1254, origin upper left, positive right and down. No scaling or translation. Nonzero alpha (0, 1, 1230, 1254) includes isolated noise. Half-alpha bounds [104,113,1145,1144) cover 83.0% × 82.2% with center (624.5,628.5). Margins in left/top/right/bottom order are 104/113/109/110. The SVG follows the connected body.

| Coordinate | Row span, inclusive | Column span, inclusive |
|---|---|---|
| 125 | 276-976 | 269-986 |
| 150 | 224-1027 | 222-1034 |
| 200 | 167-1083 | 167-1090 |
| 250 | 134-1115 | 135-1122 |
| 300 | 115-1133 | 119-1138 |
| 350 | 106-1142 | 113-1143 |
| 400 | 104-1143 | 113-1143 |
| 625 | 104-1144 | 113-1142 |
| 900 | 106-1142 | 113-1142 |
| 970 | 119-1128 | 123-1132 |
| 1050 | 161-1086 | 167-1088 |
| 1100 | 213-1034 | 223-1030 |

## Construction and review

Preserve the common baseline at y=949. Blue, green, yellow and pink start at (229,681), (421,555), (625,417) and (831,280). Widths are 173, 182, 184 and 184. The 19, 22 and 22 px gaps and roughly 50 px corner radii define the staircase. The housing continues under all four opaque bars. I inferred the hidden contact footprints beneath their lower lips.

The yellow face at x=710 changes from #fde634 at y=440 to #fda002 at 920 and the shadow below is #090910 at 960. I separated cast shadows from the four faces and faded the curved upper glints locally to keep them from ending abruptly.

The crowns are smoother, the blue foot is less saturated and the dark lower lips are more regular. Direct renders thin the bright curved ridges at small sizes. Both reductions hold the baseline and the 2508 pass keeps the crown transitions smooth. The vertical staircase differs from Logmap’s horizontal lines and the Hues fan in grayscale.

### Recognition concern

At both 16 and 32 px the ascending bars strongly suggest a generic chart. At 16 px the channels are subpixel and color carries separation. At 32 px the stepped silhouette is stronger. Neither size identifies music unambiguously. This reading also applies to the approved reference. No visual cue was added.

## Reproduce

From the icons checkout on macOS with Swift, Python 3, Pillow, jsonschema and adjacent skills checkout, run

```sh
python3 concepts/Sculpted/Bars/review.py
```

The helper checks the reference hash, SVG IDs, local paints, clips, required layers, viewBox, bitmap exclusion and current brief schema. It adapts scripts/render.swift inside build/Sculpted/Bars/. I also validated the brief with Draft 2020-12. The SVG revision has SHA-256 `1c3bd8f47df2fe07810b6dd45a5a627c6295689ea0e101b055c914cff12a0c1c`.

Inspected AppKit NSImage on macOS 27.3 (26C62), Swift 6.4.4, device RGB and Pillow 13.0.0. Direct files are `renders/<size>.png`. Two independent vector renders at 1254 and 2508 feed `from-1254/<size>.png` and `from-2508/<size>.png`. **Recommend AppKit at 2508 × 2508, then one alpha-aware Lanczos reduction per target.** No chained resizes. Rows below give inspected half-alpha margins in pixels.

| Size | Direct | From 1254 | From 2508 |
|---|---|---|---|
| 16 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 |
| 32 | 2/3/3/3 | 3/3/3/3 | 3/3/3/3 |
| 64 | 5/6/5/5 | 5/6/6/6 | 5/6/6/6 |
| 128 | 10/11/11/11 | 11/12/11/11 | 11/12/11/11 |
| 256 | 21/23/22/22 | 21/23/22/22 | 21/23/22/22 |
| 512 | 42/46/44/45 | 42/46/45/45 | 42/46/45/45 |
| 1024 | 85/92/89/90 | 85/92/89/90 | 85/92/89/90 |
| 1254 | 104/113/109/110 | 104/113/109/110 | 104/113/109/110 |

Compared registered compositions, native small strips, 1024 crops, light and dark backdrops and 5× absolute RGB differences using the per-channel maximum over white and black. The shared grayscale and simulated Dock sheets retain native proportions. No exposed joins, hollow shadow bands or clipped solid contours seen. The 16 and 32 px reductions reach only 2 and 4/255 on the boundary. Direct edges are clear. Fine ringing differs from a cut contour.

The ZIP contains static proofs. Other SVG engines, compiled catalogs, ICNS, Icon Composer appearances, installed Finder and actual Dock rendering remain untested. No export transform or promotion.
