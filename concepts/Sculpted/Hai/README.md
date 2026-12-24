# Hai • Sculpted

Characters 1. Pending independent review. The approved two-up PNG is the only visual source. The brief describes the visible character. No application artwork was consulted.

## Registration

- Original `Blue Smile and Bearded Sage Icons.png`, 1774 × 887 RGB, SHA-256 `c96f5a01d9d16f141c781cf3a963b7914301e4731d0dbf0d00db184a9fb631c2`. The untouched source is also preserved in the ignored Characters build directory as original.png.
- [reference.png](reference.png) is the pixel-exact left crop (0, 0, 887, 887), PNG SHA-256 `470b21c095b2382baf4f067ce79cd72f83a3980f3b9ab135034db519d8fd8513`. The source has an opaque cream matte. Nonzero and half-alpha bounds both cover (0, 0, 887, 887). The transparent exterior and short contact shadow are inferred.
- [icon.svg](icon.svg) keeps the 887 × 887 crop registration, x right and y down. Bounds use exclusive right and bottom coordinates. Direct 887 px nonzero [9, 9, 879, 881], half-alpha [15, 14, 872, 873]. Direct 2508 px nonzero [25, 27, 2484, 2490], half-alpha [43, 39, 2467, 2467].

## Construction and findings

The frame center is near (444,443). Its left and right edges run near 15 and 872, narrowing to 91–797 at y=80. The upper reflection at x=400 rises from #5ddffd at y=15 to #9ff9fd at 30, then returns to #42d9fc at 80. The cobalt base darkens toward the right. The eye openings span x=226.5–310.2 and 575.8–659.5 at y=350, starting at 268 and ending at 439. At x=268 the undercut near y=263 is #1d77d2 and the center reaches #0f295f at 350.

The flat pass fixed the gap between eyes, smile shoulders at y=513 and the center dip at 545. The mouth reaches y=724. The tongue begins at 614 and continues underneath the mouth clip. Its hidden bottom is inferred. Separate upper and lower reflections replace a continuous ridge that banded in AppKit. Reducing the lower bounce kept the tongue distinct from the lip. Edit the west, east and smile paths with their matching clips. The face and tile share one surface.

The reconstruction has a more even top glint, slightly different light around the sockets and a smoother tongue with less shine at the crest. The mouth edge is crisper than the reference. Direct rendering weakens the lip at 32 px and leaves a rough lower edge at 512. The blue tongue is just a small patch at 16. The skill's graduated strokes worked best with short offsets and solid-color gradient stops on the rim.

## Reproduce

From the icons root on macOS with Swift and the sibling skills checkout, run

```sh
uv run --with pillow==11.3.0 --with jsonschema python concepts/Sculpted/Hai/review.py
```

The helper checks the current JSON schema, IDs, local references and synchronized clipping paths. It adapts scripts/render.swift in [build](../../../build/Sculpted/Hai/). AppKit NSImage, macOS 27.3 (26C62), Swift 6.4.4 and Pillow 11.3.0 were used.

**Use renders/2508.png and one independent premultiplied-alpha Lanczos reduction per size.** Inspected renders/ (direct), from-1774/ and from-2508/ at 16, 32, 64, 128, 256, 512 and 1024 px. Inspected from-887/ through 512 only to avoid enlargement. The two larger passes are close. The 2508 pass retains smooth narrow transitions with the most sampling headroom. See sampling.png, paths512.png, sampling-detail.png and bounds.json. The 128 px reduction spans [2, 2, 126, 126], larger than Kakashi in the [simulated Dock](../../../build/Sculpted/Characters/Dock.png). At 16 and 32 px half-alpha bounds touch the canvas. The master has clear margins. Keep the source framing until collection sizing.

Reviewed the light, dark, grayscale, matched crops and amplified differences. In difference.png the left map uses the source cream (#fef6eb). Mean absolute RGB error across all channels and pixels is 3.20 of 255. The right map uses the larger per-channel error on black and white. The bright exterior records the opaque reference matte. Neither map provides a source alpha mask. Other SVG engines, Icon Composer, compiled catalogs, ICNS and installed appearances remain unverified.
