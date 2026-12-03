# Prompt para o T1 · release do lote 2 (publicação assistida no Calendário do Instagram)

Objetivo: conferir em produção (https://portal.malvora.com.br), depois do deploy, a publicação assistida (PR #636), só
na empresa de teste **TESTE Banco de Horas 26/11** (Instagram ligado, perfil ainda sem ativação). Com "Eu mesmo posto"
marcado (ou sem Instagram conectado), na hora marcada a publicação vira "Hora de postar": aviso no sino e no WhatsApp,
cartão "Para postar agora" no Calendário e tela de postar pelo celular.

## Regras de segurança
- Só a empresa TESTE Banco de Horas 26/11. Não abra nem mexa em empresa de cliente.
- **Toda publicação de teste com "Eu mesmo posto pelo celular" marcado**, se a caixa aparecer. Sem ela, com o Instagram
  conectado, a publicação sai sozinha no Instagram de verdade na hora marcada. Se esquecer de marcar, cancele a
  publicação antes do horário.
- Não digite senha nem código 2FA. Se pedir login, pare e chame o Rapha.
- Não conecte nem desconecte Instagram e não poste nada no Instagram de verdade: pare na tela do compartilhar.
- Use uma imagem neutra de teste (sem pessoas nem dados de cliente). Legenda: "Teste T1 publicação assistida".
- Meça e anote números (px, sim/não), não "parece ok". Borre dados de cliente nos prints.

## Antes de começar
- O passo 0 do prompt do lote 1 (redeploy e versão `ad50fd1`) já foi feito.

### O Rapha confirma
- A empresa TESTE Banco de Horas 26/11 está com o **Publicador** ligado.
- Quem recebe os Avisos do Instagram nessa empresa é um número da equipe (o aviso sai pelo número de avisos da
  Malvora, não pela Malu).

## Roteiro
1. **Situação:** Marketing › Calendário. Copie a frase "Suas publicações: ...". Faça o mesmo em Configurações ›
   Instagram (cartão Situação). Esperado: "saem sozinhas" se o portal considera o Instagram conectado, ou "você posta
   pelo celular" se não considera (perfil sem ativação). Anote qual apareceu. Se o Calendário não abrir, pare e avise.
2. **Agendar:** crie uma publicação de Feed com a imagem de teste, marcada para **daqui a 10 minutos**, aprovada.
   - Se aparecer a caixa "Eu mesmo posto pelo celular", **marque**. Anote se ela apareceu (sim/não).
   - Anote o texto do botão e a mensagem depois de salvar.
   - Confira na lista que a publicação ficou como assistida (o texto da linha). Na dúvida, cancele e chame o Rapha.
3. **Na hora (espere até 15 min):**
   - O sino mostra "Hora de postar no Instagram"? (sim/não, print)
   - O Calendário mostra o cartão "Para postar agora" no topo? Meça a distância do topo da página até o cartão, no
     computador e no modo celular 390 px.
   - Chegou o aviso no WhatsApp do número da equipe? Anote o horário e se o link abre a tela de postar.
4. **Tela de postar** (link do aviso ou botão "Postar no Instagram" do cartão), no computador e no modo celular 390 px:
   - Meça a distância do topo até o botão "Postar no Instagram" (esperado: sem rolar, cerca de 230 px).
   - Rolagem lateral em 390 px (esperado 0) e altura dos botões (esperado 44 px ou mais).
   - No computador, toque em "Postar no Instagram": esperado aparecerem os links "Baixar a foto". Baixe e confirme que
     abre a imagem.
   - "Copiar a legenda" funciona? (cole num bloco de notas)
5. **Lembrar em 1 hora:** toque. A publicação sai do cartão e volta a avisar 1 h depois (anote se voltou).
6. **Já postei:** crie outra publicação para daqui a 10 min (com "Eu mesmo posto" marcado, se aparecer), espere virar "Hora de postar" e toque em "Já postei".
   Esperado: "Pronto! Marcamos como postada." e, na lista, "Postado por você".
7. **Cancelar:** crie uma terceira (com "Eu mesmo posto" marcado, se aparecer), espere virar "Hora de postar" e cancele pela lista do Calendário.
8. Console (F12): anote erros em vermelho em cada tela.

## Fica com o Rapha (celular de verdade)
Abrir o link do aviso num **Android** e num **iPhone**, tocar em "Postar no Instagram" e confirmar que abre o
compartilhar com a foto e que o Instagram aparece na lista. Testar também com um vídeo e com um carrossel (2 fotos).
Não precisa publicar.

## Ao terminar
Tabela: passo | resultado (número ou sim/não) | print | observação. Confirme que nada foi postado no Instagram (abra o perfil
e confira), que todas as publicações tinham "Eu mesmo posto" (quando a caixa apareceu) e que nenhuma empresa de cliente
foi aberta. Cancele as publicações de teste que sobrarem.
