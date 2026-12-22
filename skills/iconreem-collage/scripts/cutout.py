"""ينزّل الصور المختارة ويقصّها بطرف ورق أبيض.
  python -I cutout.py picks.json
يطلّع cut/<name>.png (شفافة) وorig/<name>.jpg وCREDITS.txt وcheck/cuts.jpg في المجلد الحالي.
لكل صورة: url, credit, method (white|grab), crop [x0,y0,x1,y1], rect (لـgrab), thresh, rim, largest, flip, drop_white_below
"""
import io, json, os, sys, urllib.request
import numpy as np, cv2
from PIL import Image

picks = json.load(open(sys.argv[1], encoding='utf-8'))
for d in ('cut', 'orig', 'check'):
    os.makedirs(d, exist_ok=True)
credits, previews = [], []
for name, p in picks.items():
    req = urllib.request.Request(p['url'], headers={'User-Agent': 'collage-maker/1.0'})
    src = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=90).read())).convert('RGBA')
    W, H = src.size
    c = p.get('crop', [0, 0, 1, 1])
    src = src.crop((int(c[0] * W), int(c[1] * H), int(c[2] * W), int(c[3] * H)))
    src.thumbnail((1100, 1100), Image.LANCZOS)
    flat = Image.new('RGB', src.size, (255, 255, 255))
    flat.paste(src, (0, 0), src)
    small = flat.copy(); small.thumbnail((600, 600)); small.save(f'orig/{name}.jpg', quality=92)
    rgb = np.array(flat)
    h, w = rgb.shape[:2]
    if p.get('method', 'white') == 'white':
        gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        ink = cv2.morphologyEx((gray < p.get('thresh', 215)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
        cnts, _ = cv2.findContours(ink, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        keep = [max(cnts, key=cv2.contourArea)] if p.get('largest') else [k for k in cnts if cv2.contourArea(k) > 0.004 * w * h]
        mask = np.zeros((h, w), np.uint8)
        cv2.drawContours(mask, keep, -1, 255, -1)
    else:
        r = p.get('rect', [0.05, 0.05, 0.95, 0.95])
        box = (int(r[0] * w), int(r[1] * h), int((r[2] - r[0]) * w), int((r[3] - r[1]) * h))
        gm = np.zeros((h, w), np.uint8)
        cv2.grabCut(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), gm, box, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_RECT)
        mask = np.where((gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(mask, 8)
        if n > 1:
            mask = np.where(lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])), 255, 0).astype(np.uint8)
    if 'drop_white_below' in p:  # ظل الاستوديو الأبيض تحت الغرض
        hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
        low = (hsv[..., 2] > 200) & (hsv[..., 1] < 25)
        low[:int(h * p['drop_white_below'])] = False
        mask[low] = 0
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    pad, k = 34, p.get('rim', 27)
    mask = cv2.copyMakeBorder(mask, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
    rgb = cv2.copyMakeBorder(rgb, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    rim = cv2.GaussianBlur(cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))), (0, 0), 1.0)
    out = np.where(mask[..., None] > 127, rgb, np.array([251, 247, 236], np.uint8))
    im = Image.fromarray(np.dstack([out, rim]).astype(np.uint8), 'RGBA')
    im = im.crop(im.getbbox())
    if p.get('flip'):
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im.save(f'cut/{name}.png')
    credits.append(f"{name}: {p.get('credit', '')} | {p['url']}")
    previews.append(im)
    print(name, im.size)
open('CREDITS.txt', 'w', encoding='utf-8').write('\n'.join(credits) + '\n')
sheet = Image.new('RGB', (420 * len(previews), 440), (0, 170, 0))
for i, im in enumerate(previews):
    t = im.copy(); t.thumbnail((400, 420)); sheet.paste(t, (i * 420 + 10, 10), t)
sheet.save('check/cuts.jpg', quality=90)
