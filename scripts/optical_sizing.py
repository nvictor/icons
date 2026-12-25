"""Rebuild native and approved Sculpted proofs. Run on macOS with Swift and Pillow."""
import csv
import hashlib
import json
import subprocess
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "concepts/Sculpted"
CONFIG = ROOT / "production"
OUT = ROOT / "build/Production/review"
config = json.loads((CONFIG / "collection.json").read_text())
NAMES = config["order"]
SCALES = config["centeredPercent"]
if not __debug__ or config["defaultPercent"] != 100 or not SCALES.keys() <= set(NAMES):
    raise ValueError("Use normal Python and check the native scale and overrides")
SIZES = (1024, 512, 256, 128, 64, 48, 32, 16)
STATES = ("Before", "After")


def snapshot():
    return {str(p.relative_to(SOURCE)): hashlib.sha256(p.read_bytes()).hexdigest()
            for name in NAMES for p in (SOURCE / name).iterdir() if p.is_file()}


def scaled_copy(name):
    svg = (SOURCE / name / "icon.svg").read_text()
    x, y, width, height = map(int, ElementTree.fromstring(svg).get("viewBox").split())
    assert x == y == 0 and 0 < SCALES[name] < 100
    assert width == height and svg.count("</defs>") == svg.count("</svg>") == 1
    pct = SCALES[name]
    pad = width * (100 - pct) / 200
    group = f'<g transform="translate({pad} {pad}) scale({pct / 100})">'
    copy = OUT / "copies" / name / "icon.svg"
    copy.parent.mkdir(parents=True, exist_ok=True)
    copy.write_text(svg.replace("</defs>", "</defs>\n" + group).replace("</svg>", "</g>\n</svg>"))
    return copy


def master(state, name):
    return OUT / state / "build" / name / "icon/2508.png"


def render():
    OUT.mkdir(parents=True, exist_ok=True)
    initial = snapshot()
    assert initial == json.loads((CONFIG / "sources.json").read_text())
    swift = (ROOT / "scripts/render.swift").read_text()
    sizes = "[1024,512,256,128,64,32,16]"
    assert swift.count(sizes) == 1
    (OUT / "render.swift").write_text(swift.replace(sizes, "[2508]"))
    subprocess.run(["swiftc", "-module-cache-path", "cache", "render.swift", "-o", "render"],
                   cwd=OUT, check=True)
    for state, names in zip(STATES, (NAMES, SCALES)):
        (OUT / state).mkdir(exist_ok=True)
        for name in names:
            src = scaled_copy(name) if state == "After" else SOURCE / name / "icon.svg"
            subprocess.run([OUT / "render", src], cwd=OUT / state, check=True)
            print(state, name, flush=True)
    assert initial == snapshot()
    (OUT / "sources.json").write_text(json.dumps(initial, indent=2))


def measure(image, state, name):
    n = image.width
    assert image.size == (n, n)
    alpha = image.getchannel("A")
    left, top, right, bottom = alpha.point(lambda a: 255 if a >= 128 else 0).getbbox()
    edge = max(alpha.crop(box).getextrema()[1] for box in
               [(0, 0, n, 1), (0, 0, 1, n), (0, n-1, n, n), (n-1, 0, n, n)])
    assert edge == 0 if n == 2508 else state == "Before" or edge < 128
    return dict(name=name, state=state, px=n, width=right-left, height=bottom-top,
                left=left, top=top, right=n-right, bottom=n-bottom,
                solid_pct=round(100 * sum(alpha.histogram()[128:]) / n**2, 2),
                alpha_box=" ".join(map(str, alpha.getbbox())), edge_max=edge)


def collect():
    hashes = json.loads((CONFIG / "masters.json").read_text())
    assert set(SCALES) == {n for n in hashes if "approved" in hashes[n]}
    pixels = json.loads((CONFIG / "pixels.json").read_text())
    assert set(hashes) == set(pixels) == set(NAMES) and len(set(NAMES)) == len(NAMES)
    rows, images = [], {}
    for name in NAMES:
        for state in STATES:
            key = state if name in SCALES else "Before"
            full = Image.open(master(key, name)).convert("RGBA")
            assert full.size == (2508, 2508)
            if key == state:
                expected = hashes[name]["native" if state == "Before" else "approved"]
                assert hashlib.sha256(full.tobytes()).hexdigest() == expected, (name, state)
            rows.append(measure(full, state, name))
            premult = full.convert("RGBa")
            for n in SIZES:
                if key == state:
                    image = premult.resize((n, n), Image.Resampling.LANCZOS).convert("RGBA")
                else:
                    image = images[key, name, n]
                if state == "After":
                    assert hashlib.sha256(image.tobytes()).hexdigest() == pixels[name][str(n)], (name, n)
                images[state, name, n] = image
                rows.append(measure(image, state, name))
    with (OUT / "measurements.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    return images


def sheets(images):
    files = []
    for theme, bg, ink, tray in [("light", "#f3f4f6", "#242932", "#dce2ea"),
                                 ("dark", "#191d25", "#e6ebf4", "#303947")]:
        def label(x, y, value, size=14, anchor="mm"):
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", size)
            ImageDraw.Draw(canvas).text((x, y), value, ink, font, anchor=anchor)

        def put(state, name, n, x, y):
            icon = images[state, name, n]
            canvas.paste(icon, (x, y), icon)

        def save(stem):
            path = OUT / f"{stem}-{theme}.png"
            canvas.save(path)
            files.append(path)

        for n in (256, 128):
            for state in STATES:
                dx, dy = n + 24, n + 50
                canvas = Image.new("RGB", (6*dx+24, ((len(NAMES)+5)//6)*dy+60), bg)
                label(24, 24, f"{'Production' if state == 'After' else state}   /   Sculpted    ·    {n} px", 18, "lm")
                for i, name in enumerate(NAMES):
                    x, y = 24 + i%6*dx, 60 + i//6*dy
                    put(state, name, n, x, y)
                    label(x+n//2, y+n+16, name)
                save(f"collection-{n}-{state.lower()}")

        canvas = Image.new("RGB", (900, 612), bg)
        for i, (name, pct) in enumerate(SCALES.items()):
            x = 22 + i*300
            label(x+128, 26, f"{name}    ·    100% to {pct}%", 17)
            for j, state in enumerate(STATES):
                put(state, name, 256, x, 48+j*288)
        save("focus-256")

        neighbors = ["GrandReveal", "Hai", "Maruko", "Trees", "Jiraiya", "Kakashi"]
        canvas = Image.new("RGB", (974, 382), bg)
        for i, name in enumerate(neighbors):
            x = 110 + i*144
            label(x+64, 26, name)
            for j, state in enumerate(STATES):
                y = 50 + j*160
                if i == 0:
                    label(52, y+64, state, 16)
                put(state, name, 128, x, y)
        save("neighbors-128")

        for n in (64, 48, 32, 16):
            pitch = n + 9
            canvas = Image.new("RGB", (len(NAMES)*pitch+136, 2*n+116), bg)
            label(20, 21, f"Sculpted    /    {n} px    ·    Actual size", 15, "lm")
            for j, state in enumerate(STATES):
                y = 56 + j*(n+36)
                label(18, y+n//2, state, 14, "lm")
                ImageDraw.Draw(canvas).rounded_rectangle(
                    (86, y-12, canvas.width-16, y+n+11), radius=10+n//6, fill=tray)
                for i, name in enumerate(NAMES):
                    put(state, name, n, 108+i*pitch, y)
            save(f"dock-{n}" if n > 16 else "small-16")
    return files


if __name__ == "__main__":
    render()
    sheets(collect())
