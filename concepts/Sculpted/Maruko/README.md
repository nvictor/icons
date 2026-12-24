# Maruko · Objects 1

Reconstruct the approved standalone Maruko.png. Independent review pending. Preserve subject, lighting and original framing. Only hidden geometry and shading are inferred.

## Registration

Reference SHA-256 `7c0c79f4a47bfa5c93fef829e3b2bb41c65d729419ae4201645c551413a3991c`. The extracted bytes match the attachment. The 1254 × 1254 canvas starts at upper left, x right and y down. Exclusive nonzero alpha bounds (0, 0, 1254, 1254) and half-alpha bounds (69, 70, 1174, 1190). Solid extent 1105 × 1120, center (621.5,630.0), margins left/top/right/bottom 69/70/80/64. Faint isolated source pixels do not define the contour.

| Coordinate | Row inclusive | Column inclusive |
|---|---|---|
| 125 | 200–1047 | 203–1058 |
| 200 | 127–1118 | 125–1136 |
| 300 | 81–1162 | 79–1181 |
| 625 | 69–1173 | 70–1189 |
| 975 | 84–1156 | 87–1169 |
| 1100 | 159–1080 | 176–1077 |

## Construction and review

The top spread runs from x 184 to 1059. The fold joins (613,358) to (613,939) above a binding reaching y 975. I inferred the inner sheets, the covered right crown and the return behind the ribbon. The ribbon runs from x 723.5 to 955, with two rounded tips near y 718 and its notch at (840,626).

A broad shadow darkened both projecting tips. The final version combines a light contour with a single soft pool under the V, confined to the page. This also avoids vertical streaks from repeating a transparent gradient on dozens of strokes. The reference at x 733 lightens from #d3b8a6 at y 719 to #f2dbcf at 744. The fold and lower page bevels are sharper, and the ribbon reads warmer than the source. The ivory page separates red from red even in grayscale. The V is a slight indentation at 16 px and clear at 32 px. The direct render roughens the thin page edges. Both reductions hold the curve, with a cleaner turn near the fold at 2508.

## Reproduce in ~/Developer/icons

```sh
uv run --with pillow==11.3.0 --with jsonschema python concepts/Sculpted/Maruko/review.py
```

AppKit NSImage on macOS 27.3 (26C62), Swift 6.4.4, Pillow 11.3.0. The helper validates the current brief schema and local SVG references, then adapts scripts/render.swift into build/Sculpted/Maruko/. Compare renders/N.png, from-1254/N.png and from-2508/N.png. Inspected 16, 32, 64, 128, 256, 512 and 1024 px across all three paths, using matched details at 1024. Source registration uses the 1254 pass. Light and dark proofs, absolute differences ×5, grayscale and simulated Dock include checks for edge contact, grain, gaps and secondary shadow bands. Faint Lanczos fringes can reach beyond the solid face at small sizes.

Recommend a fresh 2508 × 2508 AppKit vector render and one premultiplied-alpha Lanczos resize per target. No chained reductions. No other SVG engine, Icon Composer, ICNS, compiled catalog, installed app or live Dock verification.
