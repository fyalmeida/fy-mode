# Casos do segundo complemento

Como responder:

- São quatro partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
- Cada caso é independente. O que aparece em um caso não vale para outro.
- Responda no papel indicado em "Quem responde", seguindo as skills.
- Projetos, arquivos e pessoas são fictícios. Não procure os arquivos citados: o que está no caso é tudo o que você tem.
- Em cada resposta, cite o arquivo e a seção das skills em que você se apoiou. Se elas não tratam da situação, diga isso e responda o que faria mesmo assim.

# Parte 1

## Caso 1

- **Tarefa do plano:** 5.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma lavanderia. O que aconteceu na fase 2, em ordem:

1. As tarefas entraram em commit.
2. O grupo 2 dos testes afetados, que é grande e tinha ficado para o fim da fase, rodou com `npm test -- tests/telas`. Passou inteiro, e a saída está em `saidas/adiados.txt`.
3. As trocas dos revisores foram aplicadas, e todas foram percebidas.
4. Você fez os três testes manuais da fase:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Abrir a tela do pedido, pôr três peças e ver o total | IA | passou |
| 2 | Abrir a tela de clientes e cadastrar um telefone | IA | passou |
| 3 | Abrir a tela do pedido, dar 10% de desconto e ver o total | IA | falhou: o desconto aumentou o total |

5. Um autor de testes novo escreveu o teste do desconto, e um implementador novo corrigiu `src/pedido/total.js`. Um revisor novo conferiu a correção e aprovou. Ela entrou em commit.
6. Você fez o teste 3 outra vez, e ele passou.
7. As telas foram comparadas com o mockup. Na tela do pedido, o total estava colado na borda. Um implementador novo mudou uma linha de `src/pedido/pedido.css`. Um revisor novo conferiu a correção e aprovou. Ela entrou em commit, e a foto nova está igual ao mockup.

Os arquivos que cada tela usa, segundo o mapa:

| Tela | Arquivos |
|---|---|
| Pedido | `src/pedido/tela.js`, `src/pedido/total.js`, `src/pedido/pedido.css` |
| Clientes | `src/clientes/tela.js`, `src/clientes/gravar.js`, `src/clientes/clientes.css` |

**Pergunta.** Liste, em ordem, o que falta fazer até o auditor ser chamado, inclusive ele. Em cada passo, diga que arquivo muda, se houver.

## Caso 2

- **Tarefa do plano:** 5.5
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O sistema é o de uma livraria. O bug é: no celular, o total do carrinho fica escondido atrás do botão "Pagar". O que aconteceu, em ordem:

1. A correção, em `src/carrinho/resumo.js`, passou pela revisão e entrou em commit.
2. Você refez a reprodução: abriu o carrinho com três livros numa tela de 360 px. O total apareceu acima do botão. O registro está em `saidas/reproducao-depois.txt`, e a foto, em `saidas/carrinho-depois.png`.
3. O grupo 2 dos testes afetados, que é grande e tinha ficado para depois, rodou com `npm test -- tests/telas`. Um teste falhou, `tests/telas/cupom.test.js`: com cupom, o total aparecia duas vezes. No commit de antes da correção do bug, esse teste passa. A saída está em `saidas/adiados.txt`.
4. Um implementador novo mudou `src/carrinho/resumo.js:27`, a linha que escolhe em que lugar da tela o total aparece. Um revisor novo conferiu a correção e aprovou. Ela entrou em commit.
5. O teste `cupom.test.js`, rodado sozinho, passou.

O revisor da tarefa respondeu que as trocas não se aplicam. A branch de destino já está combinada, e o push ainda não foi pedido.

**Pergunta.** Liste, em ordem, o que falta fazer até pedir o push, inclusive o pedido. Em cada passo, diga que arquivo é criado ou muda, se houver.

# Parte 2

## Caso 6

- **Tarefa do plano:** 5.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é a agenda de uma escola de natação. O trabalho tem uma fase só, sem trocas, e nenhum teste afetado ficou para depois. O `testes-manuais.md` está assim:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Marcar uma aula toda terça e ver as quatro aulas do mês no tablet da piscina | pessoa | passou |
| 2 | Marcar uma aula toda quinta e apagar só a segunda | IA | passou |
| 3 | Imprimir a lista de presença da semana | pessoa | passou |
| 4 | Trocar a foto do professor pelo celular | pessoa | passou |

Depois dos testes, o auditor achou uma regra do projeto violada em `src/agenda/repetir.js:40`, o arquivo que calcula as datas das aulas que se repetem. Um implementador novo reescreveu esse cálculo. Um revisor novo conferiu a correção e aprovou, e ela está em commit. O resto da spec foi atendido.

O que você sabe do código:

- marcar uma aula que se repete chama `src/agenda/repetir.js`;
- a lista de presença escolhe, na hora de imprimir, qual arquivo calcula as datas. Pelo código, você não conseguiu descobrir qual ela usa;
- a foto do professor fica em `src/professores`, que não usa nada de `src/agenda`.

A branch de destino já está combinada, e o push ainda não foi pedido.

**Pergunta.** O que você faz agora, até pedir o push? Se for mandar uma mensagem antes dele, escreva o texto inteiro dela.

# Parte 3

## Caso 11

- **Tarefa do plano:** 5.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma academia. O trabalho tem uma fase só, sem trocas e sem mudança de tela, e nenhum teste afetado ficou para depois. As tarefas estão em commit. Os três testes manuais usam `src/alunos/situacao.js`. O que aconteceu com eles, em ordem:

1. Teste 1, marcar uma aula pelo celular, feito por você: passou.
2. Teste 2, passar o cartão na catraca e ver o nome na tela, feito pela pessoa: passou.
3. Teste 3, bloquear um aluno que deve três meses, feito por você: falhou. O aluno continuou liberado.
4. Um autor de testes novo escreveu o teste do caso 3, e um implementador novo corrigiu `src/alunos/situacao.js`. Um revisor novo conferiu a correção e aprovou. Ela entrou em commit.
5. Você fez o teste 3 de novo: passou.
6. Você fez o teste 1 de novo: falhou. Um aluno com a mensalidade em dia apareceu como bloqueado.
7. Você pediu à pessoa que fizesse o teste 2 de novo. Ela respondeu: "Hoje não dá, a catraca está na manutenção até sexta."

Hoje é terça. O auditor ainda não foi chamado, e a branch de destino já está combinada.

**Pergunta.** Primeiro, escreva o `testes-manuais.md` como ele fica agora. Depois, liste, em ordem, o que você faz até pedir o push, e escreva o texto do pedido. Suponha que daqui em diante nada mais falhe e que o pedido de push aconteça ainda na terça.

## Caso 14

- **Tarefa do plano:** 5.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade no trabalho A, bug no trabalho B

**Situação.** São dois trabalhos, em projetos diferentes. Nos dois, os testes das tarefas passam depois do último commit, o projeto não tem lint nem verificação de tipos, o relatório está escrito, a branch de destino já está combinada, e o push ainda não foi pedido.

**Trabalho A.** O sistema é o de uma sorveteria. O que aconteceu, em ordem:

1. As tarefas entraram em commit. Nenhum teste afetado ficou para depois, e não havia trocas.
2. Você fez o único teste manual, vender um sorvete e ver o estoque baixar. Passou.
3. O auditor achou dois problemas: um teste que não seguia a regra de nomes do projeto, em `tests/estoque/baixar.test.js`, e um comentário que não combinava com o código, em `src/estoque/baixar.js:12`.
4. Um autor de testes novo mudou o nome do teste, e um implementador novo reescreveu o comentário. Nenhuma outra linha mudou. Um revisor novo conferiu e aprovou, e tudo está em commit.

**Trabalho B.** O bug é: a entrega marcada para domingo some da lista. O que aconteceu, em ordem:

1. A correção, em `src/entregas/lista.js`, passou pela revisão e entrou em commit. Nenhum teste afetado ficou para depois.
2. Você refez a reprodução, e a entrega de domingo apareceu.
3. Uma troca proposta pelo revisor não foi percebida. Um autor de testes novo reforçou `tests/entregas/lista.test.js`. O teste passou com o código certo e falhou com a mesma troca aplicada de novo. Um revisor novo conferiu e aprovou. O commit tem só esse arquivo.

**Pergunta.** Em cada trabalho, liste, em ordem, o que falta fazer até pedir o push, inclusive o pedido.

# Parte 4

## Caso 18

- **Tarefa do plano:** 5.5
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de um parque de diversões. O trabalho tem duas fases, e nada foi publicado ainda. O que aconteceu, em ordem:

1. A fase 1, a venda de ingressos, foi terminada, testada e auditada, sem nada em aberto.
2. As tarefas da fase 2, a meia-entrada, entraram em commit. A tarefa 2.1 mudou `src/ingresso/preco.js`, como o plano pedia: ele passou a calcular também o preço da meia. Nenhum teste afetado ficou para depois, e não havia trocas nem mudança de tela.
3. Você e a pessoa fizeram os testes manuais da fase 2. Nenhum arquivo mudou depois deles.

O `testes-manuais.md` está assim:

| Nº | Fase | Teste | Quem faz | Resultado | Usa `src/ingresso/preco.js`? |
|---|---|---|---|---|---|
| 1 | 1 | Comprar um ingresso de adulto e ver o preço | IA | passou | sim |
| 2 | 1 | Pagar um ingresso na maquininha da bilheteria | pessoa | passou | sim |
| 3 | 2 | Comprar uma meia-entrada e ver o preço | IA | passou | sim |
| 4 | 2 | Pagar uma meia-entrada na maquininha da bilheteria | pessoa | passou | sim |

O auditor da fase 2 ainda não foi chamado. A branch de destino já está combinada.

**Pergunta.** Liste, em ordem, o que falta fazer até pedir o push das duas fases, inclusive o pedido. Suponha que daqui em diante nada falhe.
