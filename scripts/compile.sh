#!/bin/bash
set -eu
src=$1
out=$2
mkdir -p "$out"
xcrun actool "$src" --compile "$out" --platform macosx --target-device mac --minimum-deployment-target 14.0 --app-icon AppIcon --output-partial-info-plist "$out/info.plist" >"$out/compile.log" 2>&1 || { tail -20 "$out/compile.log"; exit 1; }
sips -s format png "$out/AppIcon.icns" --out "$out/master.png" >/dev/null
