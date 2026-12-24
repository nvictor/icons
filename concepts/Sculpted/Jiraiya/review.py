"""Review a Characters study on macOS with Pillow and jsonschema."""
from pathlib import Path
import json
import re
from subprocess import run
from xml.etree import ElementTree as ET

import jsonschema
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps, ImageStat

source = Path(__file__).resolve().parent
name = source.name
root = source.parents[2]
out = root / 'build/Sculpted' / name
out.mkdir(parents=True, exist_ok=True)
svg = source / 'icon.svg'
schema = root.parent / 'skills/macos-icon-creator/schema/icon-brief.schema.json'
jsonschema.validate(json.loads((source / 'icon.json').read_text()), json.loads(schema.read_text()))
tree = ET.parse(svg)
assert tree.getroot().get('viewBox') == '0 0 887 887'
ids = [el.get('id') for el in tree.iter() if el.get('id')]
assert len(ids) == len(set(ids))
for el in tree.iter():
    assert el.tag.split('}')[-1] in {'svg', 'title', 'defs', 'path', 'clipPath', 'g',
                                    'linearGradient', 'radialGradient', 'stop', 'use'}
    for attr, value in el.items():
        if attr.endswith('href'):
            assert value.startswith('#') and value[1:] in ids
        if 'url(' in value:
            assert value.startswith('url(#') and value[5:-1] in ids
    if el.tag.endswith('clipPath'):
        assert el[0].get('d') == tree.find(".//*[@id='%s']" % el.get('id')[:-4]).get('d')
features = ('surface west east smile tongue' if name == 'Hai' else
            'evening topknot rearHair profile expression robes facialHair windsweptHair rim')
assert set(features.split()) <= set(ids)
swift = (root / 'scripts/render.swift').read_text()
swift = re.sub(r'    let name = .*\n', '', swift)
swift = re.sub(r'let folder = .*', 'let folder = URL(fileURLWithPath: "renders")', swift)
swift = swift.replace('[1024,512,256,128,64,32,16]', '[2508,1774,887,1024,512,256,128,64,32,16]')
(out / 'render.swift').write_text(swift)
run(['swiftc', '-module-cache-path', str(out / 'cache'), 'render.swift', '-o', 'render'],
    check=True, cwd=out)
run(['./render', svg], check=True, cwd=out)

def reduce_once(im, n):
    assert im.width >= n
    return im.convert('RGBa').resize((n, n), Image.Resampling.LANCZOS).convert('RGBA')

def flat(im, color):
    canvas = Image.new('RGB', im.size, color)
    canvas.paste(im, mask=im.getchannel('A'))
    return canvas

def difference(a, b):
    black, white = [ImageChops.difference(flat(a, c), flat(b, c)) for c in ('black', 'white')]
    return ImageChops.lighter(black, white).point(lambda x: x * 5)

def sheet(images, labels, filename, columns, bg='#fef6eb'):
    w, h = images[0].size
    canvas = Image.new('RGB', (columns*w, (h+32)*(len(images)//columns)), '#22232a')
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 16)
    for i, (im, label) in enumerate(zip(images, labels)):
        x, y = i % columns*w, i//columns*(h+32)
        draw.text((x+10, y+6), label, font=font, fill='white')
        canvas.paste(flat(im, bg) if im.mode == 'RGBA' else im, (x, y+32))
    canvas.save(out / filename)

sizes = (16, 32, 64, 128, 256, 512, 1024)
all_sizes = (*sizes, 887, 1774, 2508)
direct = {n: Image.open(out / f'renders/{n}.png').convert('RGBA') for n in all_sizes}
paths = {'Direct': direct}
for master in (887, 1774, 2508):
    folder = out / f'from-{master}'
    folder.mkdir(exist_ok=True)
    row = paths[str(master)] = {}
    for n in (*sizes, 887):
        if n < master:
            row[n] = reduce_once(direct[master], n)
            row[n].save(folder / f'{n}.png')
bounds = {}
for label, row in paths.items():
    bounds[label] = {}
    for n, im in row.items():
        assert im.size == (n, n)
        alpha = im.getchannel('A')
        solid = alpha.point(lambda v: 255 if v >= 128 else 0).getbbox()
        assert solid and alpha.getextrema()[1] == 255
        if n >= 128:
            assert min(*solid[:2], n-solid[2], n-solid[3]) > 0
        bounds[label][n] = {'alpha': alpha.getbbox(), 'solid': solid}
(out / 'bounds.json').write_text(json.dumps(bounds, indent=2))
ref = Image.open(source / 'reference.png').convert('RGBA')
assert ref.size == (887, 887)
selected = paths['2508']
result = selected[887]
labels = [f'{name}  /  Approved crop', 'SVG  /  AppKit 2508 to 887']
sheet([ref, result], labels, 'comparison.png', 2)
sheet([ref, result], labels, 'dark.png', 2, '#24232a')
sheet([ref, result], labels, 'light.png', 2, 'white')
sheet([ImageOps.grayscale(flat(im, '#fef6eb')).convert('RGB') for im in (ref, result)],
      labels, 'gray.png', 2)
matched = ImageChops.difference(ref.convert('RGB'), flat(result, '#fef6eb'))
print(name, 'RGB MAE on cream', ImageStat.Stat(matched).mean, 'master', bounds['Direct'][2508])
sheet([matched.point(lambda x:x*5), difference(ref, result)],
      ['5×  /  Registered on cream', '5×  /  Max on black and white • opaque source exterior'],
      'difference.png', 2)
regions = ([(110, 13), (164, 233), (214, 483), (349, 547)] if name == 'Hai' else
           [(111, 36), (286, 224), (432, 306), (404, 607)])
crops, titles = [], []
for x, y in regions:
    for label, im in zip(labels, (ref, result)):
        crops.append(im.crop((x, y, x+222, y+202)).resize((444, 404), Image.Resampling.BICUBIC))
        titles.append(f'{label}  ({x}, {y})')
sheet(crops, titles, 'details.png', 4)
crops, titles = [], []
for x, y in regions:
    for label, row in paths.items():
        if 1024 in row:
            i, j = round(x*1024/887), round(y*1024/887)
            crops.append(row[1024].crop((i, j, i+254, j+230)))
            titles.append(f'{label}  /  1024  ({i}, {j})')
sheet(crops, titles, 'sampling-detail.png', 3)
rows, titles = [], []
for label, row in [('Reference', {n:reduce_once(ref,n) for n in sizes if n <= 512}), *paths.items()]:
    strip = Image.new('RGB', (560, 264), '#fef6eb')
    x = 8
    for n in sizes[:5]:
        strip.paste(flat(row[n], '#fef6eb'), (x, 132-n//2))
        x += n+12
    rows.append(strip)
    titles.append(f'{name}  /  {label}     •     16    32    64    128    256 px')
sheet(rows, titles, 'sampling.png', 1)
sheet([row[512] for row in paths.values()], list(paths), 'paths512.png', 2)
sheet([difference(ref, im) for im in (direct[887], paths['1774'][887], result)],
      ['Direct', '1774 to 887', '2508 to 887'], 'differences-all.png', 3)
