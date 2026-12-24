"""Run from icons/ with Xcode Command Line Tools and Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageOps
import json
import subprocess
from xml.etree import ElementTree as ET

root=Path('concepts/Integration')
out=Path('build/Integration')
out.mkdir(parents=True,exist_ok=True)
changed=['Jiraiya','Kakashi','Mermaido','Framed']
family=list(json.loads(Path('baseline.json').read_text()))+['Trees']
sizes=[16,32,64,128,256,512,1024]
sources=[]
for app in family:
    folder=out/app
    folder.mkdir(exist_ok=True)
    original=Path('apps')/app/'icon.svg' if app!='Trees' else Path('concepts/Trees/CommitStack/icon.svg')
    before=folder/'before.svg'
    before.write_bytes(original.read_bytes())
    sources.append(before.resolve())
    if app in changed:
        svg=root/app/'icon.svg'
        tree=ET.parse(svg)
        ids=[n.get('id') for n in tree.iter() if n.get('id')]
        assert len(set(ids))==len(ids)
        for e in tree.iter():
            for v in e.attrib.values():
                if v.startswith('url(#'): assert v[5:-1] in ids
        brief=json.loads(svg.with_suffix('.json').read_text())
        assert all(brief[k] for k in ('app_concept','primary_metaphor','composition_family'))
        sources.append(svg.resolve())
subprocess.run(['swiftc','-module-cache-path','build/cache','scripts/render.swift','-o',out/'render'],check=True)
subprocess.run([(out/'render').resolve(),*sources],cwd=out,check=True)

def icon(a,s,after=True):
    version='icon' if after and a in changed else 'before'
    return Image.open(out/'build'/a/version/f'{s}.png').convert('RGBA')

for a in changed:
    for s in sizes:
        x,y=icon(a,s,False),icon(a,s)
        assert x.size==y.size==(s,s) and x.getbbox()==y.getbbox(), (a,s)
        if a in changed[:3]:
            # The changes start below the portrait features and the fluke.
            limit=int(s*(.625 if a!='Mermaido' else .50))
            assert not ImageChops.difference(x,y).convert('RGB').crop((0,0,s,limit)).getbbox(), (a,s)

font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
def label(im,x,y,t,fg='#22344d'):
    ImageDraw.Draw(im).text((x,y),t,font=font,anchor='mm',fill=fg)
def place(im,p,x,y):
    im.paste(p,(x,y),p)

for mode,bg,fg in [('light','#edf1f7','#22344d'),('dark','#171b24','#eef3fa')]:
    sheet=Image.new('RGB',(900,568),bg)
    detail=Image.new('RGB',(900,666),bg)
    for i,a in enumerate(changed):
        x,y=i%2*450,i//2*284
        label(sheet,x+225,y+22,a,fg)
        label(detail,x+225,i//2*333+20,a,fg)
        for j in range(2):
            p=icon(a,256,j).resize((220,220),Image.Resampling.LANCZOS)
            place(sheet,p,x+5+j*220,y+37)
            label(sheet,x+115+j*220,y+265,['Before','After'][j],fg)
            region=[(8,73,120,122),(8,73,120,122),(8,68,120,122),(10,20,66,60)][i]
            crop=icon(a,1024,j).crop(tuple(v*8 for v in region))
            crop.thumbnail((420,144),Image.Resampling.LANCZOS)
            place(detail,crop,x+225-crop.width//2,i//2*333+34+j*147)
    sheet.save(out/f'{mode}.png')
    if mode=='light': detail.save(out/'details.png')
    small=Image.new('RGB',(640,290),bg)
    for i,a in enumerate(changed):
        for y,s in zip([10,39,82,154],sizes[:4]):
            place(small,icon(a,s),i*160+80-s//2,y)
    small.save(out/f'{mode}-sizes.png')
    ImageOps.grayscale(small).save(out/f'{mode}-gray.png')

grid=Image.new('RGB',(840,480),'#edf1f7')
for i,a in enumerate(family):
    x,y=i%6*140,i//6*160
    place(grid,icon(a,128),x+6,y+5)
    label(grid,x+70,y+141,a)
grid.save(out/'collection.png')
dock=Image.new('RGB',(1104,104))
draw=ImageDraw.Draw(dock)
for y in range(104):
    draw.line((0,y,1104,y),(32+y//2,67+y//2,120+y//2))
draw.rounded_rectangle((8,9,1096,95),24,'#b2c6d9','#d8e7f3')
for i,a in enumerate(family):
    place(dock,icon(a,64),10+i*60,18)
dock.save(out/'dock.png')

# Compare matching native-scale crops and preserve full resolutions for inspection.
for s in (512,1024):
    for a in changed:
        region={'Jiraiya':(9,74,54,118),'Kakashi':(75,78,120,121),
                'Mermaido':(7,67,60,110),'Framed':(12,21,57,64)}[a]
        box=tuple(int(v*s/128) for v in region)
        w,h=box[2]-box[0],box[3]-box[1]
        pair=Image.new('RGB',(2*w+12,h),'#edf1f7')
        for j in range(2):
            place(pair,icon(a,s,j).crop(box),j*(w+12),0)
        pair.save(out/f'{a}-{s}.png')
