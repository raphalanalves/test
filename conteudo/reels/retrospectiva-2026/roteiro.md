# Retrospectiva Malvora 2026 · roteiro v2 (aprovado em 31/12)

**Pedido do Rapha (31/12):**
- usar o material sortido de todos os clientes, sem ordem por cliente;
- mostrar o entrosamento e o atendimento da Malvora;
- contar o ano todo: a criação da empresa em janeiro, as portas abertas em outubro e os laços com os clientes desde o
  início;
- é um vídeo de fechamento.

**Duração:** cerca de 60 s, vertical 1080×1920.
**Áudio:** só a narração da Carla (ElevenLabs) e uma trilha própria (ElevenLabs), sem nenhum áudio original. A trilha
é gerada depois da narração, no tamanho e nas viradas dela.
**Brutos:** em `_brutos/`, fora do git, porque mostram rostos de clientes e do time.

## O que as retrospectivas que engajam têm em comum (pesquisa de 31/12) e como entra aqui
1. **Abrir com o melhor momento, não com a logo.** Entra assim: o vendedor da AM3 com o carro de laço e o sorriso da
   Roseli, em câmera lenta, logo no primeiro segundo.
2. **Uma linha do tempo visível dá a sensação de caminho e segura a atenção até o fim.** Entra assim: o selo
   "JAN → OUT → DEZ" no canto, avançando com a história, inspirado no contador "0X / 08" da referência analisada em
   24/12.
3. **Uma voz humana conduzindo** (a agência iD/TBWA fez a retrospectiva com a voz da CEO). Entra assim: a voz da Carla,
   com pausas.
4. **Bastidores junto com o resultado,** com pessoas e não com gráficos. Entra assim: o time gravando e rindo com os
   clientes, intercalado com os espaços deles.
5. **Câmera lenta nos rostos e corte rápido no refrão.** Entra assim: cortes na batida na montagem e câmera lenta nos
   sorrisos.
6. **Fechar agradecendo e dizendo uma coisa só sobre o ano seguinte.** Na legenda, uma pergunta simples.
7. **Postar entre o Natal e o Ano Novo, ou na primeira semana de janeiro.** Entra assim: 01/01 ou 02/01, à noite.

## Roteiro
| Tempo | Selo | Imagem (sortida) | Carla | Música |
|---|---|---|---|---|
| 0–3 s | 2026 | Câmera lenta: AM3, o carro de laço vermelho (zoom tira a legenda deles), e a Roseli sorrindo (v12) | "Tem coisa que não cabe em relatório." | Nota longa e respiração |
| 3–14 s | JAN | f04 (evento), f03 (chocolate), f02 (notebooks em campo), telas do portal e do WhatsApp sendo construídas | "Em janeiro, era só uma ideia e um time pequeno, acreditando que nenhum cliente deveria ficar sem resposta." | Crescendo suave |
| 14–18 s | OUT | v09: escada e pista de LED acendendo (as portas se abrindo) | "Em outubro… a gente abriu as portas." | Virada para o refrão |
| 18–40 s | OUT → DEZ | Montagem sortida, um corte por batida, alternando bastidor e cliente: v05 (estabilizador), v02 (KJ Beauty), v07 (risada no tripé), v01 (barbearia de Natal), v11 (neon da AM3), v06 (gravação na barbearia), v03 (recepção e sala de espera), v08 e v10 (espaço com jardim), v04 (conversa na barbearia, sem som) | "E aí tudo ganhou rosto. Barbearia, salão, clínica, coworking, loja de carro… Cada visita, cada gravação, cada conversa virou parceria." | Refrão animado |
| 40–46 s | DEZ | v12: a Roseli falando, plano limpo, sem som, com a legenda "Ganhei um presente: tempo." | (silêncio) | A música recua, só piano e batida |
| 46–49 s | DEZ | f05: risada na poltrona de massagem | "Teve muito trabalho… e um pouco de descanso também." | Pausa e volta |
| 49–60 s | 2027 | f01 (foto de Natal com 5 pessoas), depois o símbolo da Malvora | "A cada cliente que confiou na gente, e a cada pessoa desse time: obrigado. Em 2027, seguimos juntos." | Final cheio e fim suave |

**Contagem:** cerca de 90 palavras, com pausas.
**Legenda (rascunho):** "De uma ideia em janeiro às portas abertas em outubro. Obrigado a cada cliente que virou
parceiro. Qual foi o seu momento com a Malvora em 2026? 💚💜"

## Material
**Já temos:**
- AM3 Veículos: post de 16/11, autorizado;
- Villa: depoimento bruto da Roseli, autorizado;
- KJ Beauty, as barbearias e os espaços de v01 a v10;
- 5 fotos do time.

**Seria bom ter (opcional):** alguma coisa do começo do ano, como o primeiro protótipo, a primeira logo, uma foto de
reunião, um print antigo. Sem isso, o bloco de janeiro usa as fotos do time e telas do portal recriadas.

## A confirmar
- A autorização de cada pessoa do time e dos clientes que aparecem, além da AM3 e da Villa.
- Se v03 e f01 são da Villa (mesma decoração de Natal), para o fecho não citar errado.

## Montagem v1 (31/12)
- **Duração:** 61 s. Trilha A (cinemática), escolhida pelo Rapha. Cortes na batida (120 BPM).
- **Diferenças para o roteiro:** a abertura usa o v04 no lugar da Roseli, que fica só no depoimento; o v10 e o v09 fazem
  as portas se abrindo; as imagens da montagem acompanham as palavras da Carla; não há telas do portal no bloco de
  janeiro.
- **Fotos:** montadas como foto impressa, para ninguém ficar cortado. As selfies foram desespelhadas e os nomes, a
  empresa e o QR dos crachás do evento, apagados.
- **Citação da Roseli:** é um resumo da fala dela ("ganhei um presente… que todo mundo gostaria de ganhar… tempo").
- **Refazer:** em `_fonte/`: `fotos.py`, `base.py`, `node render.js`, `montar.sh`.

## Capa (31/12)
- `capa-instagram.jpg`: cena realista gerada por IA (ElevenLabs, gpt-image-2.5), com `capa-guia.png` como guia do símbolo.
  O título e o trecho que completa o arco são aplicados em `capa-real.html`. A multidão é gerada, não são pessoas reais.
- **Refazer:** ampliar `ceu-real-v1.png` para `ceu-real-1080.png` (1080x1920) e rodar `node capa.js capa-real.html`.
- **Versões descartadas:** varal de fotos (`capa-varal.html`) e fogos desenhados (`capa.html`).

## Montagem v2 (31/12): final com fogos
- **Duração:** 62 s. A partir de 55,5 s entra a cena da capa animada (`final.html`): foguetes sobem, estouram na batida e
  as faíscas desenham o símbolo.
- **Música:** o refrão da trilha volta em 56,04 s, junto com o primeiro estouro, e some aos poucos no fim.
- **Refazer só o áudio:** `./montar.sh audio`.
