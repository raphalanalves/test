#!/usr/bin/env python3
"""ceu-final.jpg → ceu-vazio.jpg: a mesma cena antes dos fogos, com céu liso e multidão mais escura."""
import os
from PIL import Image, ImageEnhance, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + '/'
im = Image.open(D + 'ceu-final.jpg').convert('RGB')
w, h = im.size
s = im.resize((270, 480), Image.LANCZOS)
for _ in range(3):
    s = s.filter(ImageFilter.MinFilter(9))
s = ImageEnhance.Color(s.filter(ImageFilter.GaussianBlur(30))).enhance(.35).resize((w, h), Image.BICUBIC)
esc = ImageEnhance.Brightness(im).enhance(.72)
# cor do céu logo acima da cidade, para a emenda não aparecer
alvo = esc.crop((330, 1330, 750, 1400)).filter(ImageFilter.GaussianBlur(30)).resize((1, 1)).getpixel((0, 0))
g = Image.new('L', (1, h))
g.putdata([int(255 * min(1, max(0, (y - 500) / 760))) for y in range(h)])
s = Image.composite(Image.new('RGB', (w, h), alvo), s, g.resize((w, h)))
m = Image.new('L', (1, h))
def sv(v): v = min(1, max(0, v)); return v * v * (3 - 2 * v)
m.putdata([int(255 * sv((y - 1240) / 130)) for y in range(h)])
out = Image.composite(esc, s, m.resize((w, h)))
# grão leve, para não dar faixas no céu
n = Image.effect_noise((w, h), 9).convert('RGB')
Image.blend(out, Image.composite(n, out, Image.new('L', (w, h), 255)), .025).save(D + 'ceu-vazio.jpg', quality=95)
