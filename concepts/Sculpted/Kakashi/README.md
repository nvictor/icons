# Kakashi • Sculpted

Review study for the command cookbook. The supplied portrait alone determines the artwork. Coordinates below use its 1254 px canvas from top left.

## Before drawing

- The frame straightens near x=83 and 1167, spanning x=187–1062 at y=150 and 157–1092 at 1100. The hair clears the sides by about 110 px but leaves only 54 px above the crown. The head turns slightly toward the viewer’s right with little roll. The eye line rises a few pixels toward the smaller far eye. The nose sits right of their midpoint.
- Locks radiate from about (893,346). Behind the main sweep are two descending right tips (1016,710) and (965,757), a shaded left temple ending near (508,792), and the low kick at (259,588). The upper layers turn at (429,182) and (286,264). The small crown rises to (747,140) across the dark triangular notch. The longest wave curls back from (194,417). A short blade at (421,618) slips behind the long fringe at (524,649). The right hook reaches (718,669) over the near brow.
- At x=400 the longest wave goes from #e9e9fb at 400 through #f5f6fd at 425 to #adacd3 at 500 and #7a77a6 at 525. Light comes from high left with a cooler right return. Pearl ridges run along the arcs. Lavender undersides darken locally where the next lock touches. The top rim at (400,108) is #777cad against #262746 at 250.
- The warm opening runs from the left temple near x=504 to x=967. The fringe shadow at (650,580) is #995644, recovering to #fac3a2 below the eye at 730. The eyes center near (658,673) and (882,673), about 84 and 70 px wide. Left-biased glints at (637,674) and (864,681) sit below short dark lids. The brows descend inward about 27° and 30°, ending around x=749 and 824. The narrow peach wedge above the left brow, clipped inner end and visible space below both eyes give the focused gaze.
- The mask rises from the near cheek trough (622,750) to (795,718) and relaxes into (917,759). At y=800 the cloth changes from #262843 at 650 to #393a5f at 790 then #22233d at 900. The vertical light fades toward the jaw where the collar hides it near (820,972).
- Two tails enter from the left near y=632 and 900. The collar rises at (440,834), curls around a nearly black opening (#080a16 at 900,950), then dips near (986,1021). The front roll peaks around (395,931) with a second rounded turn at y=1040. The underside continues past the bottom. Fabric catches wider, weaker blue returns than the hair. The darkest contacts occur inside the collar, beneath the brow and behind the temple.

## Editing the master

[icon.svg](icon.svg) has 47 named paths, 44 named groups and 134 gradients. The cubic outlines were drawn by hand. The file uses local references, user-space gradients, clipping and graduated strokes. It contains no tracing, bitmaps, fonts, filters or external resources. [reference.png](reference.png) matches the supplied file byte for byte. The [brief](icon.json) describes the product and visual intent.

- Change contours in the definitions. The corresponding bounds, paint and cast shadows reuse them. Gradients are registered to the canvas. Move their centers or endpoints along with a substantial contour change. Keep the inset rim aligned to the frame.
- Read the scene from background through rear fabric, head, collar, foreground fabric and rim. The collar opening continues behind the jaw. The roll covers its near edge. The rear tails and front fold pass through the frame clip. The optional surface-grain layer repeats faint short vector strokes generated independently of the reference.
- The head starts with nape and east locks. The skin receives the forehead shadows before the eyes and brows. The mask overlaps the cheeks. Keep the nose shading line synchronized with the first segments of the veil. The front hair covers both the skin and the near brow. The hook overlaps the brow tip and sits behind the long fringe. The parting haze blends the roots.
- Each lock has its own outline and modeling group. Adjust the body gradient for volume, the turn for the boundary of the reflected face and the localized gradients for gloss. The upper wave shades the tuft, the long wave shades the kick and the fringe shades the hook. Shadow paint belongs to the receiving surface so it cannot leak onto unrelated layers.

## Reconstruction log

1. Compared the single-color hair mass, head, frame and scarf with the proof. Adjusted the upper corner handles and frame height against measured horizontal spans.
2. Separated the overlapping locks and fabric. The long fringe initially exposed about 19 extra pixels of forehead near x=820. Splitting its underside into two arcs restored the wedge above the brow.
3. Compared the eyes in context. The near eye ends at y=714 and the far eye at 711. Reduced the dark wash over the catchlights and retained the unequal eye widths and slanted brow ends. The determined expression depends on both the exposed peach triangle and the dark gap under the left fringe.
4. Shaded each lock. Changed the blade overlap and fringe tangent to close a sliver of skin at x=540 while retaining the opening at x=525. Softened the junction at the crown and the white edges between locks.
5. Modeled the bridge with a narrow rotated gradient over a wider lit plane. Adjusted the near collar lip and front roll using vertical sections, then localized the blue reflections to each bend.
6. Compared the cast shadows with the dark field. Several overlapping strokes had buried the space around the hair. Shorter shadow stacks and a lighter indigo shadow color recovered separation.
7. Refined the temple, shoulder, brow shadows and fold returns. Added faint vector grain and compared direct AppKit output with both reductions.

## Reproduce the review

Run at the icons repository root on macOS with Swift, AppKit and Pillow. The helper adapts the repository renderer inside the ignored [review directory](../../../build/Sculpted/Kakashi/). It reads the approved AppKit gallery proofs in build. On a clean checkout prepare those first using the repository review instructions. The two neighboring studies render inside this study’s output directory.

```sh
PY="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"
"$PY" concepts/Sculpted/Kakashi/review.py
```

- Reference left, SVG right in the [512 px comparison](../../../build/Sculpted/Kakashi/comparison.png), [light](../../../build/Sculpted/Kakashi/light.png), [dark](../../../build/Sculpted/Kakashi/dark.png) and [grayscale](../../../build/Sculpted/Kakashi/gray.png) views. The light and dark pairs keep the original canvas dimensions.
- [Detail sheet](../../../build/Sculpted/Kakashi/details.png) and matched 2× crops of [hair](../../../build/Sculpted/Kakashi/hair.png), [crown](../../../build/Sculpted/Kakashi/crown.png), [eyes](../../../build/Sculpted/Kakashi/eyes.png), [mask](../../../build/Sculpted/Kakashi/mask.png), [collar](../../../build/Sculpted/Kakashi/scarf.png) and [folds](../../../build/Sculpted/Kakashi/folds.png).
- [Difference](../../../build/Sculpted/Kakashi/difference.png) takes the larger absolute RGB difference per channel on black and white, amplified 5× with clipping. Black indicates agreement. The individual difference files use black only. The direct 1254 and from-1254 maps coincide at that size.
- [Direct AppKit](../../../build/Sculpted/Kakashi/renders/), [from 1254](../../../build/Sculpted/Kakashi/from-1254/) and [from 2508](../../../build/Sculpted/Kakashi/from-2508/) contain the seven requested sizes. The [actual-size rows](../../../build/Sculpted/Kakashi/sampling.png) show 16 through 256. [Enlarged 512 px samples](../../../build/Sculpted/Kakashi/sampling-detail.png) follow the same order from left to right.
- [Three studies](../../../build/Sculpted/Kakashi/sculpted.png), [complete collection](../../../build/Sculpted/Kakashi/collection.png), [32 px grayscale](../../../build/Sculpted/Kakashi/collection-gray.png) and [simulated Dock](../../../build/Sculpted/Kakashi/dock.png). Each study follows its approved counterpart. The diagonal silver sweep dominates Kakashi in grayscale. Alertmap’s bell and Mermaido’s fork stay distinct.

## Findings

I inspected direct and 2508-derived AppKit renders at 16, 32, 64, 128, 256, 512 and 1024 px. I checked 1254-derived sizes through 256 and enlarged details at 512, the source-size render through comparisons and differences, and the final detail sheet, surrounds, grayscale, studies, collection and simulated Dock. Both source and direct SVG span (83,88) to (1167,1194) at half alpha with exclusive upper limits. The direct 16 px pass reaches the last row. At 16 px the eye glints disappear. At 32 px the mask and angled eye line separate. At 64 px the gaze is clear and at 128 px the collar opening and layered fringe read independently.

**Prefer a 2508 px AppKit pass followed by one Lanczos reduction to each target.** Direct drawing produces fine stippling around the mask, rim and collar even at 512 px. The 1254 pass already smooths small exports substantially. The additional resolution gives more room for filtering at 512 and 1024. Stippling was visible before the grain layer was added. Inspect the direct version if distributing the SVG itself.

Mean absolute RGB error per channel over the 1254 canvas was 5.97 on white and 5.81 on black using the 2508 pass. Transparent margins lower the averages. The difference map shows the largest departures along the swept hair ridges, temple, upper rim, eyelids and collar. The SVG has crisper transitions, more regular highlights and slightly different shadow widths. The scarf underside is smoother and the eye reflections are a little more pronounced. Hidden surfaces are inferred. Inkscape was unavailable. Icon Composer, compiled catalogs and installed app appearances were outside this review.

## Recommendations for macos-icon-creator

| Study | Transferable practice | Material-specific decision |
| --- | --- | --- |
| Alertmap | Register the silhouette, sample cross sections and share the outline between paint and shadow. | Separate the hard lip ridge, reflected metal and deep undercut. Keep tile bevels legible under the bell. |
| Mermaido | Mark tangent reversals and let the covered form continue behind the overlap. | Carry transmitted color through the fin and restrict bright reflections to one side of a fold. |
| Kakashi | Record visible gaps, overlap order and eye landmarks before modeling light. Check the expression again at small sizes. | Keep hair highlights directional, skin shadows warm, eyes glossy and fabric reflections broad. Use a narrow bridge within the matte mask. |

1. Add a character checkpoint with the eye bottoms, catchlight offsets, inner brow ends and widths of exposed skin at several columns. Inspect the full face beside the reference before evaluating global pixel error.
2. Draw an overlap map for organic subjects. Record the common root, each tip, the visible turn and the receiving surface of each shadow. Split rear and front hair around the face. Allow individual locks to have different cross sections.
3. For fabric, identify the opening, raised edge, underside and next overlap separately. Extend the forms beyond the frame and inspect both the entrance and exit. Change value and highlight width to distinguish adjacent dark materials.
4. Compare direct, source-size and double-source renders on identical crops. Check the hair tips, eye reflections and shadow bands separately. Record the renderer and actual reduction path with the proof. Keep grain removable until the smooth shading has been checked.
5. Retain source bytes, editable geometry and review helpers with each study. Keep generated comparisons in build and leave promotion to a separate decision.
