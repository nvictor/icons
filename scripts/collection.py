"""Approved sources and native render sizes, in Collection.png order."""
import hashlib
import json
from pathlib import Path
from xml.etree import ElementTree as ET

baseline = json.loads(Path('baseline.json').read_text())
apps = list(baseline)
sizes = (16, 32, 64, 128, 256, 512, 1024)
build = Path('build')
build.mkdir(exist_ok=True)


def verify(data, app, member):
    if hashlib.sha256(data).hexdigest() != baseline[app][member]:
        raise ValueError(f'Content differs from approved baseline: {member}')


def validate():
    if len(apps) != 17 or set(apps) != {p.name for p in Path('apps').iterdir() if p.is_dir()}:
        raise ValueError('Application inventory differs from baseline')
    for app in apps:
        root = Path('apps') / app
        for ext in ('svg', 'json'):
            data = (root / f'icon.{ext}').read_bytes()
            verify(data, app, f'icons/art/{app.lower()}.{ext}')
        brief = json.loads((root / 'icon.json').read_text())
        for key in ('app_concept', 'primary_metaphor', 'composition_family'):
            if not brief[key].strip():
                raise ValueError(f'{app}: empty {key}')
        svg = ET.parse(root / 'icon.svg')
        ids = [el.get('id') for el in svg.iter() if el.get('id')]
        if len(set(ids)) != len(ids) or svg.getroot().get('viewBox') != '0 0 128 128':
            raise ValueError(f'{app}: invalid IDs or canvas')
        for el in svg.iter():
            for value in el.attrib.values():
                if value.startswith('url(#') and value[5:-1] not in ids:
                    raise ValueError(f'{app}: unresolved {value}')
