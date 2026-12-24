# Dashi · Instruments study 1

Reconstruct Victor’s approved Instruments/Dashi.png. Independent review pending. The editable master preserves the original frame and omits isolated faint specks. Only covered geometry and material modeling are inferred.

## Registration

The original and reference.png match byte for byte. SHA-256 `e48e3a34ee0d08a37bf9eb4628562a72f63ed0367a7e92bd8c1a0189a4164905`. RGBA 1254 × 1254, origin upper left, x right and y down. Nonzero alpha bounds (0, 0, 1230, 1254) include noise. Half-alpha bounds [88,97,1157,1166) span 1069 × 1069 px (85.2% × 85.2%), centered at (622.5,631.5). Margins left/top/right/bottom are 88/97/97/88.

| Coordinate | Row span inclusive | Column span inclusive |
|---|---|---|
| 125 | 242-1007 | 237-1021 |
| 150 | 200-1047 | 198-1060 |
| 200 | 149-1096 | 150-1110 |
| 250 | 119-1126 | 122-1140 |
| 300 | 101-1143 | 106-1156 |
| 350 | 92-1152 | 100-1163 |
| 400 | 89-1155 | 98-1165 |
| 625 | 88-1156 | 97-1165 |
| 900 | 91-1152 | 99-1162 |
| 970 | 104-1139 | 111-1149 |
| 1050 | 143-1102 | 152-1105 |
| 1100 | 188-1057 | 205-1053 |

## Construction and findings

The eight separate bands start at the left foot near (174,804), cross a 6 px center seam at x=624–630 and return to the right foot near (1058,806). At x=612 the top rolls from #1ee8fc at y=280 to #06c9fc at 400, then #012045 in shadow at 440. I inferred the shared shadow under the arc and extended the pointer behind the hub. Its tip reaches (918,454). The silver face centers near (617,730) over a slightly offset bevel. Angular reflections and fine concentric strokes model the brushing.

The reflection pattern is more regular and the dark lower hub rim is stronger. The needle casts a wider shadow across the blue segment. The center ridge is softer. At 16 px some seams merge, while the open bottom and diagonal pointer still separate the gauge from Toraku’s closed circle in grayscale. The hub has more visible fine spokes in direct 512 and 1024 crops. The 2508 reduction smooths them and keeps the segment gaps at 64 px. Keep the arc highlight independent of the seam bevel to avoid a continuous bright inner stripe.

At 128 px the half-alpha footprints are Dashi 109 × 109, Toraku 104 × 107 and Framed 111 × 113. Toraku reads smaller and Framed larger. Defer normalization to the full collection pass. No master transforms.

## Reproduce

From the icons checkout on macOS with Swift, Python 3, Pillow, jsonschema and the adjacent skills checkout, run

```sh
python3 concepts/Sculpted/Dashi/review.py
```

SVG SHA-256 `a971757c6aaf3ddc6c5961cd4269771b9e7a8ed1773f985668dabd6280139a21`. The helper checks the reference hash, viewBox, layer IDs, local links, bitmap exclusion and current icon-brief schema. It adapts scripts/render.swift in build/Sculpted/Dashi/. Tested with AppKit NSImage device RGB on macOS 27.3 (26C62), Swift 6.4.4 and Pillow 11.3.0.

Compared direct `renders/<size>.png` with `from-1254/<size>.png` and `from-2508/<size>.png` from fresh SVG renders. **Recommend AppKit 2508 × 2508 and one alpha-aware Lanczos reduction per target.** No enlargement or chained reductions. Half-alpha margins below follow the same order as above. Edge maxima are alpha out of 255 for the three paths.

| Pixels | Direct | From 1254 | From 2508 | Edge maxima |
|---|---|---|---|---|
| 16 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 | 0 / 2 / 2 |
| 32 | 2/2/2/2 | 2/2/2/2 | 2/2/2/2 | 0 / 5 / 5 |
| 64 | 4/5/5/4 | 4/5/5/4 | 4/5/5/4 | 0 / 0 / 0 |
| 128 | 9/10/10/9 | 9/10/10/9 | 9/10/10/9 | 0 / 0 / 0 |
| 256 | 18/20/20/18 | 18/20/20/18 | 18/20/20/18 | 0 / 0 / 0 |
| 512 | 36/39/39/36 | 36/40/40/36 | 36/40/40/36 | 0 / 0 / 0 |
| 1024 | 72/79/79/72 | 72/79/79/72 | 72/79/79/72 | 0 / 0 / 0 |
| 1254 | 88/97/97/88 | 88/97/97/88 | 88/97/97/88 | 0 / 0 / 0 |

Inspected matched compositions, actual small sizes, larger render comparisons and native detail crops, including doubled 1024 details. Compared light and dark grounds, 5× absolute RGB differences over white and black, grayscale and simulated Dock neighbors. Small edge values reflect pixel coverage or Lanczos fringes. Solid contours remain inset. No open joins, detached shadow bands or conspicuous stippling in the recommended proofs. Fine source texture differs.

Only static proofs are packaged. Other engines, asset catalogs, ICNS, Icon Composer appearances, Finder and the installed Dock remain unverified. No promotion.
