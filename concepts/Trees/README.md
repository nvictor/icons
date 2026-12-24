# Trees · Commit Stack

[Editable SVG](CommitStack/icon.svg) · [Brief](CommitStack/icon.json) · [Skill feedback](SKILL-NOTES.md)

The supplied Emerald Commit Stack Icon.png governs the artwork. The face occupies 896 px at 1024 px, aligned to the approved collection. The white background in the supplied PNG is excluded. The SVG uses editable curves, gradient fills and stepped translucent strokes for contact shadows. No external assets are required.

Run from the icons root with Xcode and Python 3 with Pillow.

```sh
python3 concepts/Trees/review.py "$HOME/Downloads/Emerald Commit Stack Icon.png"
```

Outputs are in build/CommitStack. The comparison aligns the visible faces. The small-size reference uses the same transparent-margin dimensions on white as the export. The reference is only used for comparison.

The icon directory contains seven direct AppKit renders. Trees.icns and Assets.xcassets use reductions of the 1024 px render at 16 and 32 px and direct rendering elsewhere. The ten Mac slots are round-tripped with iconutil. The staging catalog is compiled with actool for macOS 15.5. Trees-Commit-Stack.zip includes the editable pair, the ICNS and the catalog. No application target is updated.
