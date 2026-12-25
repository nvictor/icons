"""Contact sheets and gallery from verified sources and staged exports."""
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps
from collection import apps, build, validate

parser = argparse.ArgumentParser()
parser.add_argument('--proofs', action='store_true', help='Compare supplied proofs and staged output')
args = parser.parse_args()
validate()
font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 16)


def load(app, version, size):
    if version == 'original':
        root = build.parent / 'apps' / app / 'original'
        path = root / 'composer.png'
        if not path.exists():
            path = root / 'catalog.png'
    elif version == 'compiled':
        path = build / app / 'compiled/master.png'
    else:
        path = build / app / version / f'{size}.png'
    im = Image.open(path).convert('RGBA')
    if im.size != (size,size):
        im = im.resize((size,size),Image.Resampling.LANCZOS)
    return im


def grid(versions, size, name, bg='#ecf1f8', labels=False, cols=5, gap=16):
    width = size + gap
    height = len(versions)*(size+6) + gap + (24 if labels else 0)
    canvas = Image.new('RGB',(cols*width, ((len(apps)+cols-1)//cols)*height),bg)
    draw = ImageDraw.Draw(canvas)
    for i,app in enumerate(apps):
        x,y = i%cols*width+gap//2,i//cols*height+gap//2
        for j,v in enumerate(versions):
            p=load(app,v,size)
            canvas.paste(p,(x,y+j*(size+6)),p)
        if labels:
            draw.text((x+size//2,y+len(versions)*(size+6)+5),app,font=font,anchor='mm',fill='#263550')
    canvas.save(name)
    return canvas


grid(['icon'],128,build/'legacy-gallery.png',labels=True,gap=32)
grid(['original','icon'],128,build/'history.png',labels=True)
for mode,color in [('light','#ffffff'),('dark','#171922')]:
    im=grid(['icon'],128,build/f'{mode}.png',bg=color)
    ImageOps.grayscale(im).save(build/f'{mode}-gray.png')
grid(['icon'],256,build/'large.png')
versions=['approved','icon'] if args.proofs else ['icon']
for size in (16,32,64):
    grid(versions,size,build/f'compare-{size}.png',cols=17,gap=8)
if args.proofs:
    grid(['approved','icon','compiled'],128,build/'exports.png',labels=True)
    grid(['compiled'],128,build/'compiled.png',labels=True)
# Pixel-scale details across each subject, including gradient and edge transitions.
details=Image.new('RGB',(5*208,4*268),'#edf1f7')
for i,app in enumerate(apps):
    for j,size in enumerate((512,1024)):
        src=load(app,'icon',size)
        x,y=size//2-102,size//2-64
        patch=src.crop((x,y,x+204,y+128))
        details.paste(patch,(i%5*208,i//5*268+j*132),patch)
details.save(build/'details.png')
dock=Image.new('RGB',(76*len(apps)+48,124))
draw=ImageDraw.Draw(dock)
for y in range(124):
    draw.line((0,y,dock.width,y),(44+y//2,87+y//2,150+y//2))
draw.rounded_rectangle((12,13,dock.width-12,111),26,'#a4b8ce','#d1e0ea')
for j,app in enumerate(apps):
    p=load(app,'approved' if args.proofs else 'icon',64)
    dock.paste(p,(30+j*76,28),p)
    draw.ellipse((60+j*76,98,64+j*76,102),'#31445a')
dock.save(build/'dock.png')
