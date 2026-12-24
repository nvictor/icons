"""Run with Python 3 and Pillow on macOS. All generated files stay in build."""
from pathlib import Path
from subprocess import run
from xml.etree import ElementTree as ET
import json
import re
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

source = Path(__file__).resolve().parent
root = source.parents[2]
out = root / 'build/Sculpted/Kakashi'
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
swift = swift.replace('[1024,', '[2508,1254,1024,')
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
    assert bounds and all(0 <= v <= n for v in bounds)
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

def compare(images, color):
    w, h = images[0].size
    board = Image.new('RGB', (w*2, h+42), color)
    for index, (im, title) in enumerate(zip(images, ['Reference', 'SVG   /   AppKit 2508 px'])):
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
compare([ref.resize((512,512),Image.Resampling.LANCZOS),imgs[512]], '#252729').save(out/'comparison.png')
diffs = []
for bg in ['white', 'black']:
    delta = ImageChops.difference(flatten(ref,bg), flatten(svg_render,bg))
    diffs.append(delta)
    print(bg, sum(ImageStat.Stat(delta).mean)/3)
ImageChops.lighter(*diffs).point(lambda x: min(255, x*5)).save(out/'difference.png')
details = []
for name, box in [
    ('hair',(180,244,678,658)), ('crown',(421,128,998,372)),
    ('eyes',(502,555,979,758)), ('mask',(490,686,966,972)),
    ('scarf',(348,818,1116,1166)), ('folds',(75,624,530,1160))]:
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
studies = {'Kakashi study': imgs}
for name in ('Alertmap','Mermaido'):
    folder = out/name
    folder.mkdir(exist_ok=True)
    run([out/'render',source.parent/name/'icon.svg'],cwd=folder,check=True)
    original = Image.open(folder/'renders/2508.png').convert('RGBA')
    studies[name+' study'] = {n:original.resize((n,n),Image.Resampling.LANCZOS) for n in sizes}
for label in studies:
    apps.insert(apps.index(label.split()[0])+1,label)
trio = Image.new('RGB',(1536,512),'#252729')
for i,name in enumerate(['Alertmap','Mermaido','Kakashi']):
    item = studies[name+' study'][512]
    trio.paste(item,(i*512,0),item)
trio.save(out/'sculpted.png')
trio.convert('L').save(out/'sculpted-gray.png')
gallery = Image.new('RGB',(800,170*((len(apps)+4)//5)),'#e9e9ed')
gray = Image.new('RGB',(len(apps)*44,56),'#cdced0')
dock = Image.new('RGB',(len(apps)*54+24,86),'#252a34')
ImageDraw.Draw(dock).rounded_rectangle((5,5,dock.width-6,80),24,fill='#525761')
for index, app in enumerate(apps):
    x,y = index%5*160,index//5*170
    for n,canvas,pt in [(128,gallery,(x+16,y+6)),(32,gray,(index*44+6,12)),(64,dock,(index*54+7,11))]:
        item = studies[app][n] if app in studies else Image.open(root/f'build/{app}/icon/{n}.png').convert('RGBA')
        canvas.paste(item,pt,item)
    ImageDraw.Draw(gallery).text((x+80,y+145),app,anchor='mm',font=font,fill='#164cab' if app.endswith('study') else '#272a30')
gallery.save(out/'collection.png')
gray.convert('L').save(out/'collection-gray.png')
dock.save(out/'dock.png')

Image.open(out/'comparison.png').convert('L').save(out/'gray.png')
for scale, batch in versions.items():
    pair = [flatten(img,'black') for img in (ref,batch[1254])]
    delta = ImageChops.difference(*pair)
    print(scale, 'black', sum(ImageStat.Stat(delta).mean)/3)
    delta.point(lambda x:min(x*5,255)).save(out/f'difference-{scale}.png')
board = Image.new('RGB',(790,3*271),'#272934')
for row,(scale,batch) in enumerate(versions.items()):
    y = row*271
    ImageDraw.Draw(board).text((14,y+22),str(scale),font=font,fill='white')
    for x,n in zip([20,74,152,266,514],sizes[:5]):
        item = batch[n]
        board.paste(item,(x,y+135-n//2),item)
board.save(out/'sampling.png')
board = Image.new('RGB',(3*360,4*172),'#272934')
for col,(scale,batch) in enumerate(versions.items()):
    for row,(x,y) in enumerate([(101,76),(228,248),(275,292),(145,365)]):
        crop = batch[512].crop((x,y,x+120,y+56)).resize((360,168),Image.Resampling.NEAREST)
        board.paste(crop,(360*col,172*row),crop)
board.save(out/'sampling-detail.png')
