# Jiraiya • Sculpted

Characters 1. Pending independent review. The approved two-up PNG is the only visual source. The brief describes the visible character. No application artwork was consulted.

## Registration

- Original `Blue Smile and Bearded Sage Icons.png`, 1774 × 887 RGB, SHA-256 `c96f5a01d9d16f141c781cf3a963b7914301e4731d0dbf0d00db184a9fb631c2`. The untouched source is also preserved in the ignored Characters build directory as original.png.
- [reference.png](reference.png) is the pixel-exact right crop (887, 0, 1774, 887), PNG SHA-256 `cef38cd170721bfc7569dbc923135c10b5fe3c54886683a707fb35e9b354dd22`. The source has an opaque cream matte. Nonzero and half-alpha bounds both cover (0, 0, 887, 887). The transparent exterior and short contact shadow are inferred.
- [icon.svg](icon.svg) keeps the 887 × 887 crop registration, x right and y down. Bounds use exclusive right and bottom coordinates. Direct 887 px nonzero [6, 8, 881, 883], half-alpha [12, 13, 875, 875]. Direct 2508 px nonzero [18, 24, 2491, 2495], half-alpha [35, 36, 2473, 2473].

## Construction and findings

The frame centers near (444,444), spanning x=88–797 at y=80 and 12–874 at y=450. The upper rim near (400,15) is #695b8a. The amber sun centers near (510,371), radius 292, behind the head. Its upper edge is #fbd24b near (500,80). The topknot clears the frame by 23 px and the pin head centers near (146,172). The near lid spans about x=441–531 and dips to y=354. The far lid spans 587–623 and ends about 8 px higher. The near brow ends near x=530, leaving a narrow opening before the far brow at 565.

Paths use the original two-up coordinates inside a group translated left by 887. Edit paths in defs together with matching explicit clips. The first pass separated the sun, knot, pin, rear hair and skin. Extending the temple behind the forelock closed a wedge at the hairline. The side lock returns behind the moustache near (315,494). The moustache arches above the pointed beard, which overlaps the brown lapel near (585,814). The far fold and near sleeve extend past the frame. Hidden scalp, jaw, hair roots and fabric intersections are inferred. Kakashi informed the layer order and inspection of facial gaps. The approved crop alone determined the portrait.

The hair ridges are more regular, the temple curl is narrower at its tip and the rear lock has a sharper edge. The moustache has a brighter lower contour, the sleeve opening is lighter and the gold collar has a different highlight. Direct AppKit drawing gives rougher brow and moustache edges. At 16 px the pin and far eye nearly merge with their surroundings. By 64 px the closed eyes and beard separate clearly. The skill's separate shadow receivers helped avoid a second dark outline below the brows and a shadow across the sky.

## Reproduce

From the icons root on macOS with Swift and the sibling skills checkout, run

```sh
uv run --with pillow==11.3.0 --with jsonschema python concepts/Sculpted/Jiraiya/review.py
```

The helper checks the current JSON schema, IDs, local references and synchronized clipping paths. It adapts scripts/render.swift in [build](../../../build/Sculpted/Jiraiya/). AppKit NSImage, macOS 27.3 (26C62), Swift 6.4.4 and Pillow 11.3.0 were used.

**Use renders/2508.png and one independent premultiplied-alpha Lanczos reduction per size.** Inspected renders/ (direct), from-1774/ and from-2508/ at 16, 32, 64, 128, 256, 512 and 1024 px. Inspected from-887/ through 512 only to avoid enlargement. The two larger passes are close. The 2508 pass retains smooth narrow transitions with the most sampling headroom. See sampling.png, paths512.png, sampling-detail.png and bounds.json. The 128 px reduction spans [2, 2, 126, 126], larger than Kakashi in the [simulated Dock](../../../build/Sculpted/Characters/Dock.png). At 16 and 32 px half-alpha bounds touch the canvas. The master has clear margins. Keep the source framing until collection sizing.

Reviewed the light, dark, grayscale, matched crops and amplified differences. In difference.png the left map uses the source cream (#fef6eb). Mean absolute RGB error across all channels and pixels is 10.48 of 255. The right map uses the larger per-channel error on black and white. The bright exterior records the opaque reference matte. Neither map provides a source alpha mask. Other SVG engines, Icon Composer, compiled catalogs, ICNS and installed appearances remain unverified.
