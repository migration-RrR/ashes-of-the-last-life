#!/usr/bin/env python3
"""Генератор иконки приложения: Эйдан (пиксель-арт) на тёмном фоне с углями.
Запуск: python3 tools/make-icon.py  (нужен Pillow). Результат: android-icon/ (+ icon-1024.png, icon-512.png)."""
import os, random
from PIL import Image, ImageDraw
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
out = os.path.join(root, 'android-icon'); res = os.path.join(out, 'res')
G, S = 128, 8                      # сетка 128x128, один «пиксель» = 8 px на мастере 1024
hero = Image.open(os.path.join(out, 'aidan.png')).convert('RGBA')   # 80x100
def hexc(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5)) + (255,)

# ---------- фон ----------
ramp = [hexc(c) for c in ('#07080d', '#0e0b14', '#17101c', '#241625', '#352035', '#4a2c43')]
bg = Image.new('RGBA', (G, G)); px = bg.load()
cx, cy = 64, 52
for y in range(G):
    for x in range(G):
        r = ((x - cx) ** 2 + ((y - cy) * 1.05) ** 2) ** .5 / 64
        k = max(0, 1 - r * 1.05)
        lvl = min(len(ramp) - 1, int(k * len(ramp) * 1.25))
        # тлеющий жар снизу
        heat = max(0, (y - 96) / 32)
        c = ramp[lvl]
        if heat > 0:
            h = int(heat * 5.2)
            ember = [hexc(v) for v in ('#1a0d12', '#2e1212', '#4a1a12', '#6e2610', '#8e3410', '#b2480f')][min(5, h)]
            c = ember if h > lvl else c
        px[x, y] = c
rnd = random.Random(7)
cols = [hexc(v) for v in ('#ffb347', '#ff7a2a', '#e04a1f', '#ffd27a', '#8a8a96', '#5a5a68')]
d = ImageDraw.Draw(bg)
for _ in range(70):
    x, y = rnd.randrange(2, G - 2), rnd.randrange(2, G - 2)
    if 18 < x < 110 and 10 < y < 92 and rnd.random() < .85:   # не рисуем поверх головы
        continue
    c = rnd.choice(cols[:4]) if y > 60 else rnd.choice(cols)
    d.point((x, y), fill=c)
    if rnd.random() < .18: d.point((x, y + 1), fill=c)
bg = bg.resize((1024, 1024), Image.NEAREST)

# ---------- персонаж ----------
fg = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0))
big = hero.resize((80 * S, 100 * S), Image.NEAREST)
fg.alpha_composite(big, ((1024 - 640) // 2, 1024 - 800))

# ---------- сборка ----------
full = bg.copy(); full.alpha_composite(fg)
def rounded(im, rad):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], rad, fill=255)
    o = im.copy(); o.putalpha(m); return o
def circle(im):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, im.width - 1, im.height - 1], fill=255)
    o = im.copy(); o.putalpha(m); return o
def rs(im, n): return im.resize((n, n), Image.LANCZOS if n < 1024 else Image.NEAREST)

full.convert('RGB').save(os.path.join(out, 'icon-1024.png'))
rs(full, 512).convert('RGB').save(os.path.join(out, 'icon-512.png'))
dens = {'mdpi': (48, 108), 'hdpi': (72, 162), 'xhdpi': (96, 216), 'xxhdpi': (144, 324), 'xxxhdpi': (192, 432)}
for n, (leg, ad) in dens.items():
    dd = os.path.join(res, 'mipmap-' + n); os.makedirs(dd, exist_ok=True)
    rs(rounded(full, 1024 * 18 // 100), leg).save(os.path.join(dd, 'ic_launcher.png'))
    rs(circle(full), leg).save(os.path.join(dd, 'ic_launcher_round.png'))
    rs(fg, ad).save(os.path.join(dd, 'ic_launcher_foreground.png'))
    rs(bg, ad).convert('RGB').save(os.path.join(dd, 'ic_launcher_background.png'))
ad = os.path.join(res, 'mipmap-anydpi-v26'); os.makedirs(ad, exist_ok=True)
xml = '<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n    <background android:drawable="@mipmap/ic_launcher_background"/>\n    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n</adaptive-icon>\n'
for f in ('ic_launcher.xml', 'ic_launcher_round.xml'):
    open(os.path.join(ad, f), 'w').write(xml)
print('OK: android-icon/')
