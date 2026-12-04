"""Monta src/apresentacao-pdf.html: as 10 páginas num documento só (fontes uma vez), com o fundo de cada página já
pronto em JPEG (src/fundo/, gerado por fundos.js) e as telas em JPEG reduzido (src/pdf/). Os degradês com
transparência e o grão ficam fora do PDF porque deixavam o PDF lento para abrir no celular."""
import re, sys, pathlib
SRC = pathlib.Path(sys.argv[1])
P = "capa malvora whatsapp wa-portal resultados instagram ig-portal juntos time comecar".split()
corpos, css = [], []
for n in P:
    h = (SRC / f"{n}.html").read_text()
    cls = re.search(r'<main class="peca ([^"]+)">', h).group(1)
    corpos.append(re.search(r"(<main .*</main>)", h, re.S).group(1))
    css.append(f".peca.{cls}{{background:url(fundo/{n}.jpg) 0 0/1080px 1350px no-repeat!important}}")
troca = (SRC / "pdf/troca.css").read_text()
extra = ("html,body{height:auto!important}.peca{box-shadow:none!important;break-after:page;page-break-after:always}"
         ".peca:last-child{break-after:auto;page-break-after:auto}.peca::before,.grao{display:none!important}"
         ".painel,.tela-moldura{box-shadow:none!important}.marca img{content:url(simbolo-pdf.png)}")
(SRC / "apresentacao-pdf.html").write_text(
    f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Malvora · apresentação</title>'
    f'<link rel="stylesheet" href="base.css"><style>{troca}{"".join(css)}{extra}</style></head>'
    f'<body>{"".join(corpos)}</body></html>')
