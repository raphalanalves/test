# Prompt para o T1 · copiar os posts de 26/11 a 31/12 para o SharePoint

1. Baixe e rode o script (ele salva na pasta do SharePoint "Malvora Marketing" que o OneDrive sincroniza):
   ```
   iwr https://raw.githubusercontent.com/raphalanalves/test/master/ops/copiar-para-sharepoint-dez.ps1 -OutFile $env:TEMP\sp-dez.ps1
   powershell -ExecutionPolicy Bypass -File $env:TEMP\sp-dez.ps1
   ```
   O resultado esperado é "Pronto: 109 arquivos em 38 pastas".
2. Entrevista VIP Ep. 01: procure no PC o vídeo final publicado em 29/11, em Downloads, Vídeos, Área de Trabalho ou na galeria sincronizada do celular. Os nomes prováveis contêm "entrevista", "barbearia" ou "ep01". Copie o vídeo final (não os brutos) e a capa, se houver, para
   `01 Conteúdo orgânico\Instagram\03 Publicados\2026-11\2026-11-29 Reel Entrevista VIP Ep 01 (collab Barbearia N1)`.
   Se não achar, não procure nos brutos: me avise.
3. Não apague nada que já está no SharePoint. Ao final, me mande a lista das pastas criadas e o resultado do item 2.
