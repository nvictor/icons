# Sculpted macOS icons

**Frozen.** Victor confirmed independent artistic approval for each of the 18 reconstructions below, the complete collection and the final optical sizing. [Production settings](production/collection.json) and [source hashes](production/sources.json) identify the canonical set. All 18 apps were integrated on 24 December 2026. See the [integration record](PILOT.md).

The following batch procedure and design notes document reconstruction history. Use the [production instructions](README.md) for exports.

## One approved batch per run

1. Read the review log and inspect the working tree. Follow the batch order below. Resume the current batch only on Victor’s instruction. Never advance automatically, even if every item is blocked or Reviewed.
2. Confirm Victor’s approval and the identity of each standalone PNG before opening older artwork. An explicitly approved PNG supersedes conflicting older briefs. Directions are proposals only. Never substitute a gallery thumbnail, legacy art or a sibling. List missing or ambiguous inputs by app and leave those rows Queued. If none are approved, stop.
3. A batch can have partial approvals. Set only approved items being started to In progress. If work stalls, record the blocker and next action. Parallel reconstruction is allowed in separate per-app working directories. One coordinator alone updates PLAN.md, assembles shared proofs and owns the review ZIP.
4. Leave Awaiting review items untouched pending Victor’s decision. For requested revisions reopen only the affected rows, address the feedback and repeat individual verification and handoff. Keep Reviewed siblings unchanged. Mark each accepted app Reviewed only on Victor’s approval after independent review.

## Reviewed studies

These seven concepts are Reviewed. Their status records design review only.

- [Alertmap](concepts/Sculpted/Alertmap/) covers raised tiles, recessed seams and cast shadows.
- [Mermaido](concepts/Sculpted/Mermaido/) covers organic curves, translucency and overlapping waves.
- [Kakashi](concepts/Sculpted/Kakashi/) covers facial expression, layered hair and fabric.
- [Clustermap](concepts/Sculpted/Clustermap/) covers shared family styling, three-plane lighting and narrow ridges.
- [Logmap](concepts/Sculpted/Logmap/) · Three raised lime log lines of decreasing length on a deep green treemap. Compare with Alertmap.
- [Tracemap](concepts/Sculpted/Tracemap/) · Lavender trace crossing purple tiles with bright span nodes. Preserve the curve at small sizes.
- [Queries](concepts/Sculpted/Queries/) · Query Lens (Queries-Lens) supersedes earlier concepts and the mint display. Stacked charcoal and amber cards, metal-rimmed magnifying glass, translucent glass, three ivory lines and a sculpted amber handle.

## Ordered batches

| Batch | App | Status | Proposed direction or review focus |
|---|---|---|---|
| 1 · Music | Grooves | Reviewed | Four-pad drum machine with colored pads and a compact control strip. |
| 1 · Music | Hues | Reviewed | Three luminous gradient swatches with a silver pivot. Approved Hues.png supersedes the musical glyph. |
| 1 · Music | Bars | Reviewed | Four ascending colored bars. Check separation from generic charts and Hues. |
| 2 · Instruments | Dashi | Reviewed | Segmented blue gauge and dimensional needle in a navy housing. |
| 2 · Instruments | Toraku | Reviewed | Violet stopwatch with a legible elapsed sector. Check crown and side button. |
| 2 · Instruments | Framed | Reviewed | Victor confirmed alternative B. |
| 3 · Objects | GrandReveal | Reviewed | Physical projection screen, play mark and stand. Check thin supports. |
| 3 · Objects | Maruko | Reviewed | Open book and red bookmark. Check page curvature, spine and ribbon overlap. |
| 3 · Objects | Trees | Reviewed | Green Commit Stack with amber center. After reference approval inspect `concepts/Trees/CommitStack/` and reuse faithful work in the new directory. Preserve the existing study. |
| 4 · Characters | Hai | Reviewed | Expressive blue face integrated into the tile. Preserve the approved expression. |
| 4 · Characters | Jiraiya | Reviewed | Sage portrait. Check expression, flowing white hair and garment crop alongside Kakashi. |

## Reconstruction

For each approved app keep `reference.png`, `icon.svg`, `icon.json`, `README.md` and `review.py` in `concepts/Sculpted/<App>/`. Inspect existing files first and preserve unrelated edits. Generate proofs only in ignored `build/Sculpted/<App>/`. Reserve `build/Sculpted/<Batch>/` for shared output, using the batch name such as `Music`.

- Use Reconstruct mode. Preserve original bytes in reference.png and record the checksum, dimensions, alpha bounds and inferred geometry in README.md. Keep the original framing for comparisons.
- Apply the skill's staged workflow. Read relevant material guidance and the nearest study. Match silhouette, overlap, lighting, color and material depth. Compare at each stage and correct visible departures.
- Produce a self-contained editable icon.svg and matching icon.json. Validate the brief against the current `~/Developer/skills/macos-icon-creator/schema/icon-brief.schema.json`. Check for unresolved references, duplicate IDs, embedded images and clipping defects. Avoid bitmap tracing and raster substitutes.
- Keep review.py and README.md consistent with the existing studies. Reuse shared tools where suitable. Never relax approved collection checks to accommodate a proposal.

## Individual verification

- For each app render and individually inspect every applicable path at 16, 32, 64, 128, 256, 512 and 1024 px. Compare direct SVG renders with reductions from the original canvas and a fresh vector render at twice its dimensions. Use a single alpha-aware Lanczos reduction per target. Skip enlargement.
- Inspect matching crops, full compositions, amplified differences on light and dark backgrounds, grayscale, actual-size strips and the simulated Dock. Compare against reviewed siblings. Check the intended macOS renderer where available and label unverified paths.
- Check for stippling, hollow shadow bands, fading highlights and gaps at intersecting surfaces. Distinguish faint resampling fringes from clipped contours. Select the best rendering path from the evidence.
- Include reproducible commands, inspected sizes, renderer versions, residual differences and skill observations in README.md. Record exact render paths, the recommended method and untested destinations per app. A batch sheet cannot replace individual inspection.

## Independent review handoff

Create one `build/Sculpted/<Batch>/<Batch>-review.zip` per submission. Stage a fresh explicit file list outside the ZIP. Exclude stale output, earlier archives and blocked or already reviewed app folders.

- For each completed app include one `<App>/` folder with all five study files and compact labeled PNG proofs of the matched reference and reconstruction, actual small sizes, detail crops and amplified differences.
- At the root include a shared batch sheet, grayscale and simulated Dock comparisons in batch order. Include a manifest listing included apps and revisions, blocked apps with missing inputs or next actions, and any unchanged or pending siblings for context.
- Reopen the ZIP, test integrity, check exact membership against the manifest and file list, and compare each member byte for byte with the current inputs. Only then set included rows to Awaiting review.

Report the verified archive path and a concise handoff for Victor to send to ChatGPT, including each app’s recommended render path, residual issues and limitations. ChatGPT reviews each reconstruction independently. Stop for Victor’s decision on each app. Record decisions and follow-up in the review log. Review implies no promotion.

## Collection review

**All 18 designs passed individual and collection-wide artistic review.** The [collection audit](build/Sculpted/CollectionAudit/Audit.md) records the approved native framing.

## Optical sizing · Approved

Apply one uniform scale centered on the original canvas for Hai and Jiraiya (90%) and Trees (93%). The other 15 keep their native framing. No internal edits. The [original review](build/Sculpted/OpticalSizing/Sizing.md) is a local historical record. Run `python3 scripts/production.py` to reproduce final proofs and exports without that folder.

## Boundaries

During reconstruction leave the skill, approved `apps/` artwork, unrelated concepts, shipping repositories and baselines untouched. Do not commit, push or create branches without Victor’s explicit approval. Promotion and integration are separate tasks.

## Review log

Append one short entry per decision with app, revision or reference checksum, outcome and remaining actions.

- Logmap · SVG SHA-256 `993befca33f9` · Awaiting review. Verified [review ZIP](build/Sculpted/Logmap/Logmap-review.zip). Compare tile relief, log highlights and small-size separation with the reference and Alertmap. Victor to accept or request revisions.

- Logmap · SVG SHA-256 `993befca33f9` · Reviewed. Victor confirmed independent review passed. No revisions pending.
- Tracemap · SVG SHA-256 `4258529f2d3c` · Awaiting review. Verified [review ZIP](build/Sculpted/Tracemap/Tracemap-review.zip). Check curve continuity, node shadows and four-map optical sizing. Victor to accept or request revisions.
- Tracemap · SVG SHA-256 `4258529f2d3c` · Reviewed. Victor confirmed independent review passed. No revisions pending.
- Queries · SVG SHA-256 `4a56fcdc1dd8` · Awaiting review. Queries-Lens was supplied as Amber magnifier on charcoal card.png (`1dcf0d24e8b0`). Verified [review ZIP](build/Sculpted/Queries/Queries-review.zip). Review glass, rim reflections, grip and contact shadows alongside all five icons. Victor to accept or request revisions.
- Queries · SVG SHA-256 `4a56fcdc1dd8` · Reviewed following independent review of Query Lens. Preserve the approved stacked cards and magnifying glass. No revisions pending.

- Grooves · SVG SHA-256 `2df76b116c0b` · Awaiting review. Verified [Music ZIP](build/Sculpted/Music/Music-review.zip). Check pad channels, lamp glow and dial at small sizes. Victor to decide after independent review.
- Hues · SVG SHA-256 `31caaf16e95e` · Awaiting review. Verified [Music ZIP](build/Sculpted/Music/Music-review.zip). Approved fan supersedes the note. Check swatch overlaps, glow and silver pivot. Victor to decide after independent review.
- Bars · SVG SHA-256 `1c3bd8f47df2` · Awaiting review. Verified [Music ZIP](build/Sculpted/Music/Music-review.zip). Check crown glints and separation. The approved staircase reads as a generic chart at 16 and 32 px. Victor to decide after independent review.

- Grooves · SVG SHA-256 `2df76b116c0b` · Reviewed. Victor accepted after independent review. No revisions pending.
- Hues · SVG SHA-256 `31caaf16e95e` · Reviewed. Victor accepted after independent review. No revisions pending.
- Bars · SVG SHA-256 `1c3bd8f47df2` · Reviewed. Victor accepted after independent review. No revisions pending.
- Dashi · PNG SHA-256 `e48e3a34ee0d` · Victor approved reconstruction. Preserve master framing for review.
- Toraku · PNG SHA-256 `f985ae6c1486` · Victor approved reconstruction. Preserve master framing for review.
- Framed · PNG SHA-256 `e8479e2ddcae` · Victor approved reconstruction. Preserve master framing for review.

- Dashi · SVG SHA-256 `a971757c6aaf` · Awaiting review. Verified [Instruments ZIP](build/Sculpted/Instruments/Instruments-review.zip). Check eight segments, pointer and brushed hub. Victor to decide after independent review.
- Toraku · SVG SHA-256 `f7537cc67669` · Awaiting review. Verified [Instruments ZIP](build/Sculpted/Instruments/Instruments-review.zip). Check crown, pusher and elapsed sector beside Dashi in grayscale. Victor to decide after independent review.
- Framed · SVG SHA-256 `671bf16d0ba9` · Awaiting review. Verified [Instruments ZIP](build/Sculpted/Instruments/Instruments-review.zip). Check continuous ivory crossings and orange opening. Victor to decide after independent review.

- Dashi · SVG SHA-256 `a971757c6aaf` · Reviewed. Victor accepted after independent review. No revisions pending.
- Toraku · SVG SHA-256 `f7537cc67669` · Reviewed. Victor accepted after independent review. No revisions pending.
- Framed · SVG SHA-256 `671bf16d0ba9` · Victor requested less lift after independent review. [Shadow comparison](build/Sculpted/Framed/shadow-review/Comparison.png) with A `8a6a174168f5` and B `5b0dc6b2ed4d`. Master unchanged. Await Victor’s choice before adoption and a fresh handoff.

- Framed · SVG SHA-256 `5b0dc6b2ed4d` · Reviewed. Victor approved [alternative B](build/Sculpted/Framed/shadow-review/Framed-shadows.zip) as the sculpted master. No revisions pending.

- Framed · SVG SHA-256 `5b0dc6b2ed4d` · Victor clarified that the separate shadow refinement remains pending. Leave B untouched during Objects.

- Framed · SVG SHA-256 `5b0dc6b2ed4d` · Reviewed. Victor confirmed the current B master. Artwork unchanged.

At 128 px Dashi measures 109 × 109, Toraku 104 × 107 and Framed 111 × 113. Preserve native framing and revisit Toraku’s smaller footprint and Framed’s greater weight during final optical sizing.

- GrandReveal · SVG SHA-256 `06bb90680771` · Awaiting review. Verified [Objects ZIP](build/Sculpted/Objects/Objects-review.zip). Check rail contact and 16/32 px tripod separation. Victor to decide after independent review.
- Maruko · SVG SHA-256 `f7019102efad` · Awaiting review. Verified [Objects ZIP](build/Sculpted/Objects/Objects-review.zip). Check fold, page edges and bookmark shadow. Victor to decide after independent review.
- Trees · SVG SHA-256 `32a3cc49b241` · Awaiting review. Verified [Objects ZIP](build/Sculpted/Objects/Objects-review.zip). Check registered Commit Stack, lower contact and amber gap. Victor to decide after independent review.

- GrandReveal · SVG SHA-256 `06bb90680771` · Reviewed. Victor accepted the revision in `673d7f9`. No revisions pending.
- Maruko · SVG SHA-256 `f7019102efad` · Reviewed. Victor accepted the revision in `673d7f9`. No revisions pending.
- Trees · SVG SHA-256 `32a3cc49b241` · Reviewed. Victor accepted the revision in `673d7f9`. No revisions pending.

- Hai · SVG SHA-256 `8673cfdb6ef9` · Awaiting review. Verified [Characters ZIP](build/Sculpted/Characters/Characters-review.zip). Compare the socket shading, smile and tongue highlight. Victor to decide after independent review.
- Jiraiya · SVG SHA-256 `8bc779ecebb2` · Awaiting review. Verified [Characters ZIP](build/Sculpted/Characters/Characters-review.zip). Check the closed eyes, temple curl, moustache, beard and garment crop alongside Kakashi. Victor to decide after independent review.

- Hai · SVG SHA-256 `8673cfdb6ef9` · Reviewed. Victor confirmed individual artistic approval.
- Jiraiya · SVG SHA-256 `8bc779ecebb2` · Reviewed. Victor confirmed individual artistic approval.
- Collection · [18 accepted revisions](build/Sculpted/CollectionAudit/sources.json) at `04d821f` · Audit complete. Pending independent collection review and Victor’s decision on any proposed sizing tests. No promotion.

- Collection · Audit revisions at `04d821f` · Victor confirmed all 18 passed collection-wide artistic review.
- Optical sizing · Hai `8673cfdb6ef9` and Jiraiya `8bc779ecebb2` at 90%, Trees `32a3cc49b241` at 93% · Verified [review ZIP](build/Sculpted/OpticalSizing/OpticalSizing-review.zip). Await independent review and Victor’s decision. Masters unchanged.

- Freeze · Victor confirmed independent approval of the optical proofs. All 18 SVGs, references and study files are frozen. Export preparation authorized. Alertmap, Jiraiya and Trees await pilot approval.
- Integration · All 18 app repositories received the production exports in their “New icons.” commits on 24 December 2026. Sixteen were then refitted to Apple’s icon grid. GrandReveal was refitted the same way on 25 December. Logmap already fits the grid and still matches its export. No approvals pending.

## Observability family

[Five-icon comparison](build/Sculpted/Queries/family.png) · [Consolidated skill recommendations](concepts/Sculpted/Queries/README.md#consolidated-skill-recommendations)

Queries retains its larger approved footprint. The diagonal magnifier separates its ivory lines from Logmap’s lime bars even in grayscale. The reusable findings are recorded in the skill references.
