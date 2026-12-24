# Framed · Instruments study 1

Reconstruct Victor’s approved Instruments/Framed.png. Victor approved shadow alternative B after independent review. The editable master preserves the original frame and omits isolated faint specks. Only covered geometry and material modeling are inferred.

## Registration

The original and reference.png match byte for byte. SHA-256 `e8479e2ddcae2b445846bc74350e897bd63441d2754d32bb6300b408d4194910`. RGBA 1254 × 1254, origin upper left, x right and y down. Nonzero alpha bounds (0, 21, 1238, 1254) include noise. Half-alpha bounds [67,75,1160,1182) span 1093 × 1107 px (87.2% × 88.3%), centered at (613.5,628.5). Margins left/top/right/bottom are 67/75/94/72.

| Coordinate | Row span inclusive | Column span inclusive |
|---|---|---|
| 125 | 202-1035 | 201-1054 |
| 150 | 170-1065 | 170-1086 |
| 200 | 126-1107 | 127-1130 |
| 250 | 97-1134 | 99-1158 |
| 300 | 80-1149 | 83-1174 |
| 350 | 70-1157 | 76-1180 |
| 400 | 68-1159 | 75-1181 |
| 625 | 67-1159 | 75-1181 |
| 900 | 69-1157 | 77-1176 |
| 970 | 83-1143 | 91-1157 |
| 1050 | 122-1103 | 137-1108 |
| 1100 | 164-1059 | 190-1055 |

## Construction and findings

A single winding path carries the entire ivory face. The opposite winding of the rectangle from (442,441) to (790,764) exposes orange enamel and the contact shadow. There is no buried crossing seam. I inferred the beveled turns at the two intersections around (394,390) and (840,815). The four rounded ends reach x=203 and 1031 and y=195 and 1025. At x=610 the top arm reads #fbead4 at y=400, turns to #f09e59 at 440, then recovers from #de3f01 at 480 to #f85604 at 600.

In the original study (`671bf16d0ba9`), the cast shadow looked square inside the opening and too strong around the left terminal. The orange field is smoother and the ivory lower bevel more even. The open center survives at 16 px and the crossings stay joined at 32 px. The bright face stands out beside Bars and Grooves in the simulated Dock. Direct output shows a thin rough edge around the right terminal. The two reductions are close, with a smoother return on the 2508 pass. Use a compound contour so one light field crosses both arms.

At 128 px the half-alpha footprints are Dashi 109 × 109, Toraku 104 × 107 and Framed 111 × 113. Toraku reads smaller and Framed larger. Defer normalization to the full collection pass. No master transforms.

## Shadow review

Victor selected B (`5b0dc6b2ed4d`) over A (`8a6a174168f5`) after comparing the original, reference and alternatives at 32, 64, 128, 256 and 512 px. B reduces each broad shadow layer’s opacity by 60%, vertical offset by 52% and stroke width and horizontal offset by 42%. The narrow contact shadow and ivory bevels are unchanged. The four ends sit closer to the housing and the opening stays brighter.

The [original review archive](../../../build/Sculpted/Instruments/Instruments-review.zip) retains the first study and shared comparisons. The [shadow review](../../../build/Sculpted/Framed/shadow-review/Framed-shadows.zip) preserves both alternatives. The helper below renders the approved B master.

## Reproduce

From the icons checkout on macOS with Swift, Python 3, Pillow, jsonschema and the adjacent skills checkout, run

```sh
python3 concepts/Sculpted/Framed/review.py
```

SVG SHA-256 `5b0dc6b2ed4d5544bfdc27e6b09dbe44120016df2c66b2d593fd17c9ded6713a`. The helper checks the reference hash, viewBox, layer IDs, local links, bitmap exclusion and current icon-brief schema. It adapts scripts/render.swift in build/Sculpted/Framed/. Tested with AppKit NSImage device RGB on macOS 27.3 (26C62), Swift 6.4.4 and Pillow 11.3.0.

Compared direct `renders/<size>.png` with `from-1254/<size>.png` and `from-2508/<size>.png` from fresh SVG renders. **Recommend AppKit 2508 × 2508 and one alpha-aware Lanczos reduction per target.** No enlargement or chained reductions. Half-alpha margins below follow the same order as above. Edge maxima are alpha out of 255 for the three paths.

| Pixels | Direct | From 1254 | From 2508 | Edge maxima |
|---|---|---|---|---|
| 16 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 | 43 / 48 / 48 |
| 32 | 2/2/2/2 | 2/2/2/2 | 2/2/2/2 | 0 / 5 / 5 |
| 64 | 3/4/5/4 | 3/4/5/4 | 3/4/5/4 | 0 / 0 / 0 |
| 128 | 7/7/9/7 | 7/8/10/7 | 7/8/10/7 | 0 / 0 / 0 |
| 256 | 13/15/19/15 | 14/15/19/15 | 14/15/19/15 | 0 / 0 / 0 |
| 512 | 27/30/38/29 | 27/31/38/29 | 27/31/38/29 | 0 / 0 / 0 |
| 1024 | 55/61/77/59 | 55/61/77/59 | 55/61/77/59 | 0 / 0 / 0 |
| 1254 | 67/75/94/72 | 67/75/94/72 | 67/75/94/72 | 0 / 0 / 0 |

Inspected matched compositions, actual small sizes, larger render comparisons and native detail crops, including doubled 1024 details. Compared light and dark grounds, 5× absolute RGB differences over white and black, grayscale and simulated Dock neighbors. Small edge values reflect pixel coverage or Lanczos fringes. Solid contours remain inset. No open joins, detached shadow bands or conspicuous stippling in the recommended proofs. Fine source texture differs.

Only static proofs are packaged. Other engines, asset catalogs, ICNS, Icon Composer appearances, Finder and the installed Dock remain unverified. The approval covers the sculpted concept only.
