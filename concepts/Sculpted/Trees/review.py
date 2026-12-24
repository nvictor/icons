"""Run with Python 3 and Pillow on macOS. All generated files stay in build."""
from pathlib import Path
from subprocess import run
from xml.etree import ElementTree as ET
import json
import re
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

source = Path(__file__).resolve().parent
root = source.parents[2]
out = root / 'build/Sculpted/Trees'
out.mkdir(parents=True, exist_ok=True)
svg = source / 'icon.svg'
ids = [el.get('id') for el in ET.parse(svg).iter() if el.get('id')]
assert len(ids) == len(set(ids))
assert set(re.findall(r'(?:href="|url\()#([\w-]+)', svg.read_text())) <= set(ids)
assert not any(el.tag.split('}')[-1] in ('image','foreignObject','script') for el in ET.parse(svg).iter())
assert set(['shell', 'rear', 'middle', 'front', 'commit', 'pending']) <= set(ids)
brief = json.loads((source / 'icon.json').read_text())
import jsonschema
schema = root.parent / 'skills/macos-icon-creator/schema/icon-brief.schema.json'
jsonschema.validate(brief, json.loads(schema.read_text()))
# Isolate native renders from the approved gallery and add a source-sized pass.
swift = (root / 'scripts/render.swift').read_text()
swift = re.sub(r'    let name = .*\n', '', swift)
swift = re.sub(r'let folder = .*', 'let folder = URL(fileURLWithPath: "renders")', swift)
swift = swift.replace('[1024,512,256,128,64,32,16]', '(path.hasSuffix("Trees/icon.svg") ? [2508,1254,1024,512,256,128,64,32,16] : [2508])')
(out / 'render.swift').write_text(swift)
if not (out/'render').exists() or (out/'render').stat().st_mtime < (root/'scripts/render.swift').stat().st_mtime:
    run(['swiftc', '-module-cache-path', str(out / 'cache'), 'render.swift', '-o', 'render'], cwd=out, check=True)
run(['./render', svg], cwd=out, check=True)
ref = Image.open(source / 'reference.png').convert('RGBA')
sizes = [16, 32, 64, 128, 256, 512, 1024, 1254]
imgs = {}
for n in sizes:
    im = imgs[n] = Image.open(out / f'renders/{n}.png').convert('RGBA')
    assert im.size == (n, n)
    bounds = im.getchannel('A').point(lambda v: 255 if v >= 128 else 0).getbbox()
    assert bounds and (n == 16 or all(0 < v < n for v in bounds))
    print(n, bounds)
direct = imgs
versions = {'direct': direct}
for scale in (1254,2508):
    dest = out / f'from-{scale}'
    dest.mkdir(exist_ok=True)
    full = Image.open(out/f'renders/{scale}.png').convert('RGBA')
    assert full.size == (scale, scale)
    versions[scale] = {}
    for n in sizes:
        im = versions[scale][n] = full.resize((n,n),Image.Resampling.LANCZOS)
        im.save(dest/f'{n}.png')
imgs = versions[2508]
svg_render = imgs[1254]
assert ref.size == svg_render.size
font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 16)
def flatten(im, color):
    bg = Image.new('RGB', im.size, color)
    bg.paste(im, mask=im.getchannel('A'))
    return bg

# Reference and all three AppKit paths share one coordinate system.
from hashlib import sha256
assert sha256((source/'reference.png').read_bytes()).hexdigest() == 'ea8d044432f638fc0e0388cd83085994972a1ba22169fe7319ced4e6d1f1ac62'
assert ET.parse(svg).getroot().get('viewBox') == '0 0 1254 1254'
assert not re.search(r'(?:href="|url\()(?!#)', svg.read_text())
for key, images in versions.items():
    for n, im in images.items():
        alpha = im.getchannel('A')
        assert im.size == (n,n) and alpha.getextrema() == (0,255)
        solid = alpha.point(lambda x: 255 if x >= 128 else 0).getbbox()
        assert solid and (n == 16 or all(0 < v < n for v in solid))
        print(key, n, alpha.getbbox(), solid)

def row(images, bg='#21252e', gap=0):
    board = Image.new('RGB', (sum(i.width for i in images)+gap*(len(images)-1),
                              max(i.height for i in images)), bg)
    x = 0
    for i in images:
        board.paste(flatten(i,bg), (x,(board.height-i.height)//2))
        x += i.width+gap
    return board

def stack(rows):
    board = Image.new('RGB',(max(r.width for r in rows),sum(r.height for r in rows)), '#21252e')
    y = 0
    for r in rows:
        board.paste(r.getpixel((0,0)), (0,y,board.width,y+r.height))
        board.paste(r,((board.width-r.width)//2,y))
        y += r.height
    return board

def paths(n):
    return [ref.resize((n,n),Image.Resampling.LANCZOS),direct[n],versions[1254][n],imgs[n]]

diffs = []
for color, bg in [('light','white'),('dark','#21252e')]:
    row([ref,svg_render],bg).save(out/f'{color}.png')
    stack([row([paths(n)[idx] for n in sizes[:5]],bg,10) for idx in range(4)]).save(out/f'small-{color}.png')
for bg in ['white','black']:
    # The white exterior in the source is opaque. Keep its contribution visible.
    diff = ImageChops.difference(flatten(ref,bg),flatten(svg_render,bg))
    print(bg, ImageStat.Stat(diff).mean)
    diff.point(lambda x: min(x*5,255)).save(out/f"diff-{bg}.png")
    diffs.append(diff)
ImageChops.lighter(*diffs).point(lambda x: min(x*5,255)).save(out/'difference.png')
for n in sizes[5:]:
    row(paths(n)).save(out/f'paths-{n}.png')
def caption(board, title):
    band = Image.new('RGB', (max(board.width, 820), 36), '#21252e')
    ImageDraw.Draw(band).text((18, 8), title, font=font, fill='white')
    return stack([band, board])

def sheet(name):
    return Image.open(out / (name + '.png')).convert('RGB')

order = 'Reference    /    AppKit direct    /    From 1254    /    From 2508'
stack([caption(sheet('small-light'), 'Rows from top    •    '+order),
       caption(sheet('small-dark'), '16, 32, 64, 128 and 256 px    •    Same row order')]).save(out/'sizes.png')

crops = [('Overlap', 168, 271), ('Core', 445, 493), ('Ring', 316, 568), ('Base', 718, 790)]
stack([caption(row([im.crop((x,y,x+160,y+128)) for im in paths(1024)])
               .resize((1280,256),Image.Resampling.NEAREST),
               f'{name}    •    1024 px at ({x}, {y}), doubled    •    '+order)
       for name,x,y in crops]).save(out/'details.png')
caption(sheet('difference').resize((840,840),Image.Resampling.LANCZOS),
        'Absolute RGB difference ×5    •    Max on black/white incl. matte    •    Source vs 2508 reduced to 1254').save(out/'delta.png')
stack([caption(row([paths(512)[0],imgs[512]],bg),
               source.name+'    /    Reference at left    •    AppKit 2508 to 512 at right')
       for bg in ['white','#21252e']]).save(out/'comparison.png')
