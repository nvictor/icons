"""Run with Python 3 and Pillow on macOS. All generated files stay in build."""
from pathlib import Path
from subprocess import run
from xml.etree import ElementTree as ET
import json
import re
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

source = Path(__file__).resolve().parent
root = source.parents[2]
out = root / 'build/Sculpted/Queries'
out.mkdir(parents=True, exist_ok=True)
svg = source / 'icon.svg'
ids = [el.get('id') for el in ET.parse(svg).iter() if el.get('id')]
assert len(ids) == len(set(ids))
assert set(re.findall(r'(?:href="|url\()#([\w-]+)', svg.read_text())) <= set(ids)
assert not any(el.tag.split('}')[-1] in ('image','foreignObject','script') for el in ET.parse(svg).iter())
assert {'violet-base', 'cards', 'instrument', 'reflections', 'lens', 'grip', 'ring'} <= set(ids)
brief = json.loads((source / 'icon.json').read_text())
import jsonschema
schema = root.parent / 'skills/macos-icon-creator/schema/icon-brief.schema.json'
jsonschema.validate(brief, json.loads(schema.read_text()))
# Isolate native renders from the approved gallery and add a source-sized pass.
swift = (root / 'scripts/render.swift').read_text()
swift = re.sub(r'    let name = .*\n', '', swift)
swift = re.sub(r'let folder = .*', 'let folder = URL(fileURLWithPath: "renders")', swift)
swift = swift.replace('[1024,512,256,128,64,32,16]', '(path.hasSuffix("Queries/icon.svg") ? [2508,1254,1024,512,256,128,64,32,16] : [2508])')
(out / 'render.swift').write_text(swift)
run(['swiftc', '-module-cache-path', str(out / 'cache'), 'render.swift', '-o', 'render'], cwd=out, check=True)
run(['./render', svg], cwd=out, check=True)
ref = Image.open(source / 'reference.png').convert('RGBA')
sizes = [16, 32, 64, 128, 256, 512, 1024, 1254]
imgs = {}
for n in sizes:
    im = imgs[n] = Image.open(out / f'renders/{n}.png').convert('RGBA')
    assert im.size == (n, n)
    bounds = im.getchannel('A').point(lambda v: 255 if v >= 128 else 0).getbbox()
    assert bounds and all(0 < v < n for v in bounds)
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
assert sha256((source/'reference.png').read_bytes()).hexdigest() == '1dcf0d24e8b06fefc9685632f2db81beb838c862e18ef259211dfd0e03acaf22'
assert ET.parse(svg).getroot().get('viewBox') == '0 0 1254 1254'
assert not re.search(r'(?:href="|url\()(?!#)', svg.read_text())
for key, images in versions.items():
    for n, im in images.items():
        alpha = im.getchannel('A')
        assert im.size == (n,n) and alpha.getextrema() == (0,255)
        solid = alpha.point(lambda x: 255 if x >= 128 else 0).getbbox()
        assert solid and all(0 < v < n for v in solid)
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
    diff = ImageChops.difference(flatten(ref,bg),flatten(svg_render,bg))
    print(bg, ImageStat.Stat(diff).mean)
    diffs.append(diff)
ImageChops.lighter(*diffs).point(lambda x: min(x*5,255)).save(out/'difference.png')
for n in sizes[5:]:
    row(paths(n)).save(out/f'paths-{n}.png')
for name, x,y in [('glass',345,388),('grip',685,806),('joint',558,694),('lines',325,575),('cards',835,266)]:
    row([i.crop((x,y,x+160,y+134)) for i in paths(1254)]).resize((1280,268),Image.Resampling.NEAREST).save(out/f'{name}.png')

# Render the family from sibling masters on a clean checkout too.
family = ['Queries','Alertmap','Clustermap','Logmap','Tracemap']
peers = [imgs]
for name in family[1:]:
    dest = out/name
    dest.mkdir(exist_ok=True)
    run([out/'render',source.parent/name/'icon.svg'],cwd=dest,check=True)
    master = Image.open(dest/'renders/2508.png').convert('RGBA')
    peers.append({n:master.resize((n,n),Image.Resampling.LANCZOS) for n in sizes[:5]})
def labeled(images,labels):
    board = Image.new('RGB',(sum(i.width for i in images),images[0].height+39),'#21252e')
    board.paste(row(images),(0,0))
    for j,label in enumerate(labels):
        ImageDraw.Draw(board).text(((j+.5)*images[0].width,images[0].height+10),label,anchor='mm',font=font,fill='#eef4ff')
    return board
pair = labeled([paths(512)[0],imgs[512]],['Queries  /  Reference','Queries  /  SVG reconstruction'])
pair.save(out/'comparison.png')
def footprint(peer):
    left, top, right, bottom = peer[128].getchannel('A').point(lambda a: 255 if a >= 128 else 0).getbbox()
    return f'{right-left} × {bottom-top}'

family_row = labeled([p[256] for p in peers],
                     [f'{name}    {footprint(peer)}' for name, peer in zip(family, peers)])
stack([pair,family_row]).save(out/'sculpted.png')
dock = stack([row([p[n] for p in peers],bg,12) for bg in ['white','#21252e'] for n in sizes[:4]])
dock.save(out/'dock.png')
dock.convert('L').save(out/'grayscale.png')
silhouettes = []
for p in peers:
    im = Image.new('RGBA',(64,64),'black')
    im.putalpha(p[64].getchannel('A'))
    silhouettes.append(im)
row(silhouettes,'white',12).save(out/'silhouettes.png')

def caption(board, title):
    band = Image.new('RGB', (max(board.width, 820), 36), '#21252e')
    ImageDraw.Draw(band).text((18, 8), title, font=font, fill='white')
    return stack([band, board])

def sheet(name):
    return Image.open(out / (name + '.png')).convert('RGB')

order = 'Reference    /    AppKit direct    /    From 1254    /    From 2508'
stack([caption(sheet('small-light'), 'Rows from top    •    '+order),
       caption(sheet('small-dark'), '16, 32, 64, 128 and 256 px    •    Same row order')]).save(out/'sizes.png')
stack([caption(sheet(key), label+'    •    '+order) for key,label in
       [('cards','Stacked lips'),('glass','Glass and metal'),('lines','Ivory and shadow'),('joint','Light return and collar'),('grip','Handle')]]).save(out/'details.png')
caption(sheet('difference'), 'Absolute RGB difference ×5    •    Maximum over black and white    •    Reference vs 2508 reduced to 1254').save(out/'delta.png')
stack([caption(family_row, 'Observability    /    AppKit from 2508    •    Labels give half-alpha width × height at 128 px'),
       caption(row([sheet('dock').convert('RGBA'), sheet('grayscale').convert('RGBA')], gap=20), 'Simulated Dock and grayscale    •    16 to 128 px'),
       caption(sheet('silhouettes'),'Silhouettes    •    64 px')]).save(out/'family.png')

# Use an explicit allowlist so earlier builds and the archive itself stay out.
from zipfile import ZipFile, ZIP_DEFLATED
files = [source / f for f in ('reference.png','icon.svg','icon.json','README.md','review.py')]
files += [out / f'{f}.png' for f in ('comparison','sizes','details','delta','family')]
archive = out / 'Queries-review.zip'
with ZipFile(archive, 'w', ZIP_DEFLATED) as bundle:
    for file in files:
        bundle.write(file, file.name)
with ZipFile(archive) as bundle:
    assert bundle.testzip() is None
    assert bundle.namelist() == [f.name for f in files]
    assert all(bundle.read(f.name) == f.read_bytes() for f in files)
print(archive)
