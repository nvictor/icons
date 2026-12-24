"""Run with Python 3 and Pillow on macOS. All generated files stay in build."""
from pathlib import Path
from subprocess import run
from xml.etree import ElementTree as ET
import json
import re
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

source = Path(__file__).resolve().parent
root = source.parents[2]
out = root / 'build/Sculpted/Mermaido'
out.mkdir(parents=True, exist_ok=True)
svg = source / 'icon.svg'
ids = [el.get('id') for el in ET.parse(svg).iter() if el.get('id')]
assert len(ids) == len(set(ids))
assert set(re.findall(r'(?:href="|url\()#([\w-]+)', svg.read_text())) <= set(ids)
assert '<image' not in svg.read_text()
brief = json.loads((source / 'icon.json').read_text())
assert all(brief[k] for k in ['app_concept', 'primary_metaphor', 'composition_family'])
# Isolate native renders from the approved gallery and add a source-sized pass.
swift = (root / 'scripts/render.swift').read_text()
swift = re.sub(r'    let name = .*\n', '', swift)
swift = re.sub(r'let folder = .*', 'let folder = URL(fileURLWithPath: "renders")', swift)
swift = swift.replace('[1024,', '[1254,1024,')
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
    assert all(0 < v < n for v in bounds)
    print(n, bounds)
svg_render = imgs[1254]
assert ref.size == svg_render.size
font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 16)
def flatten(im, color):
    bg = Image.new('RGB', im.size, color)
    bg.paste(im, mask=im.getchannel('A'))
    return bg

def compare(images, color):
    w, h = images[0].size
    board = Image.new('RGB', (w*2, h+42), color)
    for index, (im, title) in enumerate(zip(images, ['Reference', 'SVG   /   AppKit'])):
        board.paste(flatten(im, color), (index*w, 42))
        ImageDraw.Draw(board).text((index*w+w//2, 23), title, anchor='mm',
                                  font=font, fill='#23252a' if color=='white' else 'white')
    return board

for name, bg in [('light', 'white'), ('dark', '#1b1d21')]:
    compare([ref, svg_render], bg).save(out / f'{name}.png')
    strip = Image.new('RGB', (390, 144), bg)
    for n, x in zip(sizes[:4], [22,68,136,236]):
        strip.paste(flatten(imgs[n], bg), (x, (144-n)//2))
    strip.save(out / f'small-{name}.png')
compare([im.resize((512,512), Image.Resampling.LANCZOS) for im in [ref,svg_render]], '#252729').save(out/'comparison.png')
diffs = []
for bg in ['white', 'black']:
    delta = ImageChops.difference(flatten(ref,bg), flatten(svg_render,bg))
    diffs.append(delta)
    print(bg, sum(ImageStat.Stat(delta).mean)/3)
ImageChops.lighter(*diffs).point(lambda x: min(255, x*5)).save(out/'difference.png')
details = []
for name, box in [
    ('left-fin',(218,180,630,605)), ('right-fin',(600,180,1040,605)),
    ('folds',(325,306,553,519)), ('right-folds',(682,320,947,547)),
    ('stem',(444,580,759,899)), ('crests',(120,693,489,909)),
    ('crossing',(408,859,862,1039)), ('east',(800,695,1150,995))]:
    crops = [im.crop(box) for im in [ref,svg_render]]
    enlarged = [im.resize((im.width*2, im.height*2),Image.Resampling.BICUBIC) for im in crops]
    compare(enlarged, '#252729').save(out/f'{name}.png')
    details.append(compare([im.resize((500,round(im.height*500/im.width))) for im in crops], '#252729'))
sheet = Image.new('RGB',(1000,sum(im.height for im in details)))
y = 0
for im in details:
    sheet.paste(im,(0,y))
    y += im.height
sheet.save(out/'details.png')
apps = list(json.loads((root/'baseline.json').read_text()))
# Render the neighboring concept into this review's own scratch directory.
neighbor = out / 'neighbor'
neighbor.mkdir(exist_ok=True)
run([out/'render', source.parent/'Alertmap/icon.svg'], cwd=neighbor, check=True)
alert = neighbor/'renders'
pair = Image.new('RGB',(1024,512),'#252729')
for x, item in [(0,Image.open(alert/'512.png')), (512,imgs[512])]:
    pair.paste(item,(x,0),item)
pair.save(out/'sculpted.png')
apps.insert(1,'Alertmap study')
apps.insert(apps.index('Mermaido')+1,'Mermaido study')
gallery = Image.new('RGB',(800,170*((len(apps)+4)//5)),'#e9e9ed')
gray = Image.new('RGB',(len(apps)*44,56),'#cdced0')
dock = Image.new('RGB',(len(apps)*54+24,86),'#252a34')
ImageDraw.Draw(dock).rounded_rectangle((5,5,dock.width-6,80),24,fill='#525761')
for index, app in enumerate(apps):
    x,y = index%5*160,index//5*170
    for n,canvas,pt in [(128,gallery,(x+16,y+6)),(32,gray,(index*44+6,12)),(64,dock,(index*54+7,11))]:
        item = imgs[n] if app=='Mermaido study' else Image.open(alert/f'{n}.png' if app=='Alertmap study' else root/f'build/{app}/icon/{n}.png').convert('RGBA')
        canvas.paste(item,pt,item)
    ImageDraw.Draw(gallery).text((x+80,y+145),app,anchor='mm',font=font,fill='#164cab' if app.endswith('study') else '#272a30')
gallery.save(out/'collection.png')
gray.convert('L').save(out/'collection-gray.png')
dock.save(out/'dock.png')
