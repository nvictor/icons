"""Prepare self-contained Mac catalogs and full-size ICNS files in build/native."""
from pathlib import Path
import argparse
import json
import shutil
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image
from collection import apps, build, sizes, validate, verify

parser = argparse.ArgumentParser()
parser.add_argument('--appkit', action='store_true', help='Use direct renders in a separate test directory')
args = parser.parse_args()
validate()
for app in apps:
    src = build / app / ('icon' if args.appkit else 'approved')
    out = build / ('native-appkit' if args.appkit else 'native') / app
    catalog = out / 'Assets.xcassets'
    dest = catalog / 'AppIcon.appiconset'
    dest.mkdir(parents=True, exist_ok=True)
    info = dict(author='xcode', version=1)
    (catalog / 'Contents.json').write_text(json.dumps(dict(info=info)) + '\n')
    images = []
    with TemporaryDirectory() as temp:
        iconset = Path(temp) / 'AppIcon.iconset'
        iconset.mkdir()
        for size in sizes:
            file = f'{size}.png'
            if not args.appkit:
                if size == 512:
                    with Image.open(src / '1024.png') as master, Image.open(src / file) as half:
                        expected = master.convert('RGBA').resize((512,512), Image.Resampling.LANCZOS)
                        if expected.tobytes() != half.convert('RGBA').tobytes():
                            raise ValueError(f'{app}: unexpected resized master')
                else:
                    name = app.lower()
                    member = f'icons/png/{name}.png' if size == 1024 else f'proof/{name}-{size}.png'
                    verify((src / file).read_bytes(), app, member)
            with Image.open(src / file) as im:
                if im.size != (size, size) or not im.getbbox():
                    raise ValueError(f'{app}: invalid {file}')
            shutil.copyfile(src / file, dest / file)
        for pt in (16, 32, 128, 256, 512):
            for scale in (1, 2):
                file = f'{pt * scale}.png'
                suffix = '@2x' if scale == 2 else ''
                shutil.copyfile(dest / file, iconset / f'icon_{pt}x{pt}{suffix}.png')
                images.append(dict(idiom='mac', size=f'{pt}x{pt}', scale=f'{scale}x', filename=file))
        (dest / 'Contents.json').write_text(json.dumps(dict(images=images, info=info), indent=2)+'\n')
        icns = out / 'AppIcon.icns'
        subprocess.run(['iconutil','-c','icns',iconset,'-o',icns], check=True)
        decoded = Path(temp) / 'decoded.iconset'
        subprocess.run(['iconutil','-c','iconset',icns,'-o',decoded], check=True)
        for original in iconset.glob('*.png'):
            with Image.open(original) as source, Image.open(decoded / original.name) as result:
                if result.size != source.size or not result.convert('RGBA').getbbox():
                    raise ValueError(f'{app}: invalid ICNS slot {original.name}')
    subprocess.run(['bash','scripts/compile.sh',catalog,build/app/('compiled-appkit' if args.appkit else 'compiled')],check=True)
    print(app, flush=True)
