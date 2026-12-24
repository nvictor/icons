"""Run from icons/. All output stays in build/CommitStack/."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw, ImageFont, ImageOps
import json, subprocess, sys

folder=Path('concepts/Trees/CommitStack')
out=Path('build/CommitStack')
out.mkdir(exist_ok=True, parents=True)
svg=folder/'icon.svg'
tree=ET.parse(svg)
ids=[e.get('id') for e in tree.iter() if e.get('id')]
assert len(ids)==len(set(ids))
for e in tree.iter():
    assert e.tag.split('}')[-1] not in ('image','text','script')
    for k,v in e.attrib.items():
        if k.endswith('href'): assert v.startswith('#') and v[1:] in ids
        if v.startswith('url(#'): assert v[5:-1] in ids
brief=json.loads((folder/'icon.json').read_text())
assert all(brief[k] for k in ('app_concept','primary_metaphor','composition_family'))
sizes=[16,32,64,128,256,512,1024]
subprocess.run(['swiftc','-module-cache-path','build/cache','scripts/render.swift','-o',out/'render'],check=True)
subprocess.run([out/'render',svg],check=True)

def raster(size):
    return Image.open(out/'icon'/f'{size}.png').convert('RGBA')

for size in sizes:
    p=raster(size)
    assert p.size==(size,size)
    assert max(abs(v-size*x/128) for v,x in zip(p.getbbox(),(8,7,120,119)))<=1
    assert not p.getpixel((0,0))[3]

# Preserve the stroke at fractional-pixel sizes. Retain the direct renders for inspection.
def export(size):
    if size in (16,32):
        return raster(1024).resize((size,size),Image.Resampling.LANCZOS)
    return raster(size)

ref=Image.open(Path(sys.argv[1]) if len(sys.argv)>1 else Path.home()/'Downloads/Emerald Commit Stack Icon.png').convert('RGB')
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
def label(im,x,y,text):
    ImageDraw.Draw(im).text((x,y),text,font=font,fill='#25334a',anchor='mm')
# Match the artwork bounds for comparison, without changing the exported canvas.
side=Image.new('RGB',(1000,544),'white')
side.paste(ref.resize((500,500),Image.Resampling.LANCZOS))
p=raster(1024).resize((1357,1357),Image.Resampling.LANCZOS).crop((53,36,1307,1290)).resize((500,500),Image.Resampling.LANCZOS)
side.paste(p,(500,0),p)
label(side,250,519,'Reference')
label(side,750,519,'SVG · AppKit')
side.save(out/'comparison.png')
im=Image.new('RGB',(668,337),'white')
ImageDraw.Draw(im).rectangle((474,0,668,337),fill='#19232c')
label(im,190,23,'Reference')
label(im,374,23,'Export')
ImageDraw.Draw(im).text((570,23),'Export',font=font,anchor='mm',fill='white')
normalized=Image.new('RGB',(1357,1357),'white')
normalized.paste(ref,(53,36))
for y,size in zip([47,75,121,195],sizes[:4]):
    p=export(size)
    label(im,57,y+size//2,f'{size} px')
    im.paste(normalized.resize((size,size),Image.Resampling.LANCZOS),(190-size//2,y))
    im.paste(p,(374-size//2,y),p)
    im.paste(p,(570-size//2,y),p)
im.save(out/'sizes.png')
family=list(json.loads(Path('baseline.json').read_text()))
missing=[a for a in family if not all((Path('build')/a/'approved'/f'{s}.png').exists() for s in (64,128))]
if missing:
    subprocess.run([(out/'render').resolve(),*((Path('apps')/a/'icon.svg').resolve() for a in missing)],cwd=out,check=True)

def icon(name,size):
    if name=='Trees': return raster(size)
    base=out/'build'/name/'icon' if name in missing else Path('build')/name/'approved'
    return Image.open(base/f'{size}.png').convert('RGBA')

grid=Image.new('RGB',(840,480),'#edf1f7')
for i,a in enumerate(family+['Trees']):
    p=icon(a,128)
    x,y=i%6*140,i//6*160
    grid.paste(p,(x+6,y+5),p)
    label(grid,x+70,y+141,a)
grid.save(out/'collection.png')
dock=Image.new('RGB',(780,114))
draw=ImageDraw.Draw(dock)
for y in range(114):
    draw.line((0,y,780,y),(37+y//2,75+y//2,126+y//2))
draw.rounded_rectangle((12,10,768,103),25,'#b4c7d9','#e0e9ff')
for i,a in enumerate(['Alertmap','Grooves','Hues','Tracemap','Trees','Mermaido','Hai','Maruko','Kakashi']):
    p=icon(a,64)
    dock.paste(p,(26+i*83,22),p)
draw.ellipse((387,90,393,96),'#2d4054')
dock.save(out/'dock.png')
ImageOps.grayscale(dock).save(out/'gray.png')

catalog=out/'Assets.xcassets'
dest=catalog/'AppIcon.appiconset'
dest.mkdir(exist_ok=True,parents=True)
info={'author':'xcode','version':1}
(catalog/'Contents.json').write_text(json.dumps(dict(info=info))+'\n')
entries=[]
with TemporaryDirectory() as temp:
    source=Path(temp)/'Trees.iconset'
    source.mkdir()
    for pt in [16,32,128,256,512]:
        for scale in [1,2]:
            file=f'{pt*scale}.png'
            slot=f'icon_{pt}x{pt}'+('@2x' if scale==2 else '')+'.png'
            export(pt*scale).save(dest/file)
            (source/slot).write_bytes((dest/file).read_bytes())
            entries.append(dict(idiom='mac',size=f'{pt}x{pt}',scale=f'{scale}x',filename=file))
    (dest/'Contents.json').write_text(json.dumps(dict(images=entries,info=info),indent=2)+'\n')
    subprocess.run(['iconutil','-c','icns',source,'-o',out/'Trees.icns'],check=True)
    decoded=Path(temp)/'decoded.iconset'
    subprocess.run(['iconutil','-c','iconset',out/'Trees.icns','-o',decoded],check=True)
    for f in source.glob('*.png'):
        q=Image.open(decoded/f.name)
        assert q.size==Image.open(f).size and q.getbbox()
compiled=out/'compiled'
compiled.mkdir(exist_ok=True)
subprocess.run(['xcrun','actool',catalog,'--compile',compiled,'--platform','macosx','--target-device','mac','--minimum-deployment-target','15.5','--app-icon','AppIcon','--output-partial-info-plist',compiled/'Info.plist'],check=True)
subprocess.run(['sips','-s','format','png',compiled/'AppIcon.icns','--out',compiled/'preview.png'],check=True)
with ZipFile(out/'Trees-Commit-Stack.zip','w',ZIP_DEFLATED) as z:
    for p in [svg,folder/'icon.json',out/'Trees.icns']:
        z.write(p,p.name)
    for p in catalog.rglob('*'):
        if p.is_file() and p.suffix in ('.png','.json'): z.write(p,p.relative_to(out))
