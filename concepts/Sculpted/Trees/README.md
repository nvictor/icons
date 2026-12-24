# Trees · Objects 1

Reconstruct the approved standalone Trees.png. Independent review pending. Preserve subject, lighting and original framing. Only hidden geometry and shading are inferred.

## Registration

Reference SHA-256 `ea8d044432f638fc0e0388cd83085994972a1ba22169fe7319ced4e6d1f1ac62`. The extracted bytes match the attachment. The 1254 × 1254 canvas starts at upper left, x right and y down. Exclusive nonzero alpha bounds (0, 0, 1254, 1254) and half-alpha bounds (0, 0, 1254, 1254). Solid extent 1254 × 1254, center (627.0,627.0), margins left/top/right/bottom 0/0/0/0. Faint isolated source pixels do not define the contour.



## Construction and review

The source is opaque. The white exterior is a matte. Visible face bounds are approximately [32,39,1219,1225), or 1187 × 1186, with margins 32/39/35/29. Read delta.png on the face. The bright exterior on black shows the intentional change to transparency.

### Framing

The earlier concepts/Trees/CommitStack/icon.svg maps the shell into a 1024 px canvas with viewBox −53 −36 1357 1357. The old face lands near [64,57,960,952). To register that render to the PNG, multiply both coordinates by 1357/1024 and subtract (53,36). The new copy instead renders the original geometry directly with viewBox 0 0 1254 1254. Half-alpha bounds match the visible face. There is no card transform or optical resizing.

### Artwork

I retained the earlier shell, tilted rear and middle cards, inferred hidden corners, front edge at y 451, white ring centered at (623,754) and amber radius 74. Only the lower shadow treatment changed. The old second shadow darkened again below the lip. A shorter variable offset and a narrow contact bring the dark point up to the edge. At x 625 the green channel now rises from 6 at y 1054 to 29 at 1089, against 3 to 27 in the reference. The front rim is broader and the rear mint highlight smoother. Direct output roughens the diagonal glints. The 2508 pass keeps them continuous. At 16 px the amber dot remains, the green gap nearly disappears and the half-alpha bounds occupy all 16 rows and columns. This follows the subpixel native margins. At 32 px the shell is inset again. Trees reads largest beside Dashi and Toraku.

## Reproduce in ~/Developer/icons

```sh
uv run --with pillow==11.3.0 --with jsonschema python concepts/Sculpted/Trees/review.py
```

AppKit NSImage on macOS 27.3 (26C62), Swift 6.4.4, Pillow 11.3.0. The helper validates the current brief schema and local SVG references, then adapts scripts/render.swift into build/Sculpted/Trees/. Compare renders/N.png, from-1254/N.png and from-2508/N.png. Inspected 16, 32, 64, 128, 256, 512 and 1024 px across all three paths, using matched details at 1024. Source registration uses the 1254 pass. Light and dark proofs, absolute differences ×5, grayscale and simulated Dock include checks for edge contact, grain, gaps and secondary shadow bands. Faint Lanczos fringes can reach beyond the solid face at small sizes.

Recommend a fresh 2508 × 2508 AppKit vector render and one premultiplied-alpha Lanczos resize per target. No chained reductions. No other SVG engine, Icon Composer, ICNS, compiled catalog, installed app or live Dock verification.
