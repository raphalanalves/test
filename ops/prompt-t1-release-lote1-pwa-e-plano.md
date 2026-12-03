# Prompt para o T1 · release do lote 1 (versão nova sem "Atualizar agora" e Equipe › Plano) · só olhar

Objetivo: conferir em produção (https://portal.malvora.com.br), logo depois do deploy do release, os dois ajustes do
lote 1. Não há homologação acessível: o teste é em produção, sem alterar nada.

## Regras de segurança
- Não digite senha nem código 2FA. Se pedir login, pare e chame o Rapha.
- **Não salve nada em Equipe › Plano** nem em cobrança: o Asaas é de produção para todas as empresas. Só olhar.
- Nos prints, borre nome, telefone, e-mail e valores de clientes reais.
- Meça e anote números (px, sim/não), não "parece ok".

## Passo 0 · redeploy e conferência da versão (vale para os lotes 1 e 2)
O release já está na `main` (merge `ad50fd1`, imagem gerada). A produção só recebe no redeploy:
1. No Portainer, faça o redeploy da stack do portal puxando a imagem `:latest`, como nos releases anteriores. Não mude
   variáveis nem nada da stack. Se pedir login ou 2FA, pare e chame o Rapha.
2. Abra https://portal.malvora.com.br/sw.js e confira que a linha `const VERSAO = "...` começa com **ad50fd1**.
   Se ainda mostrar `56de318`, espere 2 minutos e recarregue; se continuar, pare e avise.
3. Abra https://portal.malvora.com.br/static/postar.js: deve abrir um código (não "404").

## Roteiro
### A. Versão nova entra sem "Atualizar agora" (PR #626)
Faça este bloco **o quanto antes depois do deploy**, de preferência numa janela que ainda tinha o portal aberto antes.
1. No computador: com a sessão do portal aberta de antes do deploy, saia (Sair) e entre de novo.
2. Anote se aparece o cartão "Nova versão" / "Atualizar agora" depois do login (sim/não). Navegue por 3 telas (Início,
   Conversas, Calendário do Instagram) e anote de novo.
3. Repita no modo celular do navegador (DevTools, 390 × 844), **sem sair de novo** (o login é do Rapha): recarregue e
   navegue pelas 3 telas. Anote na tabela que o celular foi testado sem sair e entrar.
4. Abra o console (F12) e anote erros em vermelho, se houver (texto da mensagem, sem dados de cliente).

### B. Equipe › Empresas › Plano (PR #629) · só olhar
1. Equipe › Empresas › abra a empresa de teste **TESTE Banco de Horas 26/11** (não abra empresa de cliente) › Plano.
2. Se ela já tiver assinatura no Asaas, confirme que a tela explica que **mudar o valor também muda no Asaas** (copie a
   frase). Se não tiver assinatura, anote "sem assinatura" e siga.
3. Não clique em Salvar.

## Ao terminar
Tabela: item | resultado (com número ou sim/não) | print | observação. Confirme que nada foi salvo em Plano nem em
cobrança.
