# Prompt para o T1 · reteste das correções (rascunho e compartilhar) e fim do lote 2

Objetivo: depois do redeploy da correção (PR #641 na `main`), conferir em produção (https://portal.malvora.com.br) as
duas falhas corrigidas e terminar os passos que faltaram do lote 2, só na empresa **TESTE Banco de Horas 26/11**
(Publicador ligado, sem Instagram conectado, aviso para um número da equipe: confirmados pelo Rapha).

## Regras de segurança
- Só a empresa TESTE Banco de Horas 26/11. Não abra nem mexa em empresa de cliente.
- Não digite senha nem código 2FA. Se pedir login, pare e chame o Rapha.
- Não conecte nem desconecte Instagram e não poste nada no Instagram de verdade.
- Imagem neutra de teste (sem pessoas nem dados de cliente). Legenda: "Teste T1 publicação assistida".
- Meça e anote números (px, sim/não). Borre dados de cliente nos prints.

## Passo 0 · versão
1. O redeploy no Portainer (stack do portal, imagem `:latest`, sem mudar variáveis) é feito por quem o Rapha indicar.
   Se for você: faça como no release anterior; se pedir login ou 2FA, pare e chame o Rapha.
2. Abra https://portal.malvora.com.br/sw.js e confira que o `VERSAO` começa com **66a862b** (merge do #644, que já inclui #641 e #642). Se ainda
   for `ad50fd1`, `93c713f` ou `8f317ac`, espere 2 minutos e recarregue; se continuar, pare e avise.

## Roteiro
1. **Falso "Nada foi salvo" (correção 1):** a faixa vermelha de aviso crítico aparece no topo do portal nesta empresa?
   (sim/não, copie o título). Crie uma publicação de Feed para **daqui a 10 minutos**. Anote as mensagens depois de
   salvar. Esperado: "Publicação agendada…" **sem** "Nada foi salvo" e o formulário **vazio**.
2. **Recusa de verdade continua avisando:** tente agendar uma publicação **sem imagem** (ou com data no passado).
   Esperado: aviso de erro e o que você digitou continua no formulário. Copie a mensagem. Não precisa insistir.
3. Crie mais duas publicações para daqui a 10 minutos (serão a do "Já postei" e a do "Cancelar").
4. **Na hora (até 15 min):** sino "Hora de postar no Instagram" (sim/não); cartão "Para postar agora" no Calendário:
   distância do topo no computador e no modo celular 390 px.
5. **Tela de postar no computador (correção 2):** toque em "Postar no Instagram". Esperado: **sem** janela de
   compartilhar do Windows, aparecem os links "Baixar a foto" e a mensagem "Legenda copiada. Baixe a mídia abaixo…".
   Cole a legenda num bloco de notas e anote se veio "Teste T1 publicação assistida".
6. **Tela de postar em 390 px:** distância do topo até o botão "Postar no Instagram", rolagem lateral (esperado 0) e
   menor altura de botão (esperado 44 px ou mais).
7. **Lembrar em 1 hora** (1ª publicação): toque. Some do cartão? Volta a avisar depois de 1 h? (anote o horário)
8. **Já postei** (2ª): toque. Esperado: "Pronto! Marcamos como postada." e, na lista, "Postado por você".
9. **Cancelar** (3ª): cancele pela lista do Calendário. Esperado: "Cancelado".
10. Console (F12): erros em vermelho em cada tela.

## Fica com o Rapha
- WhatsApp do número da equipe: chegaram os avisos de "Hora de postar"? Em que horário?
- Celular de verdade (Android e iPhone): "Postar no Instagram" abre o compartilhar com a foto, e o Instagram aparece na
  lista. Também com vídeo e carrossel (2 fotos). Não precisa publicar.

## Ao terminar
Tabela: passo | resultado (número ou sim/não) | print | observação. Confirme que nada foi postado no Instagram e que
nenhuma empresa de cliente foi aberta. Cancele a publicação do "Lembrar" depois de anotar se voltou.
