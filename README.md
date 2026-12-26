# Sculpted macOS icons

All 18 icons passed individual, collection and optical review. The artwork is frozen. All 18 apps use it. See the [integration record](PILOT.md).

![Approved production gallery at 256 px per icon](Gallery.png)

## Source of truth

- [concepts/Sculpted](concepts/Sculpted/) contains one folder per app. The approved standalone image is `reference.png`. The editable master is `icon.svg`, paired with `icon.json`, measurement notes and `review.py`. Keep original mattes and framing in the references.
- [production/collection.json](production/collection.json) sets gallery order and centered export percentages. Hai and Jiraiya use 90%, Trees uses 93%, and all 15 others use 100%. The exporter wraps the whole drawing once in a temporary SVG. For scale s and canvas center c, each point p becomes `c + s × (p − c)`. No fitting, cropping or shadow changes.
- [production/sources.json](production/sources.json) pins the 90 original files by SHA-256. [masters.json](production/masters.json) pins decoded 2508 px RGBA from the native audit and the three approved optical proofs. [pixels.json](production/pixels.json) pins raw RGBA for each target independently reduced from those approved masters. All digests use SHA-256.
- [scripts/optical_sizing.py](scripts/optical_sizing.py) handles rendering, comparisons and measurements. [scripts/production.py](scripts/production.py) packages and verifies assets. [PLAN.md](PLAN.md) records decisions.
- `build/Production/assets/<App>/` holds disposable production exports. `build/Production/review/` holds temporary copies, renders and validation. Earlier local reviews remain in `build/Sculpted/`. No previous build is required.
- [history](history/) preserves the earlier gallery and instructions. `apps/`, `baseline.json`, [REVIEW.md](REVIEW.md), the older scripts and other concept directories retain their historical roles.

## Regenerate and verify

From this directory on macOS with full Xcode selected, Swift, iconutil and Python 3.12 or later, run without Python optimization. The approved environment used macOS 27.3 (26C62), Swift 6.4.4, Xcode 27.3 and Pillow 13.0.0.

```sh
python3 -m venv build/venv
build/venv/bin/python -m pip install Pillow==13.0.0
build/venv/bin/python scripts/production.py
(cd build/Production && shasum -a 256 -c review/assets.sha256)
unzip -t build/Production/Sculpted-review.zip
```

For rendering and sizing comparisons alone, run `build/venv/bin/python scripts/optical_sizing.py`. Both commands render directly from the SVGs with AppKit NSImage in device RGB at 2508 px. Each target gets one Lanczos reduction in premultiplied RGBA before conversion to straight RGBA. The 48 px comparison is review-only.

The production command refreshes Gallery.png and writes each `Assets.xcassets/AppIcon.appiconset` with 1x and 2x slots for 16, 32, 128, 256 and 512 points. These cover 16, 32, 64, 128, 256, 512 and 1024 pixels. Each standalone `AppIcon.icns` preserves all ten slots. The two small 1x entries use planar RGB and separate alpha masks. The others embed PNGs.

The build checks source and pixel hashes, transparent master edges and solid clearance, decodes every catalog PNG and ICNS slot, compiles each catalog for macOS 14 and decodes its fallback. Read `build/Production/review/Validation.md` and `measurements.csv`. Inspect the ZIP’s light and dark sheets at actual size. A mismatch warrants checking the source, tool versions and renderer before changing any baseline. For an independent repeat, save the checksum list outside the output folder, rebuild and verify against that saved list.

## Add an icon

1. Keep a candidate outside the frozen inventory. Register its approved standalone reference and reconstruct at its original framing. Follow the five-file study layout and validate the brief against the macos-icon-creator schema.
2. Review fidelity, actual sizes and native family comparisons independently. Test any optical override on a copy. Record approvals and revision identities in PLAN.md.
3. Append the approved name to the order and add only explicitly approved scale overrides. Record the new study hashes and approved master and target digests from independently accepted proofs. Hash decoded images with `hashlib.sha256(image.convert("RGBA").tobytes()).hexdigest()`. Preserve existing entries.
4. Regenerate, confirm unchanged siblings, and review the gallery and archive before proposing app changes.
