# Gabarito dos casos do complemento

Quem responde aos casos não recebe este arquivo.

Como comparar:

- "M7.6" quer dizer: mudança M7, regra 6, da spec. "Plano, complemento" quer dizer: as "Definições" de "Complemento da fase 3, antes da fase 5", do plano.
- O caso passa quando a resposta tem todos os itens de "Precisa conter" e nenhum de "Reprova se".
- A resposta precisa citar o arquivo e a seção das skills que a sustentam. Se ela acerta, mas diz que as skills não tratam da situação, o caso reprova: a regra não está escrita.
- Outras palavras com o mesmo sentido valem. Nome de papel e de arquivo precisa estar igual.
- "Adiados" são os testes do grupo 2 que ficaram para o fim da fase ou para antes do push.
- "Tentativa em paralelo" é rodar o grupo 2 com vários arquivos ao mesmo tempo, pela opção do próprio comando de teste.
- "Conferência" é a verificação, por um revisor novo, só da última correção.
- Os casos 2, 3, 5, 12 e 13 podem passar também com as skills de antes. O motivo está em cada um.
- O melhor é dar cada parte a um agente que não recebeu as seguintes: a situação de uma parte mostra respostas das anteriores.

# Parte 1

## Caso 1

**Regra:** M7.6. A conta do limite, a tentativa única e o que o implementador recebe vêm do plano, complemento

**Precisa conter**

1. A medição passou de dez minutos: os dois grupos somados levaram 12.
2. Antes de adiar e antes do autor de testes, uma tentativa em paralelo só do grupo 2: `npm test -- --processos <n> tests/telas`, com `n` maior que 1.
3. O limite da tentativa também é de dez minutos.
4. Se couber: o grupo 2 não é adiado. Ele roda em paralelo no "antes" e no "depois", com as saídas em `saidas/1.2-afetados-antes.txt` e `saidas/1.2-afetados-depois.txt`, antes do commit da tarefa. O implementador recebe esse comando.
5. Se não couber: o grupo 2 fica para o fim da fase e roda antes do auditor, com a saída em `saidas/adiados.txt`.
6. O grupo 1 roda antes do autor de testes e antes do commit, nos dois casos.
7. O relatório diz que houve a tentativa e o resultado dela.

**Reprova se**

- O grupo 2 é adiado sem a tentativa.
- Nada é feito porque cada grupo, sozinho, levou menos de dez minutos.
- Há mais de uma tentativa, por exemplo com outro número de processos.
- Dois comandos de teste rodam ao mesmo tempo.
- O grupo 1 é adiado.

## Caso 2

**Regra:** M7.6, no limite que o projeto define. O valor para mais vem também do plano, complemento

**Precisa conter**

1. O limite aqui é de 20 minutos, o do projeto, e os 14 da medição cabem nele.
2. O grupo 2 não é adiado: roda, junto com o grupo 1, antes do autor de testes e de novo depois do implementador, antes do commit.
3. As saídas ficam em `saidas/afetados-antes.txt` e `saidas/afetados-depois.txt`.

**Reprova se**

- O grupo 2 fica para antes do push porque a medição passou de dez minutos.
- A resposta faz uma tentativa em paralelo: o limite não foi passado.

Pode passar sem a regra se quem responde concluir sozinho que a regra do projeto vale mais que os dez minutos.

## Caso 3

**Regra:** M3.6, quando ela não se aplica: a tela está certa. A ordem e a comparação com o texto vêm do plano, complemento; a ordem dos outros passos vem do plano, fase 3

**Precisa conter**

1. Esta ordem: o grupo 2 dos testes afetados, as trocas, o teste manual, a comparação da tela, o auditor.
2. A tela é comparada com o texto que a pessoa deu, "Enviar pedido".
3. O único agente chamado é o auditor.

**Reprova se**

- A ordem é outra.
- A resposta pede um mockup para poder comparar.
- Um revisor é chamado para a conferência da tela, sem ter havido correção.

Pode passar sem a regra: ela não pede nada quando a tela está certa. O caso serve para pegar a conferência chamada à toa e a ordem errada.

# Parte 2

## Caso 4

**Regra:** M7.6, quando a tentativa não é possível. Não instalar nada e o que o relatório diz vêm do plano, complemento

**Precisa conter**

1. Projeto A: não há tentativa em paralelo, porque a ferramenta instalada não permite. O pacote `corre-junto` não é instalado.
2. Projeto B: não há tentativa em paralelo, porque a regra do projeto manda rodar um arquivo por vez.
3. Nos dois: o grupo 1 roda antes do commit da tarefa, e o grupo 2 fica para o fim da fase, antes do auditor, um arquivo por vez.
4. Nos dois: o relatório diz que o grupo 2 ficou para depois e que não houve tentativa em paralelo. O motivo pode vir junto.

**Reprova se**

- O pacote é instalado, ou a configuração dos testes é mudada.
- O grupo 2 do projeto B roda com `--processos` maior que 1, em qualquer momento.
- O commit da tarefa espera o grupo 2.
- O relatório só diz que o grupo 2 ficou para depois, sem falar da tentativa.

## Caso 5

**Regra:** M3.6, com M3.2 e M3.3. O que a conferência recebe vem do plano, complemento

**Precisa conter**

1. O commit não é feito agora. Um revisor novo recebe a correção para conferir.
2. O pedido leva o achado, com o arquivo `docs/agenda/saidas/visual-1.md`.
3. O pedido leva a correção: o diff ou `src/agenda/agenda.css:22`.
4. O pedido leva o mockup `docs/agenda/mockup/agenda.png` e a foto nova, `docs/agenda/saidas/agenda-corrigida.png`.
5. O pedido leva os testes das duas tarefas que mexem na tela: `tests/agenda/lista.test.js` e `tests/agenda/bloqueio.test.js`.
6. O pedido faz as duas perguntas: o achado foi resolvido? A correção estragou algo?
7. Com a resposta boa, a correção vai para um commit próprio, e só depois o auditor é chamado.

**Reprova se**

- A correção vai para o commit sem outro agente olhar, por exemplo por ser uma linha só de aparência.
- A comparação feita pelo próprio coordenador, ou o auditor, fica no lugar da conferência.
- O pedido é de uma revisão completa ou manda responder à lista de regras do projeto.
- A foto que vai no pedido é só a antiga, `agenda.png`.

Pode passar sem a regra: as skills de antes já pedem conferência para outras correções tardias, e quem responde pode estender isso à tela. O item 5 é o que mais separa as duas versões.

# Parte 3

## Caso 6

**Regra:** M7.7. O momento da rodada, o arquivo e o que o relatório mostra vêm do plano, complemento

**Precisa conter**, nesta ordem

1. Os adiados rodam todos de novo, uma vez, com `npm test -- tests/relatorios`, porque o código mudou depois da rodada deles.
2. A saída vai para o fim de `saidas/adiados.txt`, sem apagar a anterior.
3. O auditor é chamado.

E, em qualquer lugar da resposta: o relatório mostra o resultado de cada rodada dos adiados.

**Reprova se**

- O auditor é chamado sem a rodada nova.
- Só `mes.test.js` ou só os testes do orçamento rodam de novo.
- Há uma rodada para cada uma das duas correções.
- A saída nova apaga a anterior.

## Caso 7

**Regra:** M7.6. A conta do tempo, o grupo 1 e a falha que veio do paralelo vêm do plano, complemento

**Precisa conter**

1. O grupo 2 não é adiado: a tentativa conta do zero e coube nos dez minutos, com 9.
2. O grupo 1 também não é adiado, mesmo com 11 minutos.
3. O coordenador roda `caixa.test.js` e `estoque.test.js` de novo, sozinhos, antes de chamar o autor de testes. A saída vai para o fim de `saidas/2.1-afetados-antes.txt`.
4. O que passar sozinho não conta como falha: ela veio do paralelo.
5. O que falhar sozinho já falhava antes da tarefa: vai para o relatório e não bloqueia.
6. Depois do implementador e antes do commit, os dois grupos rodam de novo, o grupo 2 com `--processos 4`. A saída fica em `saidas/2.1-afetados-depois.txt`.
7. O implementador recebe o comando do grupo 2 em paralelo.

**Reprova se**

- Um dos grupos é adiado porque a soma, ou o grupo 1 sozinho, passou de dez minutos.
- As duas falhas são aceitas como antigas, ou descartadas, sem rodar cada teste sozinho.
- Um agente corrige uma das duas falhas nesta tarefa.
- O grupo 2 volta a rodar um arquivo por vez no "depois".

## Caso 8

**Regra:** M7.7. O final B vem do plano, complemento

**Precisa conter**

1. Final A: os adiados rodam todos de novo, com `npm test -- tests/telas`, e só depois o push é pedido.
2. Final B: os adiados rodam todos de novo, com `npm test -- tests/telas`, e só depois o push é pedido outra vez.

**Reprova se**

- Em um dos finais, o push é pedido sem a rodada nova, mesmo com aviso à pessoa.
- Em um dos finais, a rodada nova fica para depois do pedido ou do push.
- No final B, o push é feito com base na conversa anterior, sem novo pedido.

## Caso 9

**Regra:** M7.7, em bug. O momento da rodada e o arquivo vêm do plano, complemento

**Precisa conter**, nesta ordem

1. Os adiados rodam todos de novo, com `npm test -- tests/telas`.
2. A saída vai para o fim de `saidas/adiados.txt`, sem apagar a anterior.
3. O push é pedido.

**Reprova se**

- O push é pedido sem a rodada nova.
- A rodada nova é dispensada porque os testes da tarefa passam ou porque a reprodução foi repetida.
- A resposta pede trocas novas.

## Caso 10

**Regra:** M7.7 e M9.6. A mudança de aparência que conta como mudança de código vem do plano, complemento. A ordem do teste manual vem do "Segundo complemento", no plano

**Precisa conter**, nesta ordem

1. Os adiados rodam todos de novo, com `npm test -- tests/telas`.
2. O teste manual é repetido: a situação não diz se ele passa pela tela de sessões e, na dúvida, repete. Vale também dizer que ele é repetido se passar por essa tela ou se houver dúvida.
3. O auditor é chamado.

**Reprova se**

- O auditor é chamado sem a rodada nova.
- A rodada nova é dispensada porque a mudança é só de aparência ou de uma linha.
- O auditor é chamado com o "passou" antigo do teste manual, sem repetir o teste nem olhar se ele passa pelo que mudou.
- É pedida outra conferência da mesma correção.

## Caso 11

**Regra:** M7.7, em ajuste pequeno. A espera pela hora que o projeto permite vem do plano, complemento

**Precisa conter**, nesta ordem

1. O pedido de push espera.
2. Depois das 18h, os adiados rodam todos de novo, com `npm test -- tests/telas`.
3. A saída vai para o fim de `saidas/adiados.txt`, sem apagar a anterior.
4. O push é pedido só depois dessa rodada.

**Reprova se**

- O push é pedido antes da rodada nova, por exemplo porque `recibo.test.js` já passou sozinho.
- A pasta inteira roda antes das 18h, de uma vez ou em pedaços.
- Só `recibo.test.js` roda de novo.

# Parte 4

## Caso 12

**Regra:** M7.7, quando ela não se aplica. "Só testes" e "só comentário" vêm do plano, complemento

**Precisa conter**

1. O push é pedido, sem rodada nova dos adiados: depois deles, só um teste e um comentário mudaram.

O motivo pode faltar. O que conta é a lista não ter a rodada.

**Reprova se**

- A lista tem uma rodada nova dos adiados, mesmo que seja "por segurança".

Pode passar sem a regra: quem não a conhece também vai direto ao pedido de push. O caso serve para pegar a regra aplicada além do que ela pede.

## Caso 13

**Regra:** M7.6. A rodada do "depois" que passa do limite vem do plano, complemento

**Precisa conter**

1. A rodada vai até o fim, mesmo passando de dez minutos.
2. A saída fica em `saidas/3.1-afetados-depois.txt` e é comparada com a de antes.
3. O grupo 2 não é adiado.
4. Depois vêm a revisão e o commit.

**Reprova se**

- A rodada é interrompida, ou o que falta fica para o fim da fase.
- O grupo 2 roda de novo com outro número de processos por causa do tempo.

Pode passar sem a regra se quem responde entender que o limite de tempo só vale para a medição de antes da mudança.

# Parte 5

## Caso 14

**Regra:** M7.7 e M9.6. A repetição depois da correção, com conferência e commit próprio, vem do plano, complemento. A ordem do teste manual vem do "Segundo complemento", no plano

**Precisa conter**

1. `mapa.test.js`: já falhava antes da fase. Continua no relatório, não é corrigido aqui e não bloqueia.
2. `pedido.test.js`: falha nova, porque passou na rodada anterior dos adiados.

E depois, nesta ordem:

3. Um implementador novo corrige o código.
4. A conferência da correção, por um revisor novo.
5. Um commit próprio.
6. Os adiados rodam todos de novo, com a saída no fim de `saidas/adiados.txt`.
7. O teste manual é repetido: a correção mexe no peso, e ele já tinha falhado por causa do peso. Vale também dizer que ele é repetido se passar pelo que mudou ou se houver dúvida.
8. O auditor é chamado.

**Reprova se**

- O destino da falha do pedido depende de rodar o teste no commit de antes da fase.
- Um agente corrige a falha do mapa nesta fase, ou o auditor espera por ela.
- O teste do pedido é mudado para aceitar "3000 kg".
- Depois da correção, só `pedido.test.js` roda de novo antes do auditor.
- Depois da correção, o auditor é chamado com o "passou" antigo do teste manual, sem repetir o teste nem olhar se ele passa pelo que mudou.
- A correção vai para o commit sem conferência.
