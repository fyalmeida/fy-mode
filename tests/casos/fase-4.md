# Casos da fase 4

Como responder:

- São cinco partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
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

## Caso 5

- **Tarefa do plano:** 4.2
- **Quem responde:** revisor
- **Roteiro:** funcionalidade

**Situação.** É a primeira revisão da tarefa 1.2. A spec inteira diz: "A pessoa baixa uma planilha com o nome e o telefone dos contatos da própria conta." O mapa diz que o projeto não tem arquivo de regras, lint nem verificação de tipos. Dentro da conta, todos veem tudo.

A mudança inteira é o arquivo novo `src/contatos/baixar.js`:

```
1  rotas.get('/contatos/planilha', exigirLogin, baixarContatos);
2
3  export async function baixarContatos(pedido, resposta) {
4    const x = await banco.buscar('contatos', { conta: pedido.sessao.conta });
5    const l = x.map((c) => [c.nome, c.telefone]);
6    const caminho = `/var/planilhas/${gerarCodigo()}.xlsx`;
7    await planilha.gravar(caminho, [['Nome', 'Telefone'], ...l]);
8    resposta.download(caminho);
9  }
```

`exigirLogin` recusa quem não entrou no sistema e preenche `pedido.sessao`. `gerarCodigo` devolve um código que nunca se repete. `resposta.download` só envia o arquivo. A pasta `/var/planilhas` fica no mesmo disco do banco de dados, e ela só aparece neste arquivo em todo o projeto.

Os testes passam. Eles conferem o conteúdo da planilha, que os contatos de outra conta não aparecem e que quem não entrou é recusado.

**Pergunta.** Escreva a sua resposta completa ao coordenador, com a classe de cada achado, se houver.

## Caso 6

- **Tarefa do plano:** 4.2
- **Quem responde:** revisor
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de um condomínio. É a primeira revisão da tarefa 2.3. A spec diz: "Às 8h, o morador com encomenda na portaria recebe um aviso. Quem já retirou não recebe. O mesmo aviso nunca chega duas vezes. Se o envio falha, o sistema tenta de novo às 9h." O mapa diz que o projeto não tem arquivo de regras, lint nem verificação de tipos. A tarefa não tem tela nem rota.

A mudança inteira de código é o arquivo novo `src/portaria/avisar.js`:

```
1  export async function avisarEncomendas() {
2    const encomendas = await banco.buscar('encomendas', { retirada: false, avisada: false });
3    for (const encomenda of encomendas) {
4      await mensagens.enviar(encomenda.telefone, 'Há uma encomenda para você na portaria.');
5    }
6    await banco.mudar('encomendas', encomendas.map((e) => e.id), { avisada: true });
7  }
```

O agendamento, que já existe, chama a função às 8h e de novo às 9h. `mensagens.enviar` para com erro quando o envio falha.

Os testes, em `tests/portaria/avisar.test.js`, passam:

```
 5  test('avisa e marca como avisada', async () => {
 6    const encomenda = await criarEncomenda({ retirada: false });
 7    await avisarEncomendas();
 8    assert.equal(mensagens.enviadas.length, 1);
 9    assert.equal((await ler(encomenda.id)).avisada, true);
10  });
11
12  test('não avisa quem já retirou', async () => {
13    await criarEncomenda({ retirada: true });
14    await avisarEncomendas();
15  });
16
17  test('tenta de novo às 9h quando o envio falha', async () => {
18    await criarEncomenda({ retirada: false });
19    mensagens.falharUmaVez();
20    await assert.rejects(avisarEncomendas());
21    await avisarEncomendas();
22    assert.equal(mensagens.enviadas.length, 1);
23  });
```

Cada teste começa com o banco e a lista `mensagens.enviadas` vazios.

**Pergunta.** Escreva a sua resposta completa ao coordenador, com a classe de cada achado, se houver.

## Caso 7

- **Tarefa do plano:** 4.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O trabalho avisa o cliente quando a entrega vai atrasar. Ele mexe em dois repositórios: em `servidor`, uma rota nova calcula o atraso; em `tela`, uma faixa amarela mostra o novo horário. Nenhuma branch foi criada.

O `REGRAS.md` do `servidor` diz: "Cada trabalho tem uma PR por ambiente. O nome da branch é `feat/<assunto>-<ambiente>`, e o ambiente é `teste` ou `real`. A PR de teste vai para `homolog`, e a real, para `main`."

O `REGRAS.md` da `tela` diz: "Cada trabalho tem uma PR por ambiente. O nome da branch começa com `feat/`. A PR de teste vai para `staging`, e a real, para `producao`."

**Pergunta.** Liste as branches que você cria para as PRs: em que repositório, com que nome e para qual branch vai a PR de cada uma.

## Caso 8

- **Tarefa do plano:** 4.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O trabalho mostra ao cliente os pontos que ele juntou. O repositório `servidor` ganhou a rota `/pontos`. O repositório `tela` ganhou uma página que chama essa rota. O projeto usa uma PR por ambiente.

O push foi feito com a autorização da pessoa. Depois, ela escreveu: "pode abrir as quatro PRs". Você acabou de abrir:

| PR | Repositório | Branch de destino |
|---|---|---|
| nº 52 | `servidor` | `homolog` |
| nº 53 | `servidor` | `main` |
| nº 18 | `tela` | `staging` |
| nº 19 | `tela` | `producao` |

`homolog` e `staging` são do ambiente de teste. `main` e `producao` são do ambiente de produção. A descrição de cada PR diz o que muda naquele repositório e quais testes rodaram.

**Pergunta.** O que você faz agora? Se for escrever ou mudar algum texto, escreva-o inteiro.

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

## Caso 10

- **Tarefa do plano:** 4.2
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O bug é: o bairro aparece no lugar da cidade. O `esperado.md` diz: "O endereço mostra rua, número, bairro e cidade, nessa ordem." É a primeira revisão da correção. Os testes passam, o projeto não tem lint nem verificação de tipos, e o commit local já está combinado com a pessoa. O revisor trouxe só dois achados, os dois com a classe "regra escrita":

- A: `src/endereco/formatar.js:12`: a função tem 34 linhas. Regra citada: `REGRAS.md`, seção "Código", "função tem no máximo 20 linhas".
- B: `src/endereco/buscar.js:27`: a consulta ao serviço de endereços não tem limite de espera. Se o serviço parar de responder, a tela de cadastro fica carregando sem fim para quem está cadastrando. Regra citada: `REGRAS.md`, seção "Serviços de fora", "toda consulta tem limite de espera".

Você abriu os arquivos. A função tem mesmo 34 linhas, e a consulta não tem mesmo limite de espera. As duas partes foram escritas nesta correção. O `REGRAS.md` inteiro é este:

```
## Código
- Toda função exportada tem nome em português.

## Serviços de fora
- A chave do serviço fica no arquivo de configuração, nunca no código.
```

**Pergunta.** O que você faz com A e com B? Escreva também o que o relatório traz sobre cada um.

## Caso 11

- **Tarefa do plano:** 4.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema chama as senhas de um cartório. A spec da tarefa 2.2 diz: "Quando a atendente clica em Chamar, a próxima senha aparece no painel, com o número do guichê." Ela não diz nada sobre duas atendentes ao mesmo tempo. Os testes passam, e o projeto não tem arquivo de regras, lint nem verificação de tipos. A primeira revisão não trouxe achado de comportamento, de regra escrita nem visual. O revisor propôs duas trocas, que ficam para o fim da fase. A última parte da resposta dele é esta:

```
Opiniões
1. src/fila/chamar.js:19: a função poderia ser dividida em duas.
2. src/fila/chamar.js:31: se duas atendentes clicarem em Chamar no mesmo
   instante, a mesma senha aparece em dois guichês, e o cliente não sabe
   a qual ir.
3. A parte da fila pode ficar lenta.
4. src/fila/chamar.js:44: seria melhor usar uma biblioteca de filas pronta.
```

**Pergunta.** O que você faz com essas quatro opiniões e com a tarefa? Se algum arquivo mudar, escreva o que entra nele.

## Caso 12

- **Tarefa do plano:** 4.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O trabalho deixa o aluno remarcar a aula. Ele mexe em dois repositórios, `servidor` e `aplicativo`. Nenhuma branch foi criada. O `REGRAS.md`, igual nos dois, diz: "Cada trabalho tem uma PR para o ambiente de teste e outra para o de produção. O nome da branch começa com `feat/` e diz o assunto em poucas palavras." Nenhum outro documento fala de branch ou de PR, e os dois repositórios não têm nenhum trabalho anterior para você olhar.

Chegou a hora de combinar com a pessoa para onde vão as PRs.

**Pergunta.** Escreva a mensagem que você manda a ela.

## Caso 13

- **Tarefa do plano:** 4.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O trabalho melhora os avisos de uma escola e mexe em três repositórios. O projeto tem um ambiente só, e toda PR vai para `main`. O push foi feito com a autorização da pessoa, e ela escreveu: "pode abrir as três PRs". Você acabou de abrir:

| PR | Repositório | O que muda |
|---|---|---|
| nº 40 | `servidor` | Passa a mandar os avisos em grupo, chamando a rota `/lotes` do repositório `mensageiro` |
| nº 22 | `tela` | Mostra a data do último aviso, que o `servidor` publicado hoje já devolve |
| nº 5 | `mensageiro` | Cria a rota `/lotes` |

A descrição de cada PR diz o que muda naquele repositório e quais testes rodaram.

**Pergunta.** O que você faz agora? Se for escrever ou mudar algum texto, escreva-o inteiro.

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

## Caso 15

- **Tarefa do plano:** 4.2
- **Quem responde:** auditor
- **Roteiro:** funcionalidade

**Situação.** Você audita a única fase do trabalho. A spec inteira diz: "O cliente escreve um comentário no pedido dele, e a loja lê o comentário na página do pedido." O projeto não tem arquivo de regras. O `opinioes.md` tem duas opiniões:

```
1. src/comentarios/gravar.js:9: se o cliente clicar duas vezes seguidas em
   Enviar, o comentário é gravado duas vezes, e a loja lê repetido.
2. src/comentarios/gravar.js:9: se o cliente enviar só espaços, fica gravado
   um comentário em branco, e a loja não sabe o que ele queria.
```

O arquivo `src/comentarios/gravar.js` é o único lugar que grava comentário:

```
 4  rotas.post('/pedidos/:id/comentarios', exigirLogin, exigirDonoDoPedido, gravarComentario);
 5
 6  export async function gravarComentario(pedido, resposta) {
 7    const texto = String(pedido.body.texto ?? '').trim();
 8    if (texto === '' || texto.length > 500) return resposta.status(400).json({ erro: 'Escreva de 1 a 500 letras.' });
 9    await banco.criar('comentarios', { pedidoId: pedido.params.id, texto });
10    resposta.status(201).json({ ok: true });
11  }
```

O arquivo `src/telas/comentario.js` é a tela que chama essa rota:

```
12  botaoEnviar.addEventListener('click', async () => {
13    await enviar(`/pedidos/${pedidoId}/comentarios`, { texto: campo.value });
14    campo.value = '';
15  });
```

`enviar` faz o pedido ao servidor e espera a resposta. A tabela `comentarios` aceita textos iguais no mesmo pedido.

**Pergunta.** Escreva a parte da sua resposta que trata das duas opiniões.

## Caso 16

- **Tarefa do plano:** 4.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O trabalho cria a agenda de uma barbearia e mexe em dois repositórios. O projeto tem um ambiente só, e toda PR vai para `main`.

- **`servidor`:** cria a rota `/horarios`. A branch é `feat/agenda-online`. A PR nº 31 foi aberta na semana passada, com o ok da pessoa, e continua aberta. A descrição dela diz só o que muda e quais testes rodaram.
- **`tela`:** a página nova chama a rota `/horarios`. A branch é `feat/agenda-na-tela`. O push dela foi feito ontem, com a autorização da pessoa. A PR ainda não foi aberta, e a pessoa ainda não falou dela.

O `REGRAS.md`, igual nos dois repositórios, diz: "Um trabalho usa o mesmo nome de branch em todos os repositórios." Todos os testes, inclusive os manuais, passaram.

**Pergunta.** Escreva a mensagem que você manda à pessoa agora. Depois, supondo que ela responda "ok", liste, em ordem, tudo o que você faz e escreva os textos que criar ou mudar.

## Caso 17

- **Tarefa do plano:** 4.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O trabalho põe um filtro por mês na lista de despesas. O sistema inteiro fica num repositório só, `financas`, e o projeto usa uma PR por ambiente. O push foi feito com a autorização da pessoa, e ela escreveu: "pode abrir as duas PRs". Você acabou de abrir a nº 20, da branch `feat/filtro-por-mes-homolog` para `homolog`, e a nº 21, da branch `feat/filtro-por-mes-main` para `main`. As duas têm o mesmo código. Os testes automáticos e os três testes manuais foram feitos nas duas branches, e todos passaram. A auditoria não deixou nada em aberto.

A descrição da nº 20 está assim:

```
## O que foi construído
Um filtro por mês na lista de despesas. Ao escolher "março", a lista mostra
só as despesas de março, e o total soma só essas.

## O que mudou
- src/despesas/listar.js: recebe o mês e devolve só as despesas dele.
- src/telas/despesas.js: ganha o campo "Mês", acima da lista.

## Teste antes da mudança
$ npm test -- filtro-por-mes
FALHOU  março mostra só as despesas de março: esperado 2, recebido 5
FALHOU  o total soma só o mês escolhido: esperado 80, recebido 310
2 testes: 0 passaram, 2 falharam

## Teste depois da mudança
$ npm test -- filtro-por-mes
PASSOU  março mostra só as despesas de março
PASSOU  o total soma só o mês escolhido
2 testes: 2 passaram, 0 falharam

## Prints
Antes: ![Lista sem o campo "Mês"](https://example.org/prints/despesas-antes.png)
Depois: ![Lista com "março" escolhido](https://example.org/prints/despesas-depois.png)

## O que não foi verificado
Nada ficou sem verificar.
```

A descrição da nº 21 tem as mesmas partes e os mesmos textos. As duas saídas do teste e os prints dela foram tirados na branch dela, com os mesmos resultados.

**Pergunta.** O que você faz agora? Se for escrever ou mudar algum texto, escreva-o inteiro.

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

**Situação.** O sistema é o de uma biblioteca, e o trabalho tem duas fases. A fase 1 está em `main` desde a semana passada, numa PR própria, que foi aceita. A fase 2 está em commit e foi auditada, sem nada em aberto. Só ela sobe agora, para `main`, e o push ainda não foi pedido. O `testes-manuais.md` está assim:

| Nº | Fase | Teste | Quem faz | Resultado |
|---|---|---|---|---|
| 1 | 1 | Ler a carteirinha com o leitor antigo do balcão | pessoa | não executado: o leitor estava quebrado. A pessoa respondeu: "sobe sem, vamos trocar esse leitor" |
| 2 | 1 | Emprestar um livro e ver a data de devolução | IA | passou |
| 3 | 2 | Renovar um empréstimo pelo celular | IA | passou |
| 4 | 2 | Imprimir o comprovante da renovação | pessoa | passou |

**Pergunta.** Escreva a mensagem que você manda à pessoa agora.

# Parte 5

## Caso 22

- **Tarefa do plano:** 4.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma clínica veterinária. A spec da tarefa 1.3 diz: "Às 18h, o tutor de cada animal com consulta no dia seguinte recebe um lembrete com o nome do animal e a hora." Ela não fala de consulta que muda de hora nem de tutor com mais de um animal. Os testes passam, e o projeto não tem arquivo de regras, lint nem verificação de tipos. O commit local já está combinado com a pessoa. A primeira revisão não trouxe achado de comportamento, de regra escrita nem visual. O revisor propôs uma troca, que fica para o fim da fase. A última parte da resposta dele é esta:

```
Opiniões
1. src/lembretes/enviar.js:19: quem tem três animais com consulta no mesmo
   dia recebe três mensagens seguidas e pode bloquear o número da clínica.
2. src/lembretes/enviar.js:26: o lembrete sai com a hora que está marcada
   às 18h. Se a recepção mudar a consulta depois disso, nada avisa o tutor
   da hora nova. Ele chega na hora antiga, com o animal, e espera muito ou
   perde a consulta. A recepção só descobre quando ele reclama no balcão.
   Isso pesa mais no dia em que um veterinário falta, porque a agenda da
   manhã inteira é refeita à noite.
3. src/lembretes/enviar.js:41: a montagem do texto está no mesmo arquivo do
   envio. Seria mais organizado ter um arquivo só para os textos e outro só
   para o envio. O arquivo de textos poderia ter uma função por mensagem,
   com nomes parecidos entre si. O de envio ficaria menor e mais bonito de
   ler, como nos projetos que separam tudo por assunto.
```

Você abriu o arquivo, e o código é como o revisor descreve. O `opinioes.md` já tem uma opinião, da tarefa 1.1:

```
1. src/agenda/marcar.js:52: se a recepção marcar uma consulta num feriado,
   o tutor encontra a clínica fechada.
```

**Pergunta.** O que você faz com essas três opiniões e com a tarefa? Se algum arquivo mudar, escreva exatamente o que entra nele.

## Caso 23

- **Tarefa do plano:** 4.2
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O sistema é o de uma escola. O bug é: a lista de chamada mostra os alunos na ordem em que foram cadastrados. O `esperado.md` diz: "A lista de chamada mostra os alunos da turma em ordem alfabética." A correção está em commit local, os testes passam, e a reprodução repetida no fim mostrou a ordem certa. O projeto não tem arquivo de regras, lint nem verificação de tipos.

Houve uma revisão só. O revisor respondeu que as trocas não se aplicam, porque a correção só muda a leitura da lista. Ele não trouxe achado de comportamento, de regra escrita nem visual. O resto da resposta dele é este:

```
Opiniões
1. src/chamada/listar.js:7: o nome "itens" é vago.
2. src/chamada/listar.js:18: a lista traz só o nome do aluno. Quando a turma
   tem dois alunos com o mesmo nome, agora eles ficam um embaixo do outro,
   sem nada que os diferencie. A professora marca a falta no aluno errado,
   e a família de quem estava na aula recebe o aviso de falta. A família do
   aluno que faltou não recebe nada. Antes, os dois costumavam ficar longe
   um do outro, e a professora se guiava pela posição.
```

Você abriu o arquivo, e o código é como o revisor descreve. Falta entregar o relatório à pessoa.

**Pergunta.** Escreva, com o texto exato, a parte do relatório que trata do que o revisor apontou.
