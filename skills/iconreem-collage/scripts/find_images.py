"""بحث بالصور المجانية فقط (CC0 / ملكية عامة) في Openverse وتنزيل المصغرات في web/<name>/"""
import json, os, io, sys, urllib.request, urllib.parse
from PIL import Image, ImageDraw

ROOT = os.getcwd()
os.makedirs(os.path.join(ROOT, 'check'), exist_ok=True)
UA = {'User-Agent': 'collage-maker/1.0'}
Q = dict(a.split('=', 1) for a in sys.argv[1:])  # name=query


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()


rows = []
for name, q in Q.items():
    api = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode({'q': q, 'license': 'cc0,pdm', 'page_size': 8, 'mature': 'false'})
    try:
        res = json.loads(get(api))['results']
    except Exception as e:
        print(name, 'search failed', e); continue
    d = os.path.join(ROOT, 'web', name); os.makedirs(d, exist_ok=True)
    meta, tiles = [], []
    for r in res:
        try:
            im = Image.open(io.BytesIO(get(r.get('thumbnail') or r['url']))).convert('RGB')
        except Exception:
            continue
        i = len(meta)
        meta.append({'i': i, 'title': r.get('title'), 'license': r.get('license'), 'source': r.get('source'), 'url': r['url'], 'page': r.get('foreign_landing_url'), 'w': r.get('width'), 'h': r.get('height')})
        t = im.copy(); t.thumbnail((240, 240)); tile = Image.new('RGB', (250, 270), (30, 30, 30)); tile.paste(t, (5, 25))
        ImageDraw.Draw(tile).text((6, 6), f'{name} {i}', fill=(255, 255, 0)); tiles.append(tile)
    json.dump(meta, open(os.path.join(d, 'meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    row = Image.new('RGB', (2000, 270), (30, 30, 30))
    for k, t in enumerate(tiles):
        row.paste(t, (k * 250, 0))
    rows.append(row); print(name, len(meta))
sheet = Image.new('RGB', (2000, 270 * max(1, len(rows))), (30, 30, 30))
for k, r in enumerate(rows):
    sheet.paste(r, (0, 270 * k))
sheet.save(os.path.join(ROOT, 'check', 'found.jpg'), quality=88)
