# GrandReveal · Objects 1

Reconstruct the approved standalone GrandReveal.png. Independent review pending. Preserve subject, lighting and original framing. Only hidden geometry and shading are inferred.

## Registration

Reference SHA-256 `3192163c8110dfa4a2f8d7fabf2cc9be8ba2d49f0c39a92a53cdaea9afd1f23a`. The extracted bytes match the attachment. The 1254 × 1254 canvas starts at upper left, x right and y down. Exclusive nonzero alpha bounds (0, 1, 1234, 1254) and half-alpha bounds (104, 107, 1146, 1147). Solid extent 1042 × 1040, center (625.0,627.0), margins left/top/right/bottom 104/107/108/107. Faint isolated source pixels do not define the contour.

| Coordinate | Row inclusive | Column inclusive |
|---|---|---|
| 125 | 265–985 | 265–986 |
| 200 | 162–1085 | 162–1090 |
| 300 | 114–1132 | 115–1138 |
| 625 | 104–1145 | 107–1145 |
| 975 | 121–1127 | 121–1129 |
| 1100 | 214–1032 | 222–1031 |

## Construction and review

The screen spans x 264–986 behind the two rails at y 257–344 and 755–840. The triangle turns near (535,460), (757,555) and (536,653). I inferred the concealed fabric ends and the joint behind the bottom rail. The center support reaches y 1040 between the diagonal feet near (459,1007) and (786,1007).

I shortened the play shadow and varied the rail offsets with stroke width. A fixed offset produced a dark shelf. At x 500 the upper shadow now recovers from #0a4187 at y 346 to #0f7ae0 at y 380. The reference runs from #043d95 to #0a7aef. The silver is more uniform, the lower rail has a darker line above it and the housing is one pixel shorter at source size. No added grain. At 16 px the three feet read as a small fan with weak internal gaps. At 32 px the gaps separate. Direct rendering roughens the diagonal feet. The 2508 pass smooths the tips and the play edge while retaining the joint.

## Reproduce in ~/Developer/icons

```sh
uv run --with pillow==11.3.0 --with jsonschema python concepts/Sculpted/GrandReveal/review.py
```

AppKit NSImage on macOS 27.3 (26C62), Swift 6.4.4, Pillow 11.3.0. The helper validates the current brief schema and local SVG references, then adapts scripts/render.swift into build/Sculpted/GrandReveal/. Compare renders/N.png, from-1254/N.png and from-2508/N.png. Inspected 16, 32, 64, 128, 256, 512 and 1024 px across all three paths, using matched details at 1024. Source registration uses the 1254 pass. Light and dark proofs, absolute differences ×5, grayscale and simulated Dock include checks for edge contact, grain, gaps and secondary shadow bands. Faint Lanczos fringes can reach beyond the solid face at small sizes.

Recommend a fresh 2508 × 2508 AppKit vector render and one premultiplied-alpha Lanczos resize per target. No chained reductions. No other SVG engine, Icon Composer, ICNS, compiled catalog, installed app or live Dock verification.
