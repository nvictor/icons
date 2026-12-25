# MacIcons.zip archive

Historical workflow only. Run commands from the repository root. See [Sculpted](../README.md) for current exports.

![The 17 approved designs rendered with AppKit](Gallery.png)

The editable sources are the approved MacIcons.zip collection. See [design and review notes](../REVIEW.md).

## Layout

- `apps/<App>/icon.svg` and `icon.json` are the supplied artwork and brief. The checksums in `baseline.json` identify the approved files and raster proofs. Keep proposed visual changes separate until approved.
- `apps/<App>/original/` preserves prior artwork. This includes the twelve SVG and brief pairs from nvictor/skills at e1c09ba1d7f9c5d085cd6a46ff414fda8a7ab155, the Queries SVG, five original Composer packages and app comparison PNGs.
- `scripts/` contains the renderer, checks, gallery generator and Mac export tools. The original gallery is preserved here. Regeneration writes `build/legacy-gallery.png`. All other generated output stays under ignored `build/`.

## Reproduce

From the repository root on macOS with Xcode, Python 3 and Pillow, run the following. Set PY to a Python with Pillow if necessary.

```sh
PY="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"
"$PY" scripts/review.py --archive "$HOME/Downloads/MacIcons.zip"
"$PY" scripts/stage.py
"$PY" scripts/gallery.py --proofs
```

The archive provides the exact Inkscape exports. Each member is verified before use. The native catalogs use the supplied 16, 32, 64, 128, 256 and 1024 px PNGs. The 512 px image is a Lanczos reduction of the supplied 1024 px PNG. AppKit renders the SVGs independently at all seven sizes for comparison.

To work from the repository alone, use the following. The AppKit test assets go to a separate directory so they cannot replace the reference exports.

```sh
"$PY" scripts/review.py
"$PY" scripts/stage.py --appkit
"$PY" scripts/gallery.py
```

## Outputs

- `build/native/<App>/` contains a standalone AppIcon.icns and Assets.xcassets with ten macOS entries using seven unique PNGs. The script decodes each ICNS with iconutil, checks the ten slots and compiles each catalog with actool targeting macOS 14. AppKit-only tests use `build/native-appkit/`.
- `build/validation.csv` records raster dimensions via size, alpha bounds and, in archive mode, mean and peak channel differences on black and white backgrounds.
- `build/exports.png` repeats three rows per group in proof mode. Read them as supplied reference, AppKit render and Xcode ICNS preview. The last is a 256 px fallback scaled for comparison.
- `build/compare-{16,32,64}.png` shows actual sizes. In proof mode the top row is supplied and the bottom row is AppKit. Also see light.png, dark.png, their grayscale variants, large.png, details.png (512 and 1024 px crops), dock.png and history.png (historical artwork above approved designs).

These are staged macOS assets. The precomposed art retains its original mask, margins, shading and colors. The export does not add Icon Composer effects, edit an application target or include iOS resources.
