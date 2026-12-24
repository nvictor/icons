# Mermaido • Sculpted

Review concept for the Mermaid diagram editor. The supplied PNG is the sole visual authority. Measurements use its 1254 × 1254 canvas from the top left.

## Observations before construction

- The plate spans x=108–1142 and y=106–1155 at half alpha, slightly taller than wide. The sides straighten near y=380 and turn inward below 890. The left edge is at x=219 at y=150 and x=206 at 1100. Stray low-alpha pixels outside the rim belong only to the proof.
- The tips turn sharply back at (262,197) and (997,195). Their outer arcs reach x=231 and 1024 near y=300. The inner edges level briefly around (435,300) and (823,300), then steepen into the notch at (621,433). At y=500 the outer span is 306–955. The lower lobes sweep inward to 473–817 at y=575.
- The neck narrows from 546–705 at y=650 to 537–691 at 700. Its left edge reverses first, passing x=507 at 750. The right edge turns below y=715. Water hides the stem from (477,792) to (728,858). The submerged outline is inferred.
- At x=400 the pale upper lip falls from #e7fdfa at 300 to #99f7e8 at 320. The folds gather light again around y=340,400 and 470. The middle ridge drops from #8cf7ee to #53e1d8 in 20 px. At x=820 the right folds cross near 357,428 and 493. Their tangents turn almost vertical near the stem. The right fin overlaps the left below the notch. The white mint return shifts to the left edge of the stem at y=725, from #e4fcfb at x=525 to #20c6c8 at 675.
- Light comes from high left. At x=400 the rim reaches #51f1ec at 120, the field #05b3b8 at 200 and the shadow #014a5d at 580. The shadow recovers to #025d74 by 670. The outer lip of each fin catches a cooler return below the folds.
- The back wave peaks near (300,720) and (1003,719), falling about 150 px to (665,869). The middle wave peaks near (289,856) and disappears near (593,954). The front wave rises from (319,1029) to (829,886), then falls to (1115,970). At x=300 the back crest rolls from #6afcfa at 725 through #1de7e5 at 735 to #02a5af at 780. At x=830 the front rolls from #34f8f3 at 895 through #07bcc1 at 915 to #027c90 at 1025. The lower bevel crosses the entire sea.

## Editing the master

[icon.svg](icon.svg) contains 27 named paths and 32 groups. It uses cubic curves drawn by hand, with no tracing, bitmap content, filters, fonts or external dependencies. [reference.png](reference.png) was compared byte for byte with the supplied file. The [brief](icon.json) records the product and visual intent.

- Start with `plate` and its inset `bevel`. The clip frames the whole scene. The final polished edge passes across both water and atmosphere. Hide `surface-texture` to remove the faint repeating vector washes behind the tail.
- `flukes` defines the uninterrupted tail, its cast shadow and its shading boundary. Keep the first two arcs of the upper silhouette in sync with `crown`, which carries the sky reflection. The `turn` clip handles the overlap at the notch. The `flow` and `stem-facet` shapes control the two bands curving into the water.
- Each west and east fold has a closed shading boundary and an open spine. Move their common nodes together. The spine carries the broad reflected light, its brighter one-sided face and the narrowest glint. Change the named light gradient to adjust how quickly each disappears. The soft shadow underneath comes from the surrounding elliptical gradients.
- Edit `back`, `middle` and `front` once each to move a wave, its contact shadow, clip and graduated crest together. The middle wave continues beneath the front. The `undertow` clip controls the darker reflection beneath the right crest. The glow and foam gradients vary independently along each crest.

## Native review

Run from the icons repository root on macOS with Swift, AppKit and Pillow. The approved collection uses existing build proofs as in the Alertmap review. On a clean checkout first generate those with the repository review script. The helper adapts scripts/render.swift in the ignored [review directory](../../../build/Sculpted/Mermaido/) and renders both studies there.

```sh
PY="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"
"$PY" concepts/Sculpted/Mermaido/review.py
```

- [Comparison](../../../build/Sculpted/Mermaido/comparison.png) uses Lanczos reductions of both 1254 px images to 512 px. [Light](../../../build/Sculpted/Mermaido/light.png) and [dark](../../../build/Sculpted/Mermaido/dark.png) keep full resolution. Reference on the left throughout.
- [Detail sheet](../../../build/Sculpted/Mermaido/details.png) summarizes matched 2× bicubic crops of the [left fin](../../../build/Sculpted/Mermaido/left-fin.png), [right fin](../../../build/Sculpted/Mermaido/right-fin.png), [left folds](../../../build/Sculpted/Mermaido/folds.png), [right folds](../../../build/Sculpted/Mermaido/right-folds.png), [stem](../../../build/Sculpted/Mermaido/stem.png), [crests](../../../build/Sculpted/Mermaido/crests.png), [crossing](../../../build/Sculpted/Mermaido/crossing.png) and [right swell](../../../build/Sculpted/Mermaido/east.png).
- [Difference](../../../build/Sculpted/Mermaido/difference.png) takes the larger absolute difference per RGB channel on white and black, multiplies by five and clips at 255. Black means agreement. Whole-canvas mean absolute differences fell from 6.76 to 3.68 on white and 6.07 to 3.38 on black. Transparent margins lower these numbers. Half-alpha bounds match at (108,106)–(1143,1157), with exclusive upper limits.
- I inspected [direct NSImage renders](../../../build/Sculpted/Mermaido/renders/) at 16, 32, 64, 128, 256, 512 and 1024 px, the 1254 px pass through paired views, the detail sheet and difference map, and both small background strips. At 16 px the notch and stem survive while folds merge. At 32 px the water separates into waves. The inner ridges become clearer at 64 and 128. Larger views reveal slight stippling along the graduated strokes and sharper transitions at the stem and right wave shadow. The original has more irregular grain, softer edge coverage and brighter local returns along the lower fins.
- I also inspected the [two studies](../../../build/Sculpted/Mermaido/sculpted.png), [collection](../../../build/Sculpted/Mermaido/collection.png), [grayscale](../../../build/Sculpted/Mermaido/collection-gray.png) and [simulated Dock](../../../build/Sculpted/Mermaido/dock.png). The fork and bell remain distinct in grayscale. The study has a darker waterline and a narrower waist than the approved Mermaido icon. AppKit retained the transformed gradients, clip paths and repeated strokes. Other SVG engines, Icon Composer, compiled catalogs and installed appearances remain unverified.

## Recommendations for macos-icon-creator

1. Carry forward Alertmap’s source registration, cross sections, shared outlines, separate cast and contact shadows, and direct native passes. Include an amplified two-background difference map alongside actual-size review. Wide colored bands exposed excess shading here. Narrow bright edges identified small contour shifts.
2. For organic silhouettes record both sides at several heights and mark where each tangent reverses. Mirroring would lose the offset tips and different turning heights in this neck. Continue hidden forms behind their occluders.
3. Treat translucent material as a continuous colored volume. Place broad transmitted light first, then the one-sided fold reflection and fine edge return. Fade each before its path ends. The first pass put too much white across the folds. Reducing the width and adjusting which side received the reflection restored the turquoise hollows.
4. Measure both along and across each crest. The same stroke intensity across the trough and peaks obscured the stem. Extend the water past the frame, shade overlaps locally and carry a single rim over the crop. Inspect both corners and the three-way junction.
5. Test texture separately on every material. A veil that helped the deep water made the pale fins look mottled. Restricting it to the atmosphere preserved the smooth folds. Check stepped strokes at full size even when a reduced proof looks smooth.

These are recommendations for later consolidation. No skill, approved asset, Alertmap source or application was changed.
