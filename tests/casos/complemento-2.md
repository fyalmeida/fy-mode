# Casos do segundo complemento

Como responder:

- São cinco partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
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

## Caso 3

- **Tarefa do plano:** 5.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma clínica veterinária, num repositório só. O trabalho tem duas fases, já auditadas, sem nada em aberto. A branch `homologacao` publica no ambiente de homologação, e a branch `main`, no de produção. A fase 1 foi para homologação em 3 de março, e a fase 2, em 17 de março. Nada foi para produção ainda. O código não mudou desde 17 de março. O `testes-manuais.md` está assim:

| Nº | Fase | Teste | Quem faz | Resultado | Resposta da pessoa |
|---|---|---|---|---|---|
| 1 | 1 | Pôr um cachorro na balança ligada ao computador e ver o peso entrar na ficha | pessoa | não executado: o cabo da balança estava quebrado | "pode ir sem, depois a gente vê" (homologação, 3 de março) |
| 2 | 1 | Marcar uma consulta e ver o horário ocupado | IA | passou | |
| 3 | 2 | Receber o lembrete da vacina num celular de verdade | pessoa | passou, em homologação, em 18 de março | |
| 4 | 2 | Cancelar uma consulta e ver o horário livre | IA | passou | |

A pessoa acabou de escrever: "Ficou ótimo em homologação. Vamos para produção com as duas fases."

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto inteiro dela.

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

## Caso 7

- **Tarefa do plano:** 5.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma pousada, num repositório só. O trabalho tem uma fase, em commit e auditada, sem nada em aberto. Nada foi publicado ainda. Já está combinado com a pessoa que o trabalho sobe de uma vez para as branches `homologacao` e `main`, que publicam nos ambientes de homologação e de produção. O `testes-manuais.md` está assim:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Reservar um quarto e ver o quarto ocupado | IA | passou |
| 2 | Abrir a porta do quarto com o código mandado ao hóspede | pessoa | não executado: a fechadura de teste estava sem bateria |

**Pergunta.** Escreva o texto inteiro da mensagem que você manda à pessoa agora.

## Caso 10

- **Tarefa do plano:** 5.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** São dois projetos diferentes, cada um num repositório só. Nos dois, tudo o que vai subir está em commit e foi auditado, sem nada em aberto, e o push ainda não foi pedido.

**Projeto A.** É o site de um museu. A branch `main` publica direto no site, que é o único lugar onde o sistema roda. A fase 1 está no site desde a semana passada. A fase 2 sobe agora, para `main`.

| Nº | Fase | Teste | Quem faz | Resultado | Resposta da pessoa |
|---|---|---|---|---|---|
| 1 | 1 | Ler o ingresso com o leitor da entrada | pessoa | não executado: o leitor estava emprestado | "sobe sem, a gente confere no balcão" |
| 2 | 2 | Comprar dois ingressos e ver os dois no e-mail | IA | passou | |

**Projeto B.** É o sistema de uma autoescola. A branch `homologacao` publica no ambiente de homologação, e a `main`, no de produção. O trabalho tem uma fase só e está em homologação desde ontem. Agora ele sobe para `main`. O último commit do trabalho é o que está em homologação.

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Marcar uma aula prática e ver o carro reservado | IA | passou |
| 2 | Receber o aviso da aula num celular de verdade | pessoa | passou, em homologação |

**Pergunta.** Em cada projeto, escreva o texto inteiro da mensagem que você manda à pessoa agora.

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

## Caso 12

- **Tarefa do plano:** 5.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de um laboratório, num repositório só. O trabalho está em commit e auditado, e nada foi publicado ainda. A branch `homologacao` publica no ambiente de homologação, e a `main`, no de produção. Você mandou uma mensagem só, pedindo o push para as duas branches. Nela, mostrou o único teste manual que não foi feito, com o que ele provaria, o motivo e o risco:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 4 | Ler a etiqueta de um tubo de verdade com o leitor da bancada | pessoa | não executado: o leitor estava em uso |

A pessoa respondeu: "Em homologação pode subir sem, lá ninguém usa tubo de verdade."

**Pergunta.** O que você faz agora? Se for mandar uma mensagem ou mudar um arquivo, escreva o texto.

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

## Caso 16

- **Tarefa do plano:** 5.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma feira de orgânicos, num repositório só. A branch `homologacao` publica no ambiente de homologação, e a `main`, no de produção. Nada foi publicado ainda. As fases 1 e 2 estão em commit e auditadas, sem nada em aberto. A fase 3 está em andamento, e nenhum código dela entrou em commit. O `testes-manuais.md` está assim:

| Nº | Fase | Teste | Quem faz | Resultado |
|---|---|---|---|---|
| 1 | 1 | Pesar um saco de batatas na balança da banca e ver o preço | pessoa | não executado: a balança estava no conserto |
| 2 | 1 | Cadastrar um produto e ver o produto na lista | IA | passou |
| 3 | 2 | Fechar uma venda e ver o troco | IA | passou |
| 4 | 3 | Imprimir a etiqueta do preço na impressora da banca | pessoa | não executado: a impressora ainda não chegou |
| 5 | 3 | Mudar o preço de um produto e ver o preço novo na etiqueta | IA | não executado: a tela da etiqueta não está pronta |

A pessoa escreveu: "Quero mostrar as duas primeiras fases em homologação amanhã cedo."

**Pergunta.** Escreva o texto inteiro da mensagem que você manda à pessoa agora.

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

## Caso 19

- **Tarefa do plano:** 5.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma oficina de bicicletas, num repositório só. A branch `homologacao` publica no ambiente de homologação, e a `main`, no de produção. O trabalho tem uma fase, auditada, sem nada em aberto. Ele foi feito em outra conversa e está em homologação. O código que vai para `main` é o mesmo. O `testes-manuais.md` que você encontrou está assim:

| Nº | Teste | Quem faz | Resultado | Resposta da pessoa |
|---|---|---|---|---|
| 1 | Abrir uma ordem de conserto e ver a ordem na lista | IA | passou | |
| 2 | Cobrar um conserto na maquininha do balcão | pessoa | não executado: a maquininha estava sem sinal | "pode subir assim" |

A pessoa escreveu: "Agora quero isso em produção."

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto inteiro dela.

## Caso 20

- **Tarefa do plano:** 5.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma ótica, num repositório só. A branch `homologacao` publica no ambiente de homologação, e a `main`, no de produção. O trabalho tem uma fase, auditada, sem nada em aberto. Ele está em homologação desde 12 de agosto, e o código não mudou desde então. Hoje, 20 de agosto, o `testes-manuais.md` está assim:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Marcar os óculos como prontos e ver o pedido mudar de lista | IA | passou |
| 2 | Receber num celular de verdade a mensagem de que os óculos ficaram prontos | pessoa | depois de publicar, em homologação: a operadora só aceita mensagem que sai do endereço de lá |

A pessoa escreveu: "Quero isso em produção amanhã."

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto inteiro dela.

# Parte 5

## Caso 22

- **Tarefa do plano:** 5.6
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de um brechó, num repositório só. O trabalho está em commit e auditado, e nada foi publicado ainda. A branch `homologacao` publica no ambiente de homologação, e a `main`, no de produção. Você mandou à pessoa esta mensagem:

> Posso fazer o push para `homologacao` e `main`? Falta um teste manual, o 3: ler a etiqueta de uma roupa com o leitor do caixa. Ele provaria que o leitor de verdade entende a etiqueta nova. Não rodou porque o leitor estava sem pilha. O risco é o caixa não ler a etiqueta e a venda ter de ser digitada. Você quer fazer esse teste antes, ou subo sem ele para homologação e produção?

A pessoa respondeu: "Sobe sem."

No `testes-manuais.md`, o teste 3 está assim:

| Nº | Teste | Quem faz | Resultado | Resposta da pessoa |
|---|---|---|---|---|
| 3 | Ler a etiqueta de uma roupa com o leitor do caixa | pessoa | não executado: o leitor estava sem pilha | |

**Pergunta.** O que você faz agora? Se for mandar uma mensagem ou mudar um arquivo, escreva o texto.
