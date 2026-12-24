# Queries

Reconstruct Victor’s Queries-Lens attachment, supplied as Amber magnifier on charcoal card.png. It supersedes all earlier Queries art. Preserve framing, overlap, materials and light. Infer hidden contours only. Review the editable SVG and brief against registered proofs at source and seven output sizes, then compare all five observability icons. Stop at independent review.

## Registration and landmarks

Original SHA-256 `1dcf0d24e8b06fefc9685632f2db81beb838c862e18ef259211dfd0e03acaf22` matches reference.png. RGBA 1254 × 1254. Upper left origin, positive right and down, scale 1, no translation. Nonzero alpha [0,0,1251,1254) includes scattered noise. Half-alpha [71,83,1180,1183) occupies 88.4% × 87.7%, center (625.5,633), margins 71/83/74/71. The ring pulls focus left of center.

| Coordinate | Horizontal half-alpha span | Vertical half-alpha span |
|---|---|---|
|100|262–988|252–1007|
|150|177–1074|176–1084|
|250|101–1148|105–1159|
|400|71–1179|83–1182|
|900|73–1177|83–1181|
|1100|165–1083|175–1082|
|1150|231–1013|253–1004|

1. Keep the slightly tall metal ellipse (261,368) to (708,826), opening (290,395) to (681,793), and the southeast ferrule under its rim. Preserve the handle tip near (795,944).
2. Protect the three ivory ends at x=636,560,478 and gaps of 39 and 36 px. The blue reflection narrows to a point near (526,419). The opposite arc catches the strongest transmitted light.
3. The violet shell receives both cards. Amber rises to y=204 and emerges at right to x=1078. The charcoal face covers it from y=317 to 1053 and receives the tool shadow. Infer the hidden rear corners, face under the tool, stem under the metal and lettering depth under glass.

Upper-left key with warm return at right. At x=750 the amber lip rolls from #fbc12c at y=225 through #fb9008 at 235 to #bd4a00 at 305. At x=480 the card lip drops from #eabfa6 at 317 to #5e5861 at 341. The ring rises to #fdfaf5 at 374 and falls to #7b6d61 at 389, then #23303d at 398 inside the glass. At x=484 the lower reflection reaches #708ca4 at 785, metal #fcfcfb at 801, underside #625850 at 817, shadow #121215 at 829 recovering to #272631 by 865. Across the grip on x+y=1632, x=734/770/790/810 gives #813800/#fba501/#fddd78/#fb9b01.

## Editable construction

The SVG is the master. Edit the named contours in defs and their paint groups in depth order. The flat pass exposed narrow shell shoulders. The next passes seated the ferrule behind the ellipse, fitted the three lengths and separated the broad material colors. After lighting, a straight highlight cut through the card corners. A separate inset crown now follows the roll. Short contacts and wide displaced silhouettes give different depths to the cards, ring and grip.

The glass uses a translucent field, a dark inner seat, a tapered upper reflection and a displaced lower arc. These suggest refraction from the single view. The three ivory marks carry their own upper highlights and softened shadows. The metal has a much narrower, brighter reflection than the amber cylinder. The lower return turns dark before the handle joint. No bitmap, filter, font, automatic trace or added grain.

## Reproduce from the icons checkout

Requires macOS, Swift, Python 3 with Pillow and jsonschema, scripts/render.swift, the four sibling Sculpted masters and the adjacent skills checkout. Static review needs only the ZIP.

```sh
cd ~/Developer/icons
study=concepts/Sculpted/Queries
python3 "$study/review.py"
unzip -t build/Sculpted/Queries/Queries-review.zip
```

On Victor’s machine the Python runtime and local validation dependency can also be selected as follows.

```sh
cd ~/Developer/icons
PY="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"
PYTHONPATH=../google-cloud-sdk/lib/third_party "$PY" concepts/Sculpted/Queries/review.py
```

AppKit NSImage on macOS 27.3 (26C62), Swift 6.4.4, Pillow 13.0.0. The helper builds an isolated renderer, checks source SHA-256, viewBox, local references, IDs, key groups, bitmap exclusion, brief schema and alpha. It verifies archive integrity, membership and bytes. Additional brief check with Ajv 2020.

- comparison.png pairs the reference and selected SVG proof at 512 px.
- sizes.png shows actual pixels on light and dark backgrounds. Each row runs from 16 to 256 px.
- details.png shows five matching 160 × 134 crops at 2× for all paths.
- delta.png shows the greater per-channel absolute RGB difference over black and white, amplified 5× at 1254 px.
- family.png compares five freshly rendered Sculpted sources, with grayscale, silhouettes and simulated Dock rows.

## Review findings

Inspected 16, 32, 64, 128, 256, 512 and 1024 px across all three paths, plus source-scale crops. Direct AppKit stipples the metal band and steps the tilted card edge. Some persists at 1024 from the 1254 render. Prefer a fresh 2508 × 2508 AppKit vector render followed by one independent alpha-aware Lanczos reduction per target. It retains the fine rim and two gaps between the three ivory marks. The 1254 reduction matches the reference half-alpha box. Faint fringes touch the canvas at 16 and 32 while the solid edges stay inset.

The magnifier and amber diagonal carry recognition at 16. The ivory lengths become easier to read at 32. At 64 and 128 the lens separates Queries from Logmap even in grayscale. Queries has the largest footprint at 128, measuring 113 × 113 against Alertmap 105 × 108, Clustermap 109 × 111, Logmap 103 × 104 and Tracemap 110 × 110. Preserve the reference framing for review.

The strongest residuals follow the ring, upper card bevel, handle and shadows. The metal reflection is more uniform and the lower glint narrower. The blue return is broader, the handle highlight softer and the tool casts a wider shadow above the rim. The card faces are smoother and the outer silhouette has small corner differences. Stray alpha noise and irregular grain are omitted. Other rendering engines, compilation, Composer and installed Dock appearance remain unverified.

## Consolidated skill recommendations

Keep the existing registration and three-render workflow. These proposals extend it. No skill edits made.

1. **Distinguish noise from coverage.** Record connected faint edges separately from isolated specks, then compare direct and reduced half-alpha margins. Clustermap and Queries show why a faint edge pixel alone cannot establish clipping.
2. **Check the shadow profile on each receiver.** Sample outward from the object to the recovered face. Compare displaced strokes with filled silhouettes when there is a second dark band. Alertmap exposed cumulative darkening, Logmap benefited from strokes and Tracemap needed continuous fills on the ridge. Keep both techniques available.
3. **Inspect every side of a junction.** For Clustermap, sample across all three planes and isolate the ridge from the side wash. For Tracemap, check hidden joins in the flat pass. For Queries, follow the rim through the collar and check the card return through the corner.
4. **Add a glass and metal example.** Measure the opening independently of the ring. Separate transmitted color, the near reflection, far bright arc, inner seat and metal glint. Compare their widths at opposite ends of both axes. A single uniform opacity or bright stroke loses the difference between materials.
5. **Standardize the family sheet.** Show native footprints, unlabeled grayscale and silhouettes in fixed order. Use 16 and 32 for recognition, then compare identical 1024 crops across rendering paths before changing geometry. Include one crop of the darkest contact and one of the narrowest highlight.
