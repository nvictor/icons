# Sculpted macOS icons

Work in ~/Developer/icons. Read applicable AGENTS.md instructions and use $macos-icon-creator from ~/Developer/skills. This plan tracks concept review. Shipping changes require separate authorization.

## One icon per run

1. Read the queue and inspect the working tree. Resume any active row first. Otherwise take the first queued row. Never skip a blocked row or start a second icon in the same run.
2. If the row is awaiting review, stop unless Victor supplies review feedback or approval. For requested revisions, address the feedback on that icon and resubmit. On explicit approval, mark it Reviewed. Only start the next row if Victor also asks to continue.
3. Use the approved standalone PNG supplied by Victor or already recorded for this row. Confirm its identity before opening older artwork. If absent or ambiguous, report which reference is needed and stop. The queue describes intent only. Never substitute a gallery thumbnail, legacy artwork or a sibling icon for the approved reference.
4. Set the row to In progress. Work only in concepts/Sculpted/<App>/ and the corresponding ignored build/Sculpted/<App>/ directory. Update this plan for status and review notes. Preserve unrelated work and inspect existing files before writing.
5. Follow the reconstruction and verification steps below. Set the row to Awaiting review only when the review package is ready. Report any limitations and stop. If blocked, leave it In progress with the next action recorded.

## Reviewed studies

Keep these as examples. Review status does not mean installed or promoted.

- [Alertmap](concepts/Sculpted/Alertmap/) covers raised tiles, recessed seams and cast shadows.
- [Mermaido](concepts/Sculpted/Mermaido/) covers organic curves, translucency and overlapping waves.
- [Kakashi](concepts/Sculpted/Kakashi/) covers facial expression, layered hair and fabric.
- [Clustermap](concepts/Sculpted/Clustermap/) covers shared family styling, three-plane lighting and narrow ridges.

## Queue

The direction column guides reference selection. The approved standalone image governs reconstruction. Confirm design choices for apps without a dedicated mockup before drawing.

| App | Status | Direction or review focus |
|---|---|---|
| Logmap | Reviewed | Three raised lime log lines of decreasing length on a deep green treemap. Compare with Alertmap. |
| Tracemap | Reviewed | Lavender trace crossing purple tiles with bright span nodes. Preserve the curve at small sizes. |
| Queries | Awaiting review | Queries-Lens supersedes earlier concepts and the mint display. Stacked charcoal and amber cards, metallic magnifier, translucent glass, three ivory lines and a sculpted amber handle. |
| Grooves | Queued | Tactile four-pad drum machine with colored pads and a compact control strip. |
| Hues | Queued | Confirm the musical symbol and spectrum treatment from the approved reference. |
| Bars | Queued | Colored section bars. Check separation from generic charts and Hues. |
| Dashi | Queued | Segmented blue gauge and dimensional needle in a navy housing. |
| Framed | Queued | Raised ivory crop tool on orange. Preserve crossings and rounded terminals. |
| GrandReveal | Queued | Physical projection screen, play mark and stand. Check thin supports. |
| Toraku | Queued | Violet stopwatch with a legible elapsed sector. Check crown and side button. |
| Hai | Queued | Expressive blue face integrated into the tile. Preserve the approved expression. |
| Maruko | Queued | Open book and red bookmark. Check page curvature, spine and ribbon overlap. |
| Jiraiya | Queued | Sage portrait. Check expression, flowing white hair and garment crop alongside Kakashi. |
| Trees | Queued | Green Commit Stack with amber center. Inspect concepts/Trees/CommitStack/ after confirming the reference. Reuse faithful work in the new concept directory. Preserve the existing study. |

## Reconstruction

- Use Reconstruct mode. Preserve original bytes in reference.png and record the checksum, dimensions, alpha bounds and inferred geometry in README.md. Keep the original framing for comparisons.
- Apply the skill's staged workflow. Read relevant material guidance and the nearest study. Match silhouette, overlap, lighting, color and material depth. Compare at each stage and correct visible departures.
- Produce a self-contained editable icon.svg and matching icon.json. Validate the brief against the skill schema. Check for unresolved references, duplicate IDs, embedded images and clipping defects. Avoid bitmap tracing and raster substitutes.
- Keep review.py and README.md consistent with the existing studies. Reuse shared tools where suitable. Never relax approved collection checks to accommodate a proposal.

## Verification

- Render at 16, 32, 64, 128, 256, 512 and 1024 px. Compare direct SVG renders with reductions from the original canvas and a fresh vector render at twice its dimensions. Use a single alpha-aware Lanczos reduction per target. Skip enlargement.
- Inspect matching crops, full compositions, amplified differences on light and dark backgrounds, grayscale, actual-size strips and the simulated Dock. Compare against reviewed siblings. Check the intended macOS renderer where available and label unverified paths.
- Check for stippling, hollow shadow bands, fading highlights and gaps at intersecting surfaces. Distinguish faint resampling fringes from clipped contours. Select the best rendering path from the evidence.
- Include reproducible commands, inspected sizes, renderer versions, residual differences and skill observations in README.md. After Queries, summarize observability findings for Victor without editing the skill.

## Independent review handoff

Create build/Sculpted/<App>/<App>-review.zip outside its own input list. Include reference.png, icon.svg, icon.json, README.md, review.py and a compact set of labeled comparison PNGs covering matched reference and reconstruction, small sizes, detail crops, difference maps and family context. Keep generated files out of tracked source. Verify the archive opens and contains the current revision.

Report the app, archive path, recommended export method, outstanding issues and a concise handoff for Victor to send to ChatGPT. A local commit is unnecessary for ZIP review. If Victor independently pushes the concept, provide the GitHub path and revision instead.

ChatGPT reviews each reconstruction independently. Victor decides whether to accept it or request changes. Record the decision and any follow-up beside the relevant entry or in a short review log below.

## Boundaries

Do not change the skill, approved apps/ artwork, other concepts, shipping repositories or baselines. Do not commit, push or create branches without Victor's explicit approval. Once all 18 are reviewed, report readiness for a separate collection-wide review. Promotion and integration are separate tasks.

## Review log

Append one short entry per decision with app, revision or reference checksum, outcome and remaining actions.

- Logmap · SVG SHA-256 `993befca33f9` · Awaiting review. Verified [review ZIP](build/Sculpted/Logmap/Logmap-review.zip). Compare tile relief, log highlights and small-size separation with the reference and Alertmap. Victor to accept or request revisions.

- Logmap · SVG SHA-256 `993befca33f9` · Reviewed. Victor confirmed independent review passed. No revisions pending.
- Tracemap · SVG SHA-256 `4258529f2d3c` · Awaiting review. Verified [review ZIP](build/Sculpted/Tracemap/Tracemap-review.zip). Check curve continuity, node shadows and four-map optical sizing. Victor to accept or request revisions.
- Tracemap · SVG SHA-256 `4258529f2d3c` · Reviewed. Victor confirmed independent review passed. No revisions pending.
- Queries · SVG SHA-256 `4a56fcdc1dd8` · Awaiting review. Queries-Lens was supplied as Amber magnifier on charcoal card.png (`1dcf0d24e8b0`). Verified [review ZIP](build/Sculpted/Queries/Queries-review.zip). Review glass, rim reflections, grip and contact shadows alongside all five icons. Victor to accept or request revisions.

## Observability family

[Five-icon comparison](build/Sculpted/Queries/family.png) · [Consolidated skill recommendations](concepts/Sculpted/Queries/README.md#consolidated-skill-recommendations)

Queries retains its larger approved footprint. The diagonal magnifier separates its ivory lines from Logmap’s lime bars even in grayscale. For a future skill revision, distinguish connected coverage from noise, sample shadow recovery on each surface, check every arm of a junction, document paired glass and metal reflections and standardize the family sheet. Skill unchanged.
