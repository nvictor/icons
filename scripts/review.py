"""Render all SVGs independently and verify the supplied raster proofs."""
import argparse
import io
import subprocess
import zipfile
from pathlib import Path
from PIL import Image, ImageChops, ImageStat
from collection import apps, baseline, build, sizes, validate, verify

parser = argparse.ArgumentParser()
parser.add_argument('--archive', type=Path, help='MacIcons.zip for exact reference exports')
args = parser.parse_args()
validate()
subprocess.run(['swiftc','-module-cache-path','build/cache','scripts/render.swift','-o','build/render'],check=True)
subprocess.run(['build/render', *(Path('apps') / a / 'icon.svg' for a in apps)],check=True)

def matte(image, color):
    return Image.alpha_composite(Image.new('RGBA', image.size, color), image).convert('RGB')

rows = ['app,size,alpha_bounds,mean_rgb_delta,max_channel_delta']
for app in apps:
    ref = build / app / 'approved'
    ref.mkdir(exist_ok=True)
    if args.archive:
        with zipfile.ZipFile(args.archive) as z:
            for member in baseline[app]:
                data = z.read(member)
                verify(data, app, member)
                if member.endswith('.png'):
                    size = Image.open(io.BytesIO(data)).width
                    (ref / f'{size}.png').write_bytes(data)
        master = Image.open(ref / '1024.png').convert('RGBA')
        master.resize((512,512),Image.Resampling.LANCZOS).save(ref / '512.png')
    for size in sizes:
        im = Image.open(build / app / 'icon' / f'{size}.png').convert('RGBA')
        box = im.getbbox()
        if im.size != (size,size) or not box:
            raise ValueError(f'{app}: bad render at {size}')
        expected = [size*x/128 for x in (8,7,120,122)]
        if max(abs(a-b) for a,b in zip(box,expected)) > 1:
            raise ValueError(f'{app}: unexpected bounds at {size}: {box}')
        delta = ','
        if args.archive:
            proof = Image.open(ref / f'{size}.png').convert('RGBA')
            if proof.size != im.size or not proof.getbbox():
                raise ValueError(f'{app}: invalid reference at {size}')
            diffs = [ImageChops.difference(matte(im,c),matte(proof,c)) for c in ('black','white')]
            mean = max(sum(ImageStat.Stat(d).mean)/3 for d in diffs)
            peak = max(b for d in diffs for a,b in d.getextrema())
            delta = f'{mean:.3f},{peak}'
        rows.append(f'{app},{size},{" ".join(map(str,box))},{delta}')
(build / 'validation.csv').write_text('\n'.join(rows)+'\n')
print(f'{len(rows)-1} renders checked')
