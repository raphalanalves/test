# Copia os posts de 26/11 a 31/12 do GitHub para o SharePoint "Malvora Marketing" (pasta sincronizada pelo OneDrive).
# Uso: powershell -ExecutionPolicy Bypass -File copiar-para-sharepoint-dez.ps1
$ErrorActionPreference = "Stop"
$base = "https://raw.githubusercontent.com/raphalanalves/test/master/conteudo"
$raiz = Get-ChildItem $env:USERPROFILE -Directory -Recurse -Depth 2 -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -like "Malvora Marketing*Documentos*" -or $_.Name -like "Documentos*Malvora Marketing*" } | Select-Object -First 1
if (-not $raiz) { throw "Pasta sincronizada do Malvora Marketing não encontrada. Clique em Sincronizar na biblioteca Documentos do site." }
$ig = Join-Path $raiz.FullName "01 Conteúdo orgânico\Instagram"
$itens = @(
  @{ pasta = "03 Publicados\2026-11\2026-11-26 10h Stories Como funciona"; arquivos = @("stories-como-funciona/como-funciona-1.jpg", "stories-como-funciona/como-funciona-2.jpg", "stories-como-funciona/como-funciona-3.jpg", "stories-como-funciona/como-funciona-4.jpg") },
  @{ pasta = "03 Publicados\2026-11\2026-11-27 09h Stories Segmentos"; arquivos = @("stories-segmentos/segmentos-1.jpg", "stories-segmentos/segmentos-2.jpg", "stories-segmentos/segmentos-3.jpg", "stories-segmentos/segmentos-4.jpg") },
  @{ pasta = "03 Publicados\2026-11\2026-11-28 09h Stories Duvidas"; arquivos = @("stories-duvidas/duvidas-1.jpg", "stories-duvidas/duvidas-2.jpg", "stories-duvidas/duvidas-3.jpg", "stories-duvidas/duvidas-4.jpg", "stories-duvidas/duvidas-5.jpg") },
  @{ pasta = "03 Publicados\2026-11\2026-11-29 10h Stories Indicacoes"; arquivos = @("stories-indicacoes/indicacoes-1.jpg", "stories-indicacoes/indicacoes-2.jpg") },
  @{ pasta = "03 Publicados\2026-11\2026-11-26 Destaque Comece aqui"; arquivos = @("stories-comece-aqui/comece-aqui-1.png", "stories-comece-aqui/comece-aqui-2.png", "stories-comece-aqui/comece-aqui-3.jpg", "stories-comece-aqui/comece-aqui-4.png") },
  @{ pasta = "03 Publicados\2026-11\2026-11-26 Capas dos destaques"; arquivos = @("destaques/capa-comece.png", "destaques/capa-duvidas.png", "destaques/capa-funciona.png", "destaques/capa-indicacoes.png", "destaques/capa-lancamento.png", "destaques/capa-segmentos.png") },
  @{ pasta = "03 Publicados\2026-11\2026-11-29 Capas da grade (trocadas pelo app)"; arquivos = @("capas-grade/capa-2026-10-31-DfLSf4bDzoA.jpg", "capas-grade/capa-2026-11-01-DfN3Ws9CFIR.jpg", "capas-grade/capa-2026-11-03-DfSzIefAm98.jpg", "capas-grade/capa-2026-11-04-DfUuubfEprD.jpg", "capas-grade/capa-2026-11-06-DfaobfdDBQn.jpg", "capas-grade/capa-2026-11-08-Dffx-E0ETqn.jpg", "capas-grade/capa-2026-11-10a-Dfi5q4wjATD.jpg", "capas-grade/capa-2026-11-10b-Dfj25RJEdD9.jpg", "capas-grade/capa-2026-11-10c-Dfk0sViiURg.jpg", "capas-grade/capa-2026-11-11b-Dfngbp4mbXn.jpg", "capas-grade/capa-2026-11-14a-DfuerJRJdF_.jpg", "capas-grade/capa-2026-11-14b-DfvOvT1EuiX.jpg", "capas-grade/LEIA.md") },
  @{ pasta = "02 Aprovados e agendados\2026-12-01 12h Reel Malvora Social"; arquivos = @("reel-malvora-social/reel-malvora-social.mp4", "reel-malvora-social/reel-malvora-social-capa.jpg", "sharepoint-legendas/reel-malvora-social.txt") },
  @{ pasta = "02 Aprovados e agendados\2026-12-02 10h Story Por dentro do portal (Agenda)"; arquivos = @("stories-diarios-dez/story-02-12-portal.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-03 12h Carrossel Malvora Social"; arquivos = @("carrossel-malvora-social/carrossel-1.jpg", "carrossel-malvora-social/carrossel-2.jpg", "carrossel-malvora-social/carrossel-3.jpg", "carrossel-malvora-social/carrossel-4.jpg", "carrossel-malvora-social/carrossel-5.jpg", "sharepoint-legendas/carrossel-malvora-social.txt") },
  @{ pasta = "02 Aprovados e agendados\2026-12-04 12h Reel Visao 2027 duvida 1"; arquivos = @("visao-2027/reel-duvida-1/reel-visao-2027-duvida-1.mp4", "visao-2027/reel-duvida-1/capa.jpg", "sharepoint-legendas/reel-duvida-1.txt") },
  @{ pasta = "02 Aprovados e agendados\2026-12-05 10h Story Repost Reel duvida 1"; arquivos = @("stories-diarios-dez/story-05-12-repost.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-06 10h Stories Visao 2027 (postar pelo app)"; arquivos = @("visao-2027/stories-06-12/visao-06-12-1.jpg", "visao-2027/stories-06-12/visao-06-12-2.jpg", "visao-2027/stories-06-12/visao-06-12-3.jpg", "visao-2027/stories-06-12/LEIA.md") },
  @{ pasta = "02 Aprovados e agendados\2026-12-07 10h Story Dica da semana"; arquivos = @("stories-diarios-dez/story-07-12-dica.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-08 12h Reel 3 perguntas Malvora Social"; arquivos = @("reel-3-respostas/reel-3-respostas.mp4", "reel-3-respostas/reel-3-respostas-capa.jpg", "sharepoint-legendas/reel-3-respostas.txt") },
  @{ pasta = "02 Aprovados e agendados\2026-12-09 09h Stories Enquete (postar pelo app)"; arquivos = @("stories-enquete-caixinha/enquete-1.jpg", "stories-enquete-caixinha/enquete-2.jpg", "stories-enquete-caixinha/enquete-3.jpg", "stories-enquete-caixinha/LEIA.md") },
  @{ pasta = "02 Aprovados e agendados\2026-12-10 12h Carrossel Comentario ou direct"; arquivos = @("carrossel-comentario-ou-direct/carrossel-1.jpg", "carrossel-comentario-ou-direct/carrossel-2.jpg", "carrossel-comentario-ou-direct/carrossel-3.jpg", "carrossel-comentario-ou-direct/carrossel-4.jpg", "carrossel-comentario-ou-direct/carrossel-5.jpg", "carrossel-comentario-ou-direct/carrossel-6.jpg", "sharepoint-legendas/carrossel-comentario-ou-direct.txt") },
  @{ pasta = "02 Aprovados e agendados\2026-12-11 09h Stories Caixinha (postar pelo app)"; arquivos = @("stories-enquete-caixinha/caixinha-1.jpg", "stories-enquete-caixinha/caixinha-2.jpg", "stories-enquete-caixinha/LEIA.md") },
  @{ pasta = "02 Aprovados e agendados\2026-12-12 12h Carrossel Visao 2027 duvida 2"; arquivos = @("visao-2027/carrossel-duvida-2/carrossel-1.jpg", "visao-2027/carrossel-duvida-2/carrossel-2.jpg", "visao-2027/carrossel-duvida-2/carrossel-3.jpg", "visao-2027/carrossel-duvida-2/carrossel-4.jpg", "visao-2027/carrossel-duvida-2/carrossel-5.jpg", "visao-2027/carrossel-duvida-2/carrossel-6.jpg", "sharepoint-legendas/carrossel-duvida-2.txt") },
  @{ pasta = "02 Aprovados e agendados\2026-12-13 10h Story Leve"; arquivos = @("stories-diarios-dez/story-13-12-leve.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-14 10h Story Dica da semana"; arquivos = @("stories-diarios-dez/story-14-12-dica.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-15 12h Carrossel Visao 2027 duvida 3"; arquivos = @("visao-2027/carrossel-duvida-3/carrossel-1.jpg", "visao-2027/carrossel-duvida-3/carrossel-2.jpg", "visao-2027/carrossel-duvida-3/carrossel-3.jpg", "visao-2027/carrossel-duvida-3/carrossel-4.jpg", "visao-2027/carrossel-duvida-3/carrossel-5.jpg", "sharepoint-legendas/carrossel-duvida-3.txt") },
  @{ pasta = "02 Aprovados e agendados\2026-12-16 10h Story Por dentro do portal (Lembrete)"; arquivos = @("stories-diarios-dez/story-16-12-portal.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-17 12h Reel Visao 2027 duvida 4"; arquivos = @("visao-2027/reel-duvida-4/reel-visao-2027-duvida-4.mp4", "visao-2027/reel-duvida-4/capa.jpg", "sharepoint-legendas/reel-duvida-4.txt") },
  @{ pasta = "02 Aprovados e agendados\2026-12-18 10h Story Numero da semana"; arquivos = @("stories-diarios-dez/story-18-12-numero.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-19 10h Story Repost Reel duvida 4"; arquivos = @("stories-diarios-dez/story-19-12-repost.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-20 10h Story Leve"; arquivos = @("stories-diarios-dez/story-20-12-leve.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-21 10h Story Dica da semana (recesso)"; arquivos = @("stories-diarios-dez/story-21-12-dica.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-22 10h Story Duvida do dia"; arquivos = @("stories-diarios-dez/story-22-12-duvida.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-23 10h Story Por dentro do portal (Relatorios)"; arquivos = @("stories-diarios-dez/story-23-12-portal.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-24 10h Stories Natal"; arquivos = @("visao-2027/stories-natal-virada/natal-1.jpg", "visao-2027/stories-natal-virada/natal-2.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-25 10h Story Leve (Natal)"; arquivos = @("stories-diarios-dez/story-25-12-leve.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-26 10h Story Mito ou verdade"; arquivos = @("stories-diarios-dez/story-26-12-mito.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-27 10h Story Leve"; arquivos = @("stories-diarios-dez/story-27-12-leve.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-28 10h Story Dica da semana (2027)"; arquivos = @("stories-diarios-dez/story-28-12-dica.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-29 10h Story Duvida do dia (cancelar)"; arquivos = @("stories-diarios-dez/story-29-12-duvida.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-30 10h Story Por dentro do portal (Malvora Social)"; arquivos = @("stories-diarios-dez/story-30-12-portal.jpg") },
  @{ pasta = "02 Aprovados e agendados\2026-12-31 10h Stories Virada"; arquivos = @("visao-2027/stories-natal-virada/virada-1.jpg", "visao-2027/stories-natal-virada/virada-2.jpg") }
)
$n = 0
foreach ($i in $itens) {
  $destino = Join-Path $ig $i.pasta
  New-Item -ItemType Directory -Force -Path $destino | Out-Null
  foreach ($a in $i.arquivos) {
    $nome = Split-Path $a -Leaf
    if ($nome -like "*.txt" -and $a -like "sharepoint-legendas/*") { $nome = "legenda.txt" }
    $arq = Join-Path $destino $nome
    Invoke-WebRequest -Uri "$base/$a" -OutFile $arq -UseBasicParsing
    $n++
    "{0,8:N0} KB  {1}" -f ((Get-Item $arq).Length / 1KB), $arq
  }
}
"Pronto: $n arquivos em $($itens.Count) pastas. O OneDrive envia ao SharePoint em segundo plano."