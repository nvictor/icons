# Clustermap • Sculpted

Proposal for review. [Editable SVG](icon.svg) · [Brief](icon.json) · [Original PNG](reference.png) · [Family sheet](../../../build/Sculpted/Clustermap/sculpted.png)

## Registration and construction

The supplied “Luminous cyan cube on a blue treemap.png” fixes the composition, materials and lighting. Its copy matches the original SHA-256 recorded in review.py. Alertmap informed the construction of the raised tiles. The cube and case keep the supplied proportions.

The 1254 × 1254 RGBA canvas starts at top left with x increasing right and y down. Bounds below exclude the far edge. Faint coverage reaches (0, 0) to (1242, 1254). Isolated near-transparent specks stay in the reference only. The half-alpha body spans (85, 87) to (1152, 1177), about 85% × 87% of the canvas. Its midpoint is (618.5, 632). The brightest junction sits higher and farther right at (625, 612).

| Section | Half-alpha span |
| --- | --- |
| y = 110 | 269–974 |
| y = 200 | 151–1089 |
| y = 640 | 85–1152 |
| y = 1020 | 122–1112 |
| y = 1150 | 260–972 |
| x = 150 | 201–1063 |
| x = 640 | 87–1176 |
| x = 1100 | 218–1040 |

The apex at (627, 274), shoulders near (315, 445) and (929, 445), luminous Y junction and rounded foot at (625, 1004) govern the cube. Its walls at x = 295 and 944 leave the middle tiles visible. Three upper tiles, two side tiles and three lower tiles sit inside the shell. The left horizontal gaps start near y = 477 and 854. The right ones start at 402 and 804. The ends of the side tiles and upper extent of the bottom center tile behind the cube are inferred.

At x = 400 the upper bevel peaks near #6cc0eb at y = 110, falls to #4498c7 at 120 and reaches #2e81b2 at 150. At x = 200 the lower edge turns from #0e5e92 at 460 to #000d1b at 480. At x = 460 the cube ridge rises from #88f7fc at 516 through #e4fdfd at 528 to #14e1fc at 540. The vertical reflection narrows around x = 624. Under the foot, color recovers from #011024 at y = 1013 to #02214d at 1085 along x = 625.

## Editing

- Change the named shell and tile outlines in defs. The faces, clips and shadows reuse them. Each tile has independent body, bevel and heel gradients.
- The pod-shadow group falls across the completed treemap. Filled, offset silhouettes keep the shadow continuous beneath the foot. Stroke-only offsets left a lighter band under it in an early pass.
- The block outline carries the continuous face colors. Keep the lower curve of crown aligned with ridge. The reflections group controls the white glint, cyan corner, vertical return and foot. Light coordinates are in source pixels.
- Hide surface-grain for smooth shading. The repeated satin marks are independent vector strokes. The SVG has no bitmap, filters or external dependencies.

## Review

Run from the icons root with Swift, AppKit and Pillow. The helper adapts a private copy of scripts/render.swift and renders the four concept SVGs into the ignored [review directory](../../../build/Sculpted/Clustermap/).

```sh
PY="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"
"$PY" concepts/Sculpted/Clustermap/review.py
```

- [Light](../../../build/Sculpted/Clustermap/light.png) and [dark](../../../build/Sculpted/Clustermap/dark.png) pair the source with the selected 1254 px proof. The [5× difference](../../../build/Sculpted/Clustermap/difference.png) uses the larger per-channel error on black and white. Full-canvas mean absolute error is 2.96 levels on black and 3.32 on white. Transparent margins dilute both.
- [Small sizes](../../../build/Sculpted/Clustermap/small-dark.png) show 16, 32, 64, 128 and 256 px. Read down for reference, direct AppKit, 1254 px master and 2508 px master. Read across in the same order in paths-512, paths-1024, paths-1254 and the 2× detail sheets. Each reduction uses one alpha-aware Pillow Lanczos pass. The 1254 px master at native size repeats the direct render.
- I inspected the small rows, large renders and registered crops of the ridge, foot, tile corners and overlap. Direct rendering leaves a harder edge at small sizes. The two reductions are close. I selected [2508 px reductions](../../../build/Sculpted/Clustermap/from-2508/) for a smooth ridge and finer grain. The direct native half-alpha bounds match the original. The reduced native proof ends one pixel higher. Faint Lanczos coverage reaches the canvas edge at 16 and 32 px.
- In the [simulated Dock](../../../build/Sculpted/Clustermap/dock.png), [grayscale](../../../build/Sculpted/Clustermap/grayscale.png) and [silhouettes](../../../build/Sculpted/Clustermap/silhouettes.png), Clustermap has a slightly larger footprint than Alertmap. At 16 px the darkest channels merge but all three planes read. By 64 px the tile relief is clear.
- The original has more irregular surface variation, a softer shell edge and less uniform light along the right ridge. The lower reflection and shadow recovery are approximate. Other SVG engines, compiled assets, Icon Composer and installed appearances were not tested.

## Findings for the updated skill

1. The faint and half-alpha measurements exposed a missing distinction between scattered source noise and a continuous halo. Record whether faint coverage connects to the body before fitting a contour.
2. The graduated stroke guidance needs a check for hollow shadows. When displacement exceeds the inner stroke radius, a second dark band can form away from the object. Sample outward from the contact and compare a filled silhouette stack.
3. At a three-plane junction, a vertical wash can tint the white ridge or extend onto the top face. Inspect a section through the junction as well as one along each arm. Place the narrow glint last and restrict the vertical reflection to the side faces.
4. Lanczos can leave faint alpha on the outermost pixels even when the vector is clear of the edge. Compare direct and reduced half-alpha margins before treating edge contact as clipping.

These are study notes only. No changes to the skill or approved artwork.
