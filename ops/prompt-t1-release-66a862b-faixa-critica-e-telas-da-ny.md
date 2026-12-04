# Prompt do T1 · release 66a862b (faixa crítica no computador e telas públicas da Ny)

Você é o T1, testando o portal da Malvora em produção (https://portal.malvora.com.br) no Chrome do computador do Rapha.
O Rapha já fez o redeploy. Este teste confere o que entrou: **#643** (faixa vermelha de aviso crítico no computador)
e **#638/#639** (fundo das telas públicas; /login e /assinar sem "Recolher").

## Regras
- Use só a empresa **TESTE Banco de Horas 26/11**. Não abra empresa de cliente.
- Não digite senha nem código de 2FA. Se pedir login, pare e chame o Rapha.
- Não conecte nem desconecte WhatsApp ou Instagram, não poste nada e não mude configuração de verdade, a não ser o
  agendamento de teste do passo 4 (que você cancela no fim).
- Meça e anote números (px, sim/não). Não chute: diga "não medi" quando for o caso. Borre dados de cliente nos prints.
- "Celular" = janela de 397 × 680 px (o menor que o Chrome deixa).

## Passo 0 · versão
Abra https://portal.malvora.com.br/sw.js e confira que o `VERSAO` começa com **66a862b**. Se não, pare e avise.

## Roteiro
1. **Faixa crítica no computador (janela maximizada):** abra o Início e o Calendário do Instagram da empresa de teste.
   A faixa vermelha "WhatsApp desconectado · Conecte para que a IA atenda seus clientes." aparece no topo? Anote:
   distância do topo (px), altura do botão "Conectar WhatsApp" (px), se aparece "Ver mais avisos (N)" e o número do
   sino. Rolagem lateral (px). Não clique em "Conectar WhatsApp".
2. **Mais telas:** a faixa aparece também em Configurações › Serviços e em Clientes? (sim/não em cada uma)
3. **Celular (397 px):** a faixa **não** deve aparecer no topo; o crítico fica no sino. Confira e anote o número do sino.
4. **Faixa visível + salvar (não pode voltar o falso "Nada foi salvo"):** no computador, crie uma publicação de Feed para
   daqui a 10 minutos (imagem neutra, legenda "Teste T1 66a862b"). Anote as mensagens. Esperado: só "Publicação
   agendada…", formulário vazio, faixa vermelha continua no topo. Depois **cancele** essa publicação pela lista.
5. **Tema escuro:** troque para o tema escuro no botão do topo, tire um print da faixa e volte ao tema de antes.
6. **Telas públicas (janela anônima, deslogado):** abra /login, /assinar, /termos e /privacidade. Em cada uma: o fundo é
   o do site (não fundo cinza liso)? Aparece algum botão ou texto "Recolher"? Rolagem lateral (px)? Em /login, os campos
   "E-mail" e "Senha" têm asterisco? (esperado: sem asterisco). Repita /login e /assinar no celular (397 px). Não
   preencha nada e não envie formulário.
7. **Console:** erros no console nas telas abertas (número e texto).
8. **Pendente do teste anterior:** você conferiu às 17:59 de 03/12 se a publicação do "Lembrar em 1 hora" voltou a
   avisar (sino e cartão)? Se sim, informe o resultado; se não conferiu, diga "não conferido" e veja agora se ela
   aparece em "Hora de postar", na lista ou se já foi cancelada. Cancele se ainda existir.

## Entrega
Tabela: Passo | Resultado | Medida | Print | Observação. No fim: o que foi postado (esperado: nada), quais empresas
abriu (esperado: só a de teste) e o que fica com o Rapha.
