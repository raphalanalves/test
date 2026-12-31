#!/usr/bin/env python3
"""Prepara as fotos: desespelha as selfies, apaga nomes/QR dos crachás e monta como foto impressa em fundo da marca."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageOps

AQUI = os.path.dirname(os.path.abspath(__file__))
BRUTOS = os.path.join(AQUI, '..', '_brutos')
SAIDA = os.path.join(BRUTOS, 'fotos')  # mostra rostos: fora do git
E = 2  # escala interna, para a aproximação lenta não tremer


def fundo():
    g = Image.new('RGB', (108, 192), (11, 11, 19))
    d = ImageDraw.Draw(g)
    d.ellipse((-40, 10, 60, 100), fill=(8, 58, 56))
    d.ellipse((60, 100, 150, 190), fill=(42, 35, 88))
    return g.filter(ImageFilter.GaussianBlur(26)).resize((1080 * E, 1920 * E), Image.LANCZOS)


def impressa(im, ang):
    w, h, b = 810 * E, 1080 * E, 24 * E
    p = Image.new('RGBA', (w + 2 * b, h + 2 * b), (250, 250, 252, 255))
    p.paste(im.resize((w, h), Image.LANCZOS), (b, b))
    p = p.rotate(ang, expand=True, resample=Image.BICUBIC)
    g = fundo().convert('RGBA')
    x, y = (g.width - p.width) // 2, 815 * E - p.height // 2
    s = Image.new('RGBA', g.size, (0, 0, 0, 0))
    s.paste((0, 0, 0, 170), (x, y + 22 * E), p.split()[3])
    g.alpha_composite(s.filter(ImageFilter.GaussianBlur(24 * E)))
    g.alpha_composite(p, (x, y))
    return g.convert('RGB')


def main():
    os.makedirs(SAIDA, exist_ok=True)
    f = {n: Image.open(os.path.join(BRUTOS, f'f0{n}.jpg')).convert('RGB') for n in range(1, 6)}
    for n in (3, 4, 5):
        f[n] = ImageOps.mirror(f[n])
    # crachás do evento: suaviza só a área branca com nome, empresa e QR
    m = Image.new('L', f[4].size, 0)
    d = ImageDraw.Draw(m)
    for poly in ([(170, 806), (262, 812), (258, 864), (166, 858)], [(240, 966), (338, 980), (326, 1062), (232, 1040)],
                 [(404, 1176), (532, 1240), (512, 1280), (372, 1280)]):
        d.polygon(poly, fill=255)
    f[4] = Image.composite(f[4].filter(ImageFilter.GaussianBlur(7)), f[4], m.filter(ImageFilter.GaussianBlur(3)))
    for n, ang in ((1, 0), (2, 1.6), (3, -1.4), (4, -1.8)):
        impressa(f[n], ang).save(os.path.join(SAIDA, f'p0{n}.jpg'), quality=94)
    a = f[5]
    a.crop(((a.width - 720) // 2 - 60, 0, (a.width - 720) // 2 + 660, 1280)).resize((1080 * E, 1920 * E), Image.LANCZOS).save(
        os.path.join(SAIDA, 'p05.jpg'), quality=94)


if __name__ == '__main__':
    main()
