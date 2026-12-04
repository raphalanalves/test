# Materiais da Malvora para o time compartilhar no WhatsApp (04/12/2026)

Fundo escuro com transições leves entre as cores de cada produto (água no WhatsApp, violeta no Instagram,
neutro no Time), logos oficiais e rodapé "Integrado com". **Sem preços.** Resultados são **ilustrativos** e
estão marcados assim em cada peça.

## Imagens (1080×1350, exportadas em 2160×2700)
| Arquivo | Assunto |
|---|---|
| `imagens/01-malvora.png` | Capa: o que a Malvora faz e os 3 produtos |
| `imagens/02-whatsapp.png` | WhatsApp com IA: responde, agenda e lembra, chama a equipe |
| `imagens/03-whatsapp-no-portal.png` | Conversas, Agenda e Clientes no portal |
| `imagens/04-instagram.png` | Instagram com IA: comentário vira conversa |
| `imagens/05-instagram-no-portal.png` | Calendário, Desempenho e Respostas da semana |
| `imagens/06-instagram-e-whatsapp.png` | Jornada: Instagram → Direct → WhatsApp → Agenda → Lembrete → Volta |
| `imagens/07-time-especializado.png` | Time especializado e consultorias (sem valores) |

## PDF (`malvora-apresentacao.pdf`, 10 páginas, 1,2 MB, fontes embutidas)
Capa · O que a Malvora faz · WhatsApp · WhatsApp no portal · Resultados (funil, dados ilustrativos) · Instagram ·
Instagram no portal · Instagram + WhatsApp · Time especializado · Como começar (teste grátis, configuração,
consultorias, site e @malvora_hub).

## Telas
Todas as telas são **reais do portal** (tema escuro), da empresa fictícia "Studio Aurora", criada só no banco de
testes por `fonte/empresa-demo-seed.py` (não vai para o portal). Nenhum dado de cliente real.

## Como regenerar
1. Rodar o seed no banco de testes do portal e transformar os dumps em HTML local.
2. `node fonte/capel.js <scratchpad> fonte/jobs.json` (recortes `t-*.png`).
3. `python3 fonte/gen/gerar.py fonte/src` e `node fonte/render.js fonte/src <páginas>`.
4. PDF leve (04/12): `node fonte/fundos.js fonte/src <páginas>` (fundo de cada página em JPEG),
   `python3 fonte/gen/montar_pdf.py fonte/src` e `node fonte/pdf1.js fonte/src/apresentacao-pdf.html saida.pdf`.
   Não use mais o `pdf.js` antigo: os degradês com transparência deixavam o PDF lento no celular.

## Peso do PDF (04/12)
Antes: 2,6 MB e ~2,5 s para desenhar cada página (medido no servidor a 150 dpi). Depois: 1,2 MB e 0,4 a 0,7 s
por página, com o mesmo visual (fundo pronto em JPEG, telas em JPEG reduzido, fontes uma vez só).

## Medidas
Cores do produto mais presentes desde 04/12 (verde nas páginas do WhatsApp, violeta nas do Instagram, verde e
violeta juntos na jornada). Contraste medido no ponto mais claro do fundo: texto pequeno (rodapé, legendas,
"Integrado com") no mínimo 5,7:1; título acima de 12:1. Nenhuma peça tem conteúdo encostando no rodapé (menor folga: 11 px na peça do WhatsApp, 30 px no Instagram no portal) nem rolagem lateral.

## Pendente
- Logo oficial do AppBarber em alta resolução (hoje é a do portal, convertida para branco).
- Catálogo da Malu alinhado em 04/12 (Calendário e Desempenho disponíveis, sem preço próprio). Falta aplicar no
  portal pelo T1: `conteudo/anuncios/dez-malvora-social/prompt-t1-malu-alinhar-calendario-e-desempenho.md`.
