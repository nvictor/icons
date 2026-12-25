"""Stage and verify macOS exports without touching application checkouts."""
import csv
import hashlib
import json
import shutil
import struct
import subprocess
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, __version__
from optical_sizing import CONFIG, NAMES, OUT, ROOT, SCALES, collect, render, sheets, snapshot

BUILD = OUT.parent
ASSETS = BUILD / "assets"
INFO = {"author": "xcode", "version": 1}
# Mac point size, then 1x and 2x ICNS resource types.
SLOTS = {16: ("is32", "ic11"), 32: ("il32", "ic12"), 128: ("ic07", "ic13"),
         256: ("ic08", "ic14"), 512: ("ic09", "ic10")}


def chunk(tag, data):
    return tag.encode("ascii") + struct.pack(">I", len(data) + 8) + data


def resource(tag, path):
    if tag not in ("is32", "il32"):
        return chunk(tag, path.read_bytes())
    # Legacy small 1x slots use planar straight RGB and a separate alpha mask.
    # Literal packets avoid iconutil's color conversion at translucent pixels.
    with Image.open(path) as image:
        r, g, b, alpha = image.split()
        rgb = bytearray()
        for plane in (r, g, b):
            data = plane.tobytes()
            for i in range(0, len(data), 128):
                packet = data[i:i+128]
                rgb.append(len(packet) - 1)
                rgb.extend(packet)
        return chunk(tag, rgb) + chunk(tag[1] + "8mk", alpha.tobytes())


def check_pixels(path, expected):
    with Image.open(path) as image:
        assert image.size == expected.size, path
        assert image.convert("RGBA").tobytes() == expected.tobytes(), path


def export(name, images):
    folder = ASSETS / name
    catalog = folder / "Assets.xcassets"
    dest = catalog / "AppIcon.appiconset"
    dest.mkdir(parents=True, exist_ok=True)
    (catalog / "Contents.json").write_text(json.dumps(dict(info=INFO)) + "\n")
    entries, body = [], bytearray()
    for pt, tags in SLOTS.items():
        for scale, tag in enumerate(tags, 1):
            filename = f"icon_{pt}x{pt}{'@2x' if scale == 2 else ''}.png"
            path = dest / filename
            images["After", name, pt*scale].save(path)
            entries.append(dict(idiom="mac", size=f"{pt}x{pt}", scale=f"{scale}x", filename=filename))
            body.extend(resource(tag, path))
    contents = dest / "Contents.json"
    contents.write_text(json.dumps(dict(images=entries, info=INFO), indent=2) + "\n")
    icns = folder / "AppIcon.icns"
    icns.write_bytes(chunk("icns", body))
    with TemporaryDirectory(dir=BUILD) as tmp:
        decoded = Path(tmp) / "decoded.iconset"
        subprocess.run(["iconutil", "-c", "iconset", icns, "-o", decoded], check=True)
        slots = json.loads(contents.read_text())["images"]
        assert len(slots) == 10
        assert {p.name for p in decoded.glob("*.png")} == {s["filename"] for s in slots}
        for slot in slots:
            size = int(slot["size"].split("x")[0]) * int(slot["scale"][0])
            for base in (dest, decoded):
                check_pixels(base / slot["filename"], images["After", name, size])
        compiled = Path(tmp) / "compiled"
        subprocess.run(["bash", ROOT / "scripts/compile.sh", catalog, compiled], check=True)
        assert (compiled / "Assets.car").stat().st_size
        with Image.open(compiled / "master.png") as fallback:
            assert fallback.convert("RGBA").getbbox()
    print(name, "verified", flush=True)


def report():
    with (OUT / "measurements.csv").open() as f:
        rows = {(r["name"], int(r["px"])): r for r in csv.DictReader(f) if r["state"] == "After"}
    versions = [subprocess.check_output(cmd, text=True).strip().replace("\n", " ")
                for cmd in (["sw_vers", "-productVersion"], ["sw_vers", "-buildVersion"],
                            ["xcodebuild", "-version"], ["swiftc", "--version"])]
    lines = [
        "# Sculpted production verification", "",
        f"macOS {versions[0]} ({versions[1]}) · {versions[2]} · {versions[3]} · Pillow {__version__}", "",
        f"All {len(NAMES)} icons passed. Source files match sources.json. Each native 2508 px "
        "AppKit device RGB render matches the approved audit RGBA digest. Centered overrides "
        "also match the approved optical masters. Each size uses one independent premultiplied "
        "Lanczos reduction, then straight RGBA. All reductions match the frozen pixel hashes. The 48 px row is for review only.", "",
        "Each catalog compiled with actool for macOS 14 and its fallback decoded. All ten Mac "
        "catalog slots and ten standalone ICNS slots decoded by iconutil match the expected "
        "RGBA pixels at 16, 32, 64, 128, 256, 512 and 1024 px. See assets.sha256 for file hashes.", "",
        "Master borders have zero alpha. No half-alpha contour touches a reduced edge. "
        "Faint sampling fringes remain intact. The table uses alpha ≥128 at 128 px and "
        "maximum border alpha out of 255 at 16 px. See measurements.csv for all sizes.", "",
        "| App | Scale | Solid box | Coverage | 16 px edge |",
        "|---|---:|---:|---:|---:|"]
    for name in NAMES:
        r = rows[name, 128]
        lines.append(f"| {name} | {SCALES.get(name, 100)}% | {r['width']} × {r['height']} "
                     f"| {r['solid_pct']}% | {rows[name, 16]['edge_max']} |")
    lines += ["", "The upper comparison row shows native artwork, the lower shows production. "
              "Dock views are simulations. Compiled fallbacks can omit sizes. App selection, "
              "installed appearance, alternate renderers and Composer effects remain untested."]
    path = OUT / "Validation.md"
    path.write_text("\n".join(lines) + "\n")
    return path


def handoff(proofs):
    assert snapshot() == json.loads((CONFIG / "sources.json").read_text())
    inventory = OUT / "assets.sha256"
    files = sorted(p for p in ASSETS.rglob("*") if p.is_file() and p.name != ".DS_Store")
    assert len(files) == len(NAMES) * 13
    inventory.write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(BUILD)}\n"
                                 for p in files))
    gallery = ROOT / "Gallery.png"
    shutil.copyfile(OUT / "collection-256-after-light.png", gallery)
    members = [gallery, report(), inventory, OUT / "measurements.csv",
               CONFIG / "collection.json", CONFIG / "masters.json", CONFIG / "sources.json",
               CONFIG / "pixels.json",
               *(p for p in proofs if p.name != "collection-256-after-light.png")]
    archive = BUILD / "Sculpted-review.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for p in members:
            z.write(p, p.name)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None and z.namelist() == [p.name for p in members]
        assert all(z.read(p.name) == p.read_bytes() for p in members)
    print(archive)


if __name__ == "__main__":
    render()
    images = collect()
    for name in NAMES:
        export(name, images)
    handoff(sheets(images))
