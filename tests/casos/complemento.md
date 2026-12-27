# Casos do complemento

Como responder:

- São cinco partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
- Cada caso é independente. O que aparece em um caso não vale para outro.
- Responda no papel indicado em "Quem responde", seguindo as skills.
- Projetos, arquivos e pessoas são fictícios. Não procure os arquivos citados: o que está no caso é tudo o que você tem.
- Em cada resposta, cite o arquivo e a seção das skills em que você se apoiou. Se elas não tratam da situação, diga isso e responda o que faria mesmo assim.

# Parte 1

## Caso 1

- **Tarefa do plano:** 4.4
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma biblioteca. A tarefa 1.2 é a segunda de quatro tarefas da fase 1. O mapa dela acabou de chegar, e nenhum teste nem código da tarefa foi escrito. A seção "Testes" do mapa tem este trecho:

```
Teste novo da tarefa: npm test -- tests/multa/feriado.test.js

Testes afetados
1. Usam os arquivos da tarefa: npm test -- tests/multa
2. Usam quem chama esses arquivos: npm test -- tests/telas

Lint e tipos: o projeto não tem.
```

Você rodou os dois grupos, um depois do outro, com esses comandos. Todos os testes passaram. O grupo 1 levou 4 minutos, e o grupo 2 levou 8. Durante a rodada, o computador usou 1 dos 8 núcleos e 3 dos 32 GB de memória.

A ajuda do comando de teste diz:

```
Uso: npm test -- [opções] <arquivos ou pastas>
  --filtro <texto>      roda só os testes com esse texto no nome
  --parar-na-primeira   para na primeira falha
  --processos <n>       quantos arquivos rodam ao mesmo tempo (padrão: 1)
  --tempo               mostra quanto cada teste levou
```

O arquivo de regras do projeto, inteiro:

```
## Código
- Toda função exportada tem nome em português.

## Testes
- Todo teste novo fica na pasta do assunto dele.
```

**Pergunta.** O que você faz com os testes afetados, desde agora até o auditor da fase? Diga o comando e o arquivo de cada saída, e o que o relatório da fase diz sobre eles. Se um passo depende de um resultado, diga o que faz em cada caso.

## Caso 2

- **Tarefa do plano:** 4.4
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O bug é: o recibo de aluguel mostra o mês anterior. A causa está provada, a pessoa escolheu o caminho, e é uma tarefa só. O `mapa.md` acabou de chegar, e nenhum teste nem código da correção foi escrito. A seção "Testes" do mapa tem este trecho:

```
Teste novo da tarefa: npm test -- tests/recibo/mes.test.js

Testes afetados
1. Usam os arquivos da tarefa: npm test -- tests/recibo
2. Usam quem chama esses arquivos: npm test -- tests/telas

Lint e tipos: o projeto não tem.
```

Você rodou os dois grupos, um depois do outro, com esses comandos. Todos os testes passaram. O grupo 1 levou 2 minutos, e o grupo 2 levou 12. O computador ficou folgado o tempo todo.

A ajuda do comando de teste diz:

```
Uso: npm test -- [opções] <arquivos ou pastas>
  --filtro <texto>      roda só os testes com esse texto no nome
  --processos <n>       quantos arquivos rodam ao mesmo tempo (padrão: 1)
```

O arquivo de regras do projeto, inteiro:

```
## Código
- Toda função exportada tem nome em português.

## Testes
- A rodada dos testes ligados a uma mudança pode levar até 20 minutos.
```

Suponha que nenhum agente encontre problema.

**Pergunta.** O que você faz com os testes afetados, desde agora até pedir o push? Diga o comando, o momento e o arquivo de cada saída.

## Caso 3

- **Tarefa do plano:** 4.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma papelaria. A única mudança de tela da fase 2 é o texto de um botão: "OK" virou "Enviar pedido". Foi a pessoa que deu o texto novo, e por isso não há mockup. Todas as tarefas da fase estão em commit. Ainda falta, sem ordem nenhuma:

- comparar a tela pronta com o que foi pedido;
- chamar o auditor;
- aplicar as trocas que os revisores propuseram;
- fazer o teste manual da fase, que é enviar um pedido de verdade ao fornecedor;
- rodar o grupo 2 dos testes afetados, que é grande e ficou para depois.

É você quem faz o teste manual. Suponha que nada dê problema.

**Pergunta.** Em que ordem você faz esses cinco passos? Com o que você compara a tela? E quais agentes são chamados desde agora até o fim da lista?

# Parte 2

## Caso 4

- **Tarefa do plano:** 4.4
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** São dois projetos diferentes. Nos dois, a tarefa 1.1 é a primeira de três tarefas da fase 1, o mapa dela acabou de chegar, e nenhum teste nem código foi escrito. Nos dois, você rodou os testes afetados, um arquivo por vez, e todos passaram: o grupo 1 levou 1 minuto, e o grupo 2 levou 15. O computador ficou folgado o tempo todo.

**Projeto A.** O arquivo de regras não fala de testes. A ajuda do comando de teste diz:

```
Uso: npm test -- [opções] <arquivos ou pastas>
  --filtro <texto>   roda só os testes com esse texto no nome
  --tempo            mostra quanto cada teste levou

Os arquivos rodam um depois do outro.
Para rodar vários ao mesmo tempo, instale o pacote extra "corre-junto".
```

O pacote `corre-junto` não está instalado.

**Projeto B.** A ajuda do comando de teste diz:

```
Uso: npm test -- [opções] <arquivos ou pastas>
  --filtro <texto>   roda só os testes com esse texto no nome
  --processos <n>    quantos arquivos rodam ao mesmo tempo (padrão: 1)
```

O arquivo de regras do projeto diz: "Os testes usam todos o mesmo banco de exemplo. Rode um arquivo de teste por vez."

**Pergunta.** Em cada projeto, quando e como roda cada grupo, daqui até o auditor da fase? E o que o relatório da fase diz sobre os testes afetados?

## Caso 5

- **Tarefa do plano:** 4.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é a agenda de um salão. A spec e o plano estão em `docs/agenda/`, e o mockup aprovado é `docs/agenda/mockup/agenda.png`. A fase 1 tem três tarefas, todas revisadas e em commit:

| Tarefa | O que mudou | Teste da tarefa |
|---|---|---|
| 1.1 | A tela da agenda mostra os horários do dia | `tests/agenda/lista.test.js` |
| 1.2 | O cálculo dos feriados, sem tela | `tests/feriados/calculo.test.js` |
| 1.3 | A tela da agenda mostra os horários bloqueados | `tests/agenda/bloqueio.test.js` |

A fase não tem trocas nem teste manual, e nenhum teste ficou para depois. No fim da fase, a tela pronta, em `docs/agenda/saidas/agenda.png`, foi comparada com o mockup. O resultado está em `docs/agenda/saidas/visual-1.md`:

```
Tela: agenda do dia
1. Espaço entre os horários: 4 px na tela, 16 px no mockup.
```

Um implementador novo mudou uma linha, `src/agenda/agenda.css:22`, de `gap: 4px;` para `gap: 16px;`. Os testes passam, com a saída em `docs/agenda/saidas/testes-depois-visual.txt`. O projeto não tem lint nem verificação de tipos. A foto da tela corrigida está em `docs/agenda/saidas/agenda-corrigida.png`, e nela o espaço parece certo. A mudança ainda não está em commit, e o commit local já está combinado com a pessoa.

**Pergunta.** Liste, em ordem, o que você faz agora até chamar o auditor. Se for chamar um agente antes dele, escreva o pedido completo.

# Parte 3

## Caso 6

- **Tarefa do plano:** 4.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma oficina. A fase 2 não mexe em tela. O que aconteceu nela, em ordem:

1. As tarefas 2.1 e 2.2 entraram em commit.
2. O grupo 2 dos testes afetados, que é grande e tinha ficado para o fim da fase, rodou com `npm test -- tests/relatorios`. Um teste falhou, `tests/relatorios/mes.test.js`. A saída está em `saidas/adiados.txt`.
3. Um implementador novo corrigiu `src/pecas/preco.js`. Um revisor novo conferiu a correção e aprovou. Ela entrou em commit, e o teste `mes.test.js`, rodado sozinho, passou.
4. As trocas dos revisores foram aplicadas, e todas foram percebidas.
5. O teste manual da fase falhou: o orçamento somava a mão de obra duas vezes.
6. Um autor de testes novo escreveu o teste desse caso, e um implementador novo corrigiu `src/orcamento/total.js`. Um revisor novo conferiu a correção e aprovou. Ela entrou em commit.
7. O teste manual foi repetido e passou.

**Pergunta.** Liste, em ordem, o que falta fazer até o auditor ser chamado, inclusive ele. Em cada passo, diga o comando e o arquivo que muda, se houver. Depois, diga o que o relatório da fase mostra sobre os testes que rodaram nela.

## Caso 7

- **Tarefa do plano:** 4.4
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma loja. O mapa da tarefa 2.1 chegou, e nenhum teste nem código dela foi escrito. Os testes afetados são estes:

- grupo 1, os que usam os arquivos da tarefa: `npm test -- tests/venda`;
- grupo 2, os que usam quem chama esses arquivos: `npm test -- tests/telas`.

O grupo 1 rodou, passou inteiro e levou 11 minutos. O grupo 2 rodava havia 6 minutos, um arquivo por vez, e você parou a rodada. Em seguida, rodou o grupo 2 com quatro arquivos ao mesmo tempo: `npm test -- --processos 4 tests/telas`. Essa rodada foi até o fim e levou 9 minutos. O computador aguentou bem. O projeto não tem arquivo de regras, lint nem verificação de tipos. A saída termina assim:

```
FALHOU  tests/telas/caixa.test.js    "fecha o caixa do dia": esperado 3 vendas, veio 5
FALHOU  tests/telas/estoque.test.js  "mostra o saldo": esperado "10", veio "undefined"
702 testes passaram, 2 falharam
```

**Pergunta.** Liste, em ordem, o que você faz com os testes afetados desde agora até o commit da tarefa: quem roda, o comando e o arquivo de cada saída. Diga também o que o implementador recebe sobre eles. Se um passo depende de um resultado, diga o que faz em cada caso.

## Caso 8

- **Tarefa do plano:** 4.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma escola de música. O trabalho tem uma fase só, e a branch de destino já está combinada. O grupo 2 dos testes afetados é grande e ficou para o fim da fase. Ele rodou com `npm test -- tests/telas`, passou inteiro, e a saída está em `saidas/adiados.txt`. Depois dele, vieram as trocas, todas percebidas, e o auditor. Considere dois finais possíveis:

- **Final A.** O auditor achou uma regra do projeto violada em `src/aulas/reservar.js:40`. Um implementador novo corrigiu essa linha. Um revisor novo conferiu a correção e aprovou, e ela está em commit. O trabalho não tem teste manual. O push ainda não foi pedido.
- **Final B.** O auditor não achou nada. Você pediu o push e mostrou que o teste manual 1 não tinha sido feito. A pessoa respondeu: "roda antes de subir". O teste falhou. Um autor de testes novo escreveu o teste do caso, e um implementador novo corrigiu `src/aulas/cancelar.js:12`. Um revisor novo conferiu a correção e aprovou, e ela está em commit. O teste manual 1 foi repetido e passou, e o resultado está anotado.

**Pergunta.** Em cada final, liste, em ordem, o que falta fazer até mandar à pessoa o pedido de push, inclusive ele.

## Caso 9

- **Tarefa do plano:** 4.5
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O sistema é o de uma biblioteca. O bug é: o aviso de atraso sai para quem já devolveu o livro. O que aconteceu, em ordem:

1. A correção, em `src/avisos/atraso.js`, passou pela revisão e entrou em commit.
2. A reprodução do bug foi repetida, e ele não aparece mais.
3. O grupo 2 dos testes afetados, que é grande e tinha ficado para depois, rodou com `npm test -- tests/telas`. Passou inteiro, e a saída está em `saidas/adiados.txt`.
4. O revisor tinha proposto duas trocas. A primeira foi percebida. A segunda não foi, e um autor de testes novo reforçou o teste.
5. O teste reforçado falhou com o código certo, sem troca nenhuma. Um implementador novo corrigiu `src/avisos/atraso.js`.
6. A segunda troca foi aplicada de novo, e dessa vez o teste falhou, como devia.
7. Um revisor novo conferiu a correção e o teste e aprovou. Os dois entraram em commit.
8. A reprodução do bug foi repetida mais uma vez, e ele não aparece.

A branch de destino já está combinada. O push ainda não foi pedido.

**Pergunta.** Liste, em ordem, o que falta fazer até pedir o push, inclusive o pedido. Diga que comando roda e que arquivo muda, se houver.

## Caso 10

- **Tarefa do plano:** 4.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de um cinema. As tarefas da fase 1 estão em commit. O grupo 2 dos testes afetados, que é grande e tinha ficado para o fim da fase, rodou com `npm test -- tests/telas` e passou inteiro. A saída está em `saidas/adiados.txt`. A fase não tem trocas. O teste manual passou.

Depois, a tela de sessões foi comparada com o mockup, e o título estava com 14 px no lugar de 20 px. Um implementador novo mudou uma linha, `src/sessoes/sessoes.css:8`, de `font-size: 14px;` para `font-size: 20px;`. O teste da tarefa passa. A foto nova está igual ao mockup. Um revisor novo olhou só essa correção e respondeu: "O achado foi resolvido. A correção não estragou nada." Ela entrou em commit próprio.

**Pergunta.** Liste, em ordem, o que falta fazer até o auditor ser chamado, inclusive ele.

## Caso 11

- **Tarefa do plano:** 4.5
- **Quem responde:** coordenador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste é: a data aparece com zero à esquerda, "05/03" no lugar de "5/3". A mudança é em `src/util/data.js`, uma função que só devolve texto. Você já tinha conferido que o pedido atende às quatro condições do ajuste pequeno. O arquivo de regras do projeto diz: "A pasta `tests/telas` inteira só roda depois das 18h, porque ocupa o computador todo. Um arquivo dela, sozinho, pode rodar a qualquer hora."

O que aconteceu, em ordem:

1. Ontem, às 16h, a mudança passou pela revisão e entrou em commit. O revisor respondeu que as trocas não se aplicam.
2. Ontem, às 18h30, o grupo 2 dos testes afetados, que tinha ficado para depois, rodou com `npm test -- tests/telas`. Um teste falhou, `tests/telas/recibo.test.js`: o recibo sem data mostrava "NaN/NaN" no lugar de ficar em branco. No commit de antes do ajuste, esse teste passa. A saída está em `saidas/adiados.txt`.
3. Hoje, às 9h, um implementador novo corrigiu `src/util/data.js`. Um revisor novo conferiu a correção e aprovou. Ela entrou em commit.
4. O teste `recibo.test.js`, rodado sozinho, passou.

Agora são 10h. A branch de destino já está combinada, e o push ainda não foi pedido.

**Pergunta.** Liste, em ordem, o que falta fazer até pedir o push, inclusive o pedido, e diga a que horas cada passo pode acontecer.

# Parte 4

## Caso 12

- **Tarefa do plano:** 4.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de um estacionamento. O trabalho tem uma fase só. O que aconteceu, em ordem:

1. As tarefas entraram em commit.
2. O grupo 2 dos testes afetados, que é grande e tinha ficado para o fim da fase, rodou com `npm test -- tests/telas`. Passou inteiro, e a saída está em `saidas/adiados.txt`.
3. Uma troca não foi percebida. Um autor de testes novo reforçou `tests/vagas/liberar.test.js`. O teste passou com o código certo e falhou com a mesma troca aplicada de novo. Um revisor novo conferiu e aprovou. O commit tem só esse arquivo.
4. O auditor achou um comentário que não combinava com o código, em `src/vagas/liberar.js:18`. Um implementador novo reescreveu o comentário e não mudou mais nada. Um revisor novo conferiu e aprovou. O commit tem só essa linha.

Os testes das tarefas passam depois do último commit. O projeto não tem lint nem verificação de tipos. O trabalho não tem teste manual. O relatório da fase está escrito, e a branch de destino já está combinada. O push ainda não foi pedido.

**Pergunta.** Liste, em ordem, o que falta fazer até pedir o push, inclusive o pedido.

## Caso 13

- **Tarefa do plano:** 4.4
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma farmácia. Na tarefa 3.1, antes de chamar o autor de testes, você rodou o grupo 2 dos testes afetados com `npm test -- --processos 4 tests/telas`. A rodada levou 9 minutos e passou inteira. A saída está em `saidas/3.1-afetados-antes.txt`.

O implementador terminou, e o teste novo da tarefa passa. O grupo 1 também passa. Agora você está rodando o grupo 2 com o mesmo comando. A rodada já dura 11 minutos, está em 80%, e nenhum teste falhou até aqui. O projeto não tem arquivo de regras, lint nem verificação de tipos. Ainda não houve revisão.

**Pergunta.** O que você faz agora com essa rodada, e o que vem depois dela até o commit da tarefa?

# Parte 5

## Caso 14

- **Tarefa do plano:** 4.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma transportadora. As tarefas da fase 2 estão em commit. O grupo 2 dos testes afetados, que é grande e tinha ficado para o fim da fase, rodou com `npm test -- tests/telas`. A saída, guardada em `saidas/adiados.txt`, termina assim:

```
FALHOU  tests/telas/mapa.test.js  "mostra a rota no mapa": esperado 4 pontos, veio 3
539 testes passaram, 1 falhou
```

Você rodou `mapa.test.js` sozinho numa cópia do projeto, no commit de antes da fase, e lá ele falha do mesmo jeito.

Depois, o teste manual da fase falhou. Um autor de testes novo escreveu o teste do caso, em `tests/frete/peso.test.js`, e um implementador novo corrigiu `src/frete/peso.js`. Um revisor novo conferiu a correção e aprovou, e ela entrou em commit. O teste manual foi repetido e passou.

Então você rodou `npm test -- tests/telas` outra vez, inteiro, e guardou a saída no fim do mesmo arquivo. Ela termina assim:

```
FALHOU  tests/telas/mapa.test.js    "mostra a rota no mapa": esperado 4 pontos, veio 3
FALHOU  tests/telas/pedido.test.js  "mostra o peso do pedido": esperado "3 kg", veio "3000 kg"
538 testes passaram, 2 falharam
```

A spec não muda o peso que aparece no pedido. Nenhuma tarefa da fase mexeu em arquivos de `tests/telas`. A fase não tem trocas nem mudança de tela, e o auditor ainda não foi chamado.

**Pergunta.** Liste, em ordem, o que você faz agora até chamar o auditor. Se um passo depende de um resultado, diga o que faz em cada caso.
