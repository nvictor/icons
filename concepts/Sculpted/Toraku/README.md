# Toraku · Instruments study 1

Reconstruct Victor’s approved Instruments/Toraku.png. Independent review pending. The editable master preserves the original frame and omits isolated faint specks. Only covered geometry and material modeling are inferred.

## Registration

The original and reference.png match byte for byte. SHA-256 `f985ae6c1486d2ced4497f7fa54f85a36341bea030927ede9c7881654b7e060d`. RGBA 1254 × 1254, origin upper left, x right and y down. Nonzero alpha bounds (0, 1, 1254, 1254) include noise. Half-alpha bounds [104,110,1124,1154) span 1020 × 1044 px (81.3% × 83.3%), centered at (614.0,632.0). Margins left/top/right/bottom are 104/110/130/100.

| Coordinate | Row span inclusive | Column span inclusive |
|---|---|---|
| 125 | 272-970 | 271-996 |
| 150 | 220-1017 | 221-1043 |
| 200 | 165-1067 | 165-1098 |
| 250 | 134-1095 | 134-1130 |
| 300 | 115-1113 | 117-1147 |
| 350 | 106-1121 | 111-1152 |
| 400 | 104-1123 | 110-1153 |
| 625 | 104-1123 | 110-1153 |
| 900 | 105-1122 | 111-1151 |
| 970 | 116-1110 | 125-1134 |
| 1050 | 155-1073 | 180-1078 |
| 1100 | 202-1027 | 260-999 |

## Construction and findings

The upper crown spans x=506–738, y=208–298. I extended both stems under the caps and the ring, whose outer bounds are (260,335) to (967,1043). The opening is slightly offset toward the right. The elapsed sector begins at (623,431), turns at (623,677) and ends near (840,792). At x=621 the measured crown is #ecc3fc at y=280, the neck #deaffb at 320 and the ring #e8c1fc at 360. The narrow violet gap below it reaches #290256 at 440.

Separating the case shadows from the stems kept the crown legible. The neck is more uniformly lit, the lower inner reflection broader, and the violet face cooler and lighter inside the ring. The side pusher almost merges at 16 px. At 32 px the crown and wedge distinguish this closed stopwatch from Dashi even in grayscale. Direct renders show a rougher bottom lip on the crown. Both reductions improve it. The 2508 pass retains a clean sector tip and smooth inner reflection.

At 128 px the half-alpha footprints are Dashi 109 × 109, Toraku 104 × 107 and Framed 111 × 113. Toraku reads smaller and Framed larger. Defer normalization to the full collection pass. No master transforms.

## Reproduce

From the icons checkout on macOS with Swift, Python 3, Pillow, jsonschema and the adjacent skills checkout, run

```sh
python3 concepts/Sculpted/Toraku/review.py
```

SVG SHA-256 `f7537cc676695e912d865b75af931df4ef4f0d2297388286d83da1b7c54f98d8`. The helper checks the reference hash, viewBox, layer IDs, local links, bitmap exclusion and current icon-brief schema. It adapts scripts/render.swift in build/Sculpted/Toraku/. Tested with AppKit NSImage device RGB on macOS 27.3 (26C62), Swift 6.4.4 and Pillow 11.3.0.

Compared direct `renders/<size>.png` with `from-1254/<size>.png` and `from-2508/<size>.png` from fresh SVG renders. **Recommend AppKit 2508 × 2508 and one alpha-aware Lanczos reduction per target.** No enlargement or chained reductions. Half-alpha margins below follow the same order as above. Edge maxima are alpha out of 255 for the three paths.

| Pixels | Direct | From 1254 | From 2508 | Edge maxima |
|---|---|---|---|---|
| 16 | 1/1/2/1 | 1/1/2/1 | 1/1/2/1 | 0 / 3 / 3 |
| 32 | 2/3/3/2 | 3/3/3/3 | 3/3/3/3 | 0 / 4 / 4 |
| 64 | 5/5/6/5 | 5/6/7/5 | 5/6/7/5 | 0 / 0 / 0 |
| 128 | 10/11/13/10 | 11/11/13/10 | 11/11/13/10 | 0 / 0 / 0 |
| 256 | 21/22/26/20 | 21/22/27/20 | 21/22/27/20 | 0 / 0 / 0 |
| 512 | 42/45/53/41 | 42/45/53/41 | 42/45/53/41 | 0 / 0 / 0 |
| 1024 | 85/90/106/81 | 85/90/106/82 | 85/90/106/82 | 0 / 0 / 0 |
| 1254 | 104/110/130/100 | 104/110/130/100 | 104/110/130/100 | 0 / 0 / 0 |

Inspected matched compositions, actual small sizes, larger render comparisons and native detail crops, including doubled 1024 details. Compared light and dark grounds, 5× absolute RGB differences over white and black, grayscale and simulated Dock neighbors. Small edge values reflect pixel coverage or Lanczos fringes. Solid contours remain inset. No open joins, detached shadow bands or conspicuous stippling in the recommended proofs. Fine source texture differs.

Only static proofs are packaged. Other engines, asset catalogs, ICNS, Icon Composer appearances, Finder and the installed Dock remain unverified. No promotion.
