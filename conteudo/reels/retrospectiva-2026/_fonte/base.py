#!/usr/bin/env python3
"""Monta a base visual da retrospectiva 2026 (sem áudio), com cortes na batida da trilha A.

Batida da trilha A: 120 BPM, tempos em 0,04 + 0,5·k s. Saída: base.mp4 (1080x1920, 30 fps, 62 s).
Uso: python3 base.py
"""
import os
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
BRUTOS = os.path.join(AQUI, '..', '_brutos')
SEG = os.path.join(AQUI, 'seg')
COR = 'eq=contrast=1.06:saturation=1.1:brightness=0.01,unsharp=5:5:0.5,vignette=PI/5'

# (duração, fonte, entrada na fonte, velocidade, enquadramento, efeito)
# enquadramento: None = cheio | ('topo', f[, x]) = só a parte de cima (f da altura; x = 0 esquerda a 1 direita)
#                | ('baixo', y0) = a partir de y0
# efeito: '' | 'preto' (entra do preto) | 'branco' (entra do branco)
EDL = [
    # 2026 · gancho, em câmera lenta
    (1.54, 'v11-am3.mp4', 33.35, 0.6, ('baixo', 0.22), ''),
    (1.50, 'v04.mp4', 0.8, 0.6, None, ''),
    # JAN · o time (fotos impressas)
    (2.50, 'fotos/p04.jpg', 0, 1, None, ''),
    (2.50, 'fotos/p02.jpg', 0, 1, None, ''),
    (3.00, 'fotos/p03.jpg', 0, 1, None, ''),
    (1.00, 'v05.mp4', 0.2, 1, None, ''),
    (2.00, 'v07.mp4', 1.9, 0.8, None, ''),
    # OUT · as portas se abrem
    (3.00, 'v10.mp4', 0.0, 1, None, 'preto'),
    (3.00, 'v09.mp4', 2.0, 0.9, None, ''),
    # OUT → DEZ · montagem sortida; as imagens acompanham as palavras da Carla
    (1.00, 'v08.mp4', 0.9, 1, None, ''),            # "E aí tudo
    (1.00, 'v03.mp4', 1.9, 1, None, ''),            #  ganhou rosto."
    (1.00, 'v01.mp4', 4.9, 1, None, ''),            # Barbearia,
    (0.50, 'v02.mp4', 0.3, 1, None, ''),            # salão,
    (1.00, 'v03.mp4', 7.0, 1, None, ''),            # clínica,
    (1.00, 'v12-villa-depoimento.mp4', 24.5, 1, ('topo', 0.66), ''),  # coworking,
    (1.00, 'v11-am3.mp4', 28.85, 1, None, ''),      # loja de carro…
    (1.00, 'v10.mp4', 5.5, 1, None, ''),            # Cada visita,
    (1.50, 'v05.mp4', 1.9, 1, None, ''),            # cada gravação,
    (1.00, 'v04.mp4', 3.2, 1, None, ''),            # cada conversa
    (1.50, 'v03.mp4', 9.9, 1, None, ''),            # virou parceria.
    (0.50, 'v01.mp4', 0.4, 1, None, ''),
    (1.00, 'v11-am3.mp4', 36.0, 1, ('baixo', 0.22), ''),
    (0.50, 'v02.mp4', 8.6, 1, None, ''),
    (0.50, 'v10.mp4', 9.5, 1, None, ''),
    (1.00, 'v06.mp4', 0.5, 1, None, ''),
    (1.00, 'v09.mp4', 3.7, 1, None, ''),
    (1.00, 'v04.mp4', 4.7, 1, None, ''),
    (1.00, 'v08.mp4', 1.6, 1, None, ''),
    # DEZ · depoimento em câmera lenta (o cartão da citação cobre a legenda gravada)
    (3.00, 'v12-villa-depoimento.mp4', 0.35, 0.46, None, ''),
    (2.00, 'v12-villa-depoimento.mp4', 4.7, 0.6, None, ''),
    (2.50, 'v12-villa-depoimento.mp4', 7.76, 0.36, None, ''),
    (3.50, 'fotos/p05.jpg', 0, 1, None, ''),
    # 2027 · fecho
    (7.20, 'fotos/p01.jpg', 0, 1, None, 'branco'),
    (5.76, 'cor', 0, 1, None, ''),  # a cena dos fogos (final.html) entra por cima em 55,54 s
]


def enquadrar(enq):
    if enq is None:
        return 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
    tipo, v = enq[:2]
    lado = enq[2] if len(enq) > 2 else 0.5
    if tipo == 'topo':
        c = f"crop='min(iw,ih*{v}*9/16)':'ih*{v}':'(iw-min(iw,ih*{v}*9/16))*{lado}':0"
    else:
        c = f"crop='min(iw,ih*{1-v}*9/16)':'ih*{1-v}':'(iw-min(iw,ih*{1-v}*9/16))/2':'ih*{v}'"
    return c + ',scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'


def segmento(i, item, n):
    dur, fonte, ent, vel, enq, efeito = item
    src = os.path.join(BRUTOS, fonte)
    out = os.path.join(SEG, f'{i:02d}.mp4')
    fades = []
    if 'preto' in efeito:
        fades.append('fade=t=in:st=0:d=0.45:color=black')
    if 'branco' in efeito:
        fades.append('fade=t=in:st=0:d=0.35:color=white')
    if fonte == 'cor':
        vf = 'null'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-t', f'{dur + 0.5}', '-i', 'color=0x0B0B13:s=1080x1920:r=30']
    elif fonte.endswith('.jpg'):
        # foto preparada por fotos.py (2160x3840), com aproximação lenta
        vf = (f"zoompan=z='1+0.06*on/{n}':d=1:x='iw/2-(iw/zoom/2)':y='ih*0.42-(ih/zoom*0.42)':s=1080x1920:fps=30")
        cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', f'{dur + 0.5}', '-i', src]
    else:
        vf = f'setpts=PTS/{vel},'
        if vel < 1:  # quadros intermediários por movimento, para a câmera lenta não engasgar
            vf += 'minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,'
        vf += f'fps=30,{enquadrar(enq)}'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{ent}', '-t', f'{dur * vel + 0.1}', '-i', src]
        if vel < 1:
            vf += ',tpad=stop_mode=clone:stop_duration=0.5'
    vf += f',trim=end_frame={n},setpts=PTS-STARTPTS'
    if not fonte.endswith('.jpg') and fonte != 'cor':
        vf += ',' + COR
    if fades:
        vf += ',' + ','.join(fades)
    vf += ',format=yuv420p'
    cmd += ['-vf', vf, '-an', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', out]
    subprocess.run(cmd, check=True)
    return out, n


def main():
    os.makedirs(SEG, exist_ok=True)
    lista, total = [], 0
    for i, item in enumerate(EDL):
        fim = round(sum(x[0] for x in EDL[:i + 1]) * 30)
        out, n = segmento(i, item, fim - total)
        lista.append(out)
        total += n
    with open(os.path.join(SEG, 'lista.txt'), 'w') as f:
        f.writelines(f"file '{p}'\n" for p in lista)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i',
                    os.path.join(SEG, 'lista.txt'), '-c', 'copy', os.path.join(AQUI, 'base.mp4')], check=True)
    print('base.mp4', total, 'quadros', total / 30, 's')


if __name__ == '__main__':
    main()
