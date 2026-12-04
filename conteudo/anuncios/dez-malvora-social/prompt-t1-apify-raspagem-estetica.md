# Prompt para o T1 · raspagem de estética e beleza no Apify + conector do Apify no Claude

Contexto: precisamos da base de salões, clínicas de estética, esmalterias, sobrancelha/cílios e depilação de SP e
Campinas para o disparo pelo 1532. O conector do Apify do Claude Code não consegue rodar o Google Maps Scraper, então você
roda pelo console. Orçamento total: até US$ 5.

Regras:
- Não digite senha nem código 2FA. Se o Apify ou o claude.ai pedirem login, pare e chame o Rapha.
- Use a conta do Apify que já estiver aberta no navegador (a conta nova do Rapha). Não mude plano nem cartão.
- Não copie nem mande token nenhum para o chat.
- Não rode nada além dos 2 runs abaixo.

## Parte 1 · os 2 runs (o mais importante)
1. Abra https://console.apify.com/actors/nwua9Gu5YrADL7ZDj (Google Maps Scraper, `compass/crawler-google-places`).
2. Aba **Input** → modo **JSON**. Apague tudo e cole:
```json
{"searchStringsArray":["salão de beleza","clínica de estética","esmalteria","design de sobrancelhas","extensão de cílios","depilação"],
 "locationQuery":"São Paulo, Brasil","maxCrawledPlacesPerSearch":100,"language":"pt-BR"}
```
3. Em **Run options** (ou "Options"), coloque **Max cost per run = 2.50** (US$). Clique **Start**.
4. Volte ao Input e troque pelo de Campinas; **Max cost per run = 1.30**; **Start**:
```json
{"searchStringsArray":["salão de beleza","clínica de estética","esmalteria","design de sobrancelhas","extensão de cílios","depilação"],
 "locationQuery":"Campinas, Brasil","maxCrawledPlacesPerSearch":50,"language":"pt-BR"}
```
5. Espere os dois terminarem (uns 2 a 5 min). Me mande, de cada um: **Run ID**, status, número de resultados e custo.
   Se aparecer aviso de limite de uso, pare e me mande o print.

## Parte 2 · conector do Apify no claude.ai (opcional, se der tempo)
1. claude.ai → Customize/Configurações → **Connectors** → **Add custom connector**.
2. Nome `Apify`, URL `https://mcp.apify.com/` (exatamente assim, sem nada depois da barra) → **Add** → **Connect**.
3. Na tela de autorização do Apify, se já estiver logado, clique em autorizar. Se pedir senha, pare e chame o Rapha.
4. Se houver outro conector "Apify" antigo ligado, **não apague**: só me diga que existe.
5. Me mande um print da lista de conectores no final.
