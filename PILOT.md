# Application integration pilot

**Integrated.** On 24 December 2026 all 18 app repositories received the production exports, each in a commit titled “New icons.” Later that day 16 of them replaced those PNGs in “Fit the app icon to Apple's icon grid”, so their icons no longer match `build/Production` byte for byte. GrandReveal was refitted the same way on 25 December. Logmap already fits the grid and still matches. Jiraiya also removed its unused `AppIcon.icon`.

The refit scales the art uniformly until its tile covers 824 × 824 px on the 1024 px canvas, centers it on the tile and clips it with one mask shared by the apps. Edge colors fill the corners where the tile is rounder than the mask. Copying from `build/Production` again would undo it.

The rest of this document is the original pilot plan, kept for reference. Paths below are relative to each app repository. The source for each replacement is `~/Developer/icons/build/Production/assets/<App>/Assets.xcassets/AppIcon.appiconset/`. Copy only this set. Keep the receiving catalog, accent colors, app settings and bundle identifier. Do not add the standalone ICNS as a competing resource.

## Packaging survey

Fourteen of the 18 repositories have a Mac AppIcon set. Bars, Grooves and Hues also have iOS entries in that set. Preserve all non-Mac slots and appearance variants when merging those later. Alertmap, Clustermap, Logmap and Tracemap have Composer packages alone. Jiraiya has both formats. A precomposed catalog avoids reapplying lighting and masks to frozen art. A change from layered to precomposed artwork can affect system appearance variants and requires installed review.

## Proposed changes in test order

Start each pilot from a recorded revision. Save byte-for-byte copies of the affected files, including any local edits, outside the target. Verify the production checksum list first. Stop on a mismatch and resolve it before advancing.

1. **Trees, 93%.** The Trees folder belongs to the target in `Trees/Trees.xcodeproj/project.xcproj`. Replace the ten named PNGs in `Trees/Trees/Assets.xcassets/AppIcon.appiconset/`. Keep Contents.json. Its ten mappings already match production. Keep the white line, amber node and green perimeter legible on charcoal. Check the narrow bottom margin at 128 px.
2. **Jiraiya, 90%.** Replace the ten PNGs in `Jiraiya/Jiraiya/Assets.xcassets/AppIcon.appiconset/` and keep Contents.json. Its ten mappings also match production. Keep `Jiraiya/Jiraiya/AppIcon.icon` and the docs copy untouched. Preserve the AppIcon.icon membership exception in `Jiraiya/Jiraiya.xcodeproj/project.pbxproj` and the include-all-app-icons setting for Debug and Release. Verify the closed eyes, hair, beard and shoulder crop. Confirm the catalog wins selection.
3. **Alertmap, 100%.** The folder reference in `Alertmap/Alertmap.xcodeproj/project.xcproj` includes the whole Alertmap source folder. Move `Alertmap/Alertmap/AppIcon.icon` intact outside that folder to `docs/Original-Alertmap-AppIcon.icon` after checking the destination is free. Add the complete production set under `Alertmap/Alertmap/Assets.xcassets/AppIcon.appiconset/`. Keep the folder membership and AppIcon setting. Confirm only one AppIcon input reaches actool. Compare the bell, clapper and tile seams against the production proof and check for extra masking.

All three projects select `ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon` and target macOS 15.5. No project or Info.plist edits are expected.

## Verify after authorization

Run from the chosen repository root, changing APP for each pilot. Use a fresh derived data directory for each run.

```sh
APP=Trees
WORK=$(mktemp -d)
for CONFIG in Debug Release; do
  xcodebuild -project "$APP/$APP.xcodeproj" -scheme "$APP" \
    -configuration "$CONFIG" -destination 'platform=macOS' \
    -derivedDataPath "$WORK" CODE_SIGNING_ALLOWED=NO build || exit 1
  CONTENTS="$WORK/Build/Products/$CONFIG/$APP.app/Contents"
  plutil -p "$CONTENTS/Info.plist" | grep CFBundleIcon
  xcrun assetutil --info "$CONTENTS/Resources/Assets.car" > "$WORK/$CONFIG.json"
  iconutil -c iconset "$CONTENTS/Resources/AppIcon.icns" -o "$WORK/$CONFIG.iconset" || exit 1
done
```

Inspect compiler inputs and warnings, plist values, catalog renditions and decoded fallback. Compare available sizes on black and white against the staged PNGs. A fallback may expose only some sizes. Investigate any unexpected crop, stale art, tint or contrast loss. Check a locally signed build in Finder and the Dock at small and magnified sizes on light and dark desktops, including supported appearance variants. Compare with production neighbors at 32, 48 and 64 px. Record screenshots and the tested OS. Recheck the diff for unrelated files.

## Roll back one app

Restore Trees or Jiraiya’s saved appiconset including its original manifest. For Alertmap, move the newly added set outside the target and return the preserved Composer package to its exact original path. Verify restored bytes and target membership. Rebuild in fresh derived data and confirm the old icon in the built resources, Finder and Dock. Leave unrelated work untouched.
