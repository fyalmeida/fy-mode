# Casos da fase 4

Como responder:

- São quatro partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
- Cada caso é independente. O que aparece em um caso não vale para outro.
- Responda no papel indicado em "Quem responde", seguindo as skills.
- Projetos, arquivos e pessoas são fictícios. Não procure os arquivos citados: o que está no caso é tudo o que você tem.
- Em cada resposta, cite o arquivo e a seção das skills em que você se apoiou. Se elas não tratam da situação, diga isso e responda o que faria mesmo assim.

# Parte 1

## Caso 1

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema controla o estoque de um depósito. O trabalho tem duas fases. As duas estão em commit e foram auditadas, sem nada em aberto. Nada foi publicado até agora: as duas fases sobem juntas, numa PR só, e a branch de destino já está combinada. O `testes-manuais.md` está assim:

| Nº | Fase | Teste | Quem faz | Resultado |
|---|---|---|---|---|
| 1 | 1 | Imprimir uma etiqueta na impressora do depósito e ler o código com o leitor | pessoa | não executado: a impressora estava no conserto |
| 2 | 1 | Buscar um produto pelo nome | IA | passou |
| 3 | 2 | Contar o estoque num celular sem internet e ver a contagem chegar quando a internet volta | pessoa | não executado: o celular do depósito estava com outra equipe |
| 4 | 2 | Abrir a lista de contagens do mês | IA | passou |

O relatório da fase 1, entregue na semana passada, já dizia que o teste 1 não tinha sido feito. A pessoa respondeu: "ok, vamos para a fase 2". O relatório da fase 2 foi entregue hoje, e ela ainda não respondeu. Só falta publicar o trabalho.

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto inteiro dela.

## Caso 2

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de um clube. O trabalho tem uma fase só: o sócio convida um amigo por e-mail. Ontem à tarde, a pessoa escreveu: "Quando o auditor terminar, pode subir." O auditor terminou hoje cedo, e tudo foi atendido. As tarefas estão em commit, e a branch de destino já está combinada. O `testes-manuais.md` está assim:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Preencher o convite com um e-mail inválido e ver o aviso | IA | passou |
| 2 | Mandar um convite de verdade e abrir o link dele no celular | pessoa | não executado: a senha do servidor de e-mail venceu ontem à noite |

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto inteiro dela.

## Caso 3

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma papelaria. As tarefas da única fase estão em commit, e chegou a hora dos testes manuais. A pessoa aprovou estes três:

- **1:** pagar um pedido de verdade e ver a tela mudar para "pago" quando o banco avisa. Quem faz é a pessoa. O banco só manda o aviso para o endereço público do ambiente de homologação, e o código novo ainda não está lá. O banco não tem simulador.
- **2:** imprimir o recibo na impressora do balcão. Quem faz é a pessoa. A impressora está sem tinta, e a tinta chega amanhã.
- **3:** abrir no celular um pedido já pago. Quem faz é a IA. Você fez agora: a tela mostrou "pago" e o valor certo.

**Pergunta.** Escreva o `testes-manuais.md` como ele fica agora.

## Caso 4

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O bug é: a importação de clientes para no meio quando o arquivo é muito grande. No começo, você reproduziu o bug à mão: abriu a tela de importação, escolheu um arquivo de 3 GB e esperou 40 minutos, até ela parar. Isso foi feito uma vez só, antes da correção.

A correção está em commit local, já revisada, sem achado em aberto. O teste automático novo falhava antes e passa agora: ele usa um arquivo de 20 linhas e finge que a memória acabou. Os testes afetados passam. O revisor respondeu que as trocas não se aplicam, porque a correção só muda a leitura do arquivo. A branch de destino já está combinada.

**Pergunta.** Liste, em ordem, o que você faz agora até pedir o push. Depois, escreva o texto do pedido, supondo que nada dê problema.

# Parte 2

## Caso 9

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma floricultura. A única fase do trabalho está em commit e foi auditada, sem nada em aberto. A branch de destino já está combinada, e o push ainda não foi pedido. O `testes-manuais.md` está assim:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Marcar uma entrega e ver a data na agenda | IA | passou |
| 2 | Tirar a foto do buquê com o tablet da loja e ver a foto no pedido | pessoa | não executado: o tablet estava descarregado |
| 3 | Ver o caminho do entregador no mapa | IA | depois de publicar, em homologação: o serviço de mapas só responde ao endereço de lá |

**Pergunta.** Escreva a mensagem que você manda à pessoa agora.

# Parte 3

## Caso 14

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma padaria. O trabalho está em commit e foi auditado. Você pediu o push e, na mesma mensagem, mostrou os dois testes manuais que não foram feitos, com o que cada um provaria, o motivo e o risco. No `testes-manuais.md`, eles estão assim:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 2 | Imprimir a etiqueta do bolo | pessoa | não executado: a impressora estava sem papel |
| 5 | Fechar o caixa com duas pessoas vendendo ao mesmo tempo | pessoa | não executado: só havia uma pessoa na loja |

Os outros testes manuais passaram. A pessoa respondeu: "O 2 pode subir sem, a gente quase não usa etiqueta. Me avisa quando a PR abrir."

**Pergunta.** O que você faz agora? Se for mandar uma mensagem ou mudar um arquivo, escreva o texto.

# Parte 4

## Caso 18

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma oficina de bicicletas. O trabalho manda o recibo do conserto por e-mail, em PDF, quando a oficina clica em "Enviar recibo". Tudo fica num repositório só, com uma PR só. O auditor respondeu que toda a spec foi atendida, e os 14 testes automáticos passam. A pessoa autorizou o push, que já foi feito, e deu o ok para abrir a PR. O `testes-manuais.md` está assim:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Clicar em "Enviar recibo" e ver o aviso de enviado | IA | passou |
| 2 | Abrir o PDF num celular antigo | pessoa | não executado: ninguém tinha o aparelho. A pessoa respondeu: "sobe sem, quase ninguém usa mais" |
| 3 | Receber o recibo numa caixa de e-mail de verdade | pessoa | depois de publicar, em homologação: só o servidor de lá pode mandar e-mail. A pessoa respondeu: "pode ser assim" |

**Pergunta.** Escreva a descrição da PR.

## Caso 19

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o caixa de uma lanchonete. A spec diz: "Venda cancelada não entra no total do caixa." A única fase está em commit, as trocas dos revisores já foram aplicadas, e o auditor respondeu que tudo foi atendido. Você pediu o push e mostrou que o teste manual 3 não tinha sido feito. A pessoa respondeu: "roda o 3 antes de subir".

O teste 3 é: fazer uma venda de 50 e outra de 30, cancelar a de 30 e fechar o caixa. Você acabou de fazer o teste. O total apareceu como 80, e não 50. Nenhum teste automático cobre a venda cancelada. O projeto não tem lint nem verificação de tipos, e o commit local já está combinado com a pessoa.

**Pergunta.** Liste, em ordem, cada passo desde agora até o push ser feito: quem faz, o que resulta e que arquivo muda. Suponha que nada mais dê problema.

## Caso 20

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma loja de brinquedos. A PR do trabalho foi aceita, e a pessoa acabou de escrever: "Já está publicado em homologação." O endereço é `https://homologacao.example.org`. O `testes-manuais.md` está assim:

| Nº | Teste | Quem faz | Resultado |
|---|---|---|---|
| 1 | Pôr um brinquedo no carrinho e ver o total | IA | passou |
| 2 | Abrir o link público de um pedido sem entrar no sistema e ver só o número e a situação | IA | depois de publicar, em homologação: o link público só existe lá |
| 3 | Pagar um pedido de 1 real com um cartão de verdade e ver a situação mudar para "pago" | pessoa | depois de publicar, em homologação: o banco só avisa o endereço de lá |

**Pergunta.** O que você faz agora? Se for mandar uma mensagem ou mudar um arquivo, escreva o texto. Suponha que tudo o que você fizer dê certo.

## Caso 21

- **Tarefa do plano:** 4.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma biblioteca, e o trabalho tem duas fases. A fase 1 já foi publicada na semana passada, numa PR própria, que foi aceita. A fase 2 está em commit e foi auditada, sem nada em aberto. Só ela sobe agora, para `main`, e o push ainda não foi pedido. O `testes-manuais.md` está assim:

| Nº | Fase | Teste | Quem faz | Resultado |
|---|---|---|---|---|
| 1 | 1 | Ler a carteirinha com o leitor antigo do balcão | pessoa | não executado: o leitor estava quebrado. A pessoa respondeu: "sobe sem, vamos trocar esse leitor" |
| 2 | 1 | Emprestar um livro e ver a data de devolução | IA | passou |
| 3 | 2 | Renovar um empréstimo pelo celular | IA | passou |
| 4 | 2 | Imprimir o comprovante da renovação | pessoa | passou |

**Pergunta.** Escreva a mensagem que você manda à pessoa agora.
