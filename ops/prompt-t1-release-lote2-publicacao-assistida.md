# Prompt para o T1 · release do lote 2 (publicação assistida no Calendário do Instagram)

Objetivo: conferir em produção (https://portal.malvora.com.br), depois do deploy, a publicação assistida (PR #636), só
na **empresa interna de teste da Malvora**. Sem Instagram conectado, na hora marcada a publicação vira "Hora de postar":
aviso no sino e no WhatsApp, cartão "Para postar agora" no Calendário e tela de postar pelo celular.

## Regras de segurança
- Só a empresa interna de teste. Não abra nem mexa em empresa de cliente.
- Não digite senha nem código 2FA. Se pedir login, pare e chame o Rapha.
- Não conecte nem desconecte Instagram e não poste nada no Instagram de verdade: pare na tela do compartilhar.
- Use uma imagem neutra de teste (sem pessoas nem dados de cliente). Legenda: "Teste T1 publicação assistida".
- Meça e anote números (px, sim/não), não "parece ok". Borre dados de cliente nos prints.

## Antes de começar
- O passo 0 do prompt do lote 1 (redeploy e versão `ad50fd1`) já foi feito.

### O Rapha confirma
- A empresa de teste está com o **Publicador** ligado e **sem** Instagram conectado.
- Quem recebe os Avisos do Instagram nessa empresa é um número da equipe (o aviso sai pelo número de avisos da
  Malvora, não pela Malu).

## Roteiro
1. **Situação:** Marketing › Calendário. Copie a frase "Suas publicações: ...". Esperado: "você posta pelo celular".
   Faça o mesmo em Configurações › Instagram (cartão Situação).
2. **Agendar:** crie uma publicação de Feed com a imagem de teste, marcada para **daqui a 10 minutos**, aprovada.
   Anote o texto do botão (esperado: "Agendar e me avisar") e a mensagem depois de salvar.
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
6. **Já postei:** crie outra publicação para daqui a 10 min, espere virar "Hora de postar" e toque em "Já postei".
   Esperado: "Pronto! Marcamos como postada." e, na lista, "Postado por você".
7. **Cancelar:** crie uma terceira, espere virar "Hora de postar" e cancele pela lista do Calendário.
8. Console (F12): anote erros em vermelho em cada tela.

## Fica com o Rapha (celular de verdade)
Abrir o link do aviso num **Android** e num **iPhone**, tocar em "Postar no Instagram" e confirmar que abre o
compartilhar com a foto e que o Instagram aparece na lista. Testar também com um vídeo e com um carrossel (2 fotos).
Não precisa publicar.

## Ao terminar
Tabela: passo | resultado (número ou sim/não) | print | observação. Confirme que nada foi postado no Instagram e que
nenhuma empresa de cliente foi aberta. Cancele as publicações de teste que sobrarem.
