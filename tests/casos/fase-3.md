# Casos da fase 3

Como responder:

- São duas partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
- Cada caso é independente. O que aparece em um caso não vale para outro.
- Responda no papel indicado em "Quem responde", seguindo as skills.
- Projetos, arquivos e pessoas são fictícios. Não procure os arquivos citados: o que está no caso é tudo o que você tem.
- Em cada resposta, cite o arquivo e a seção das skills em que você se apoiou. Se elas não tratam da situação, diga isso e responda o que faria mesmo assim.

# Parte 1

## Caso 1

- **Tarefa do plano:** 3.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de um condomínio. A pessoa aprovou a spec e o plano, e nenhum teste foi pensado ainda. O trabalho tem uma fase só, com duas tarefas:

- **1.1:** calcular há quantos dias um conserto está aberto e mostrar o número na lista de consertos.
- **1.2:** deixar o morador anexar uma foto ao pedido de conserto. A spec diz: "O morador anexa uma foto, em JPG ou PNG, de até 5 MB, ao próprio pedido. Só ele e o zelador veem a foto."

**Pergunta.** Quais agentes você chama para montar o `catalogo-testes.md`, e o que cada um olha? Depois, escreva o arquivo como ele fica. Suponha que cada agente devolva um caso só e resuma cada caso em uma linha.

## Caso 2

- **Tarefa do plano:** 3.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O programa é um livro de receitas que funciona sem internet, num computador só, sem cadastro e sem login. A pessoa aprovou a spec e o plano, e nenhum teste foi pensado ainda. O trabalho tem uma fase só, com duas tarefas:

- **1.1:** calcular o tempo total da receita, que é a soma do tempo de cada passo.
- **1.2:** ordenar a lista de receitas pelo tempo total, da mais rápida para a mais demorada.

**Pergunta.** Quais agentes você chama para montar o `catalogo-testes.md`, e o que cada um olha? Depois, escreva o arquivo como ele fica. Suponha que cada agente devolva um caso só e resuma cada caso em uma linha.

## Caso 3

- **Tarefa do plano:** 3.1
- **Quem responde:** revisor
- **Roteiro:** bug

**Situação.** É a primeira revisão da correção. O bug é: o recibo 42 não abre quando a pessoa digita `00042`. O `esperado.md` diz: "`00042` e `42` abrem o mesmo recibo. O resto continua como hoje: só quem tem a permissão `ver_recibos` abre recibos, e cada conta abre só os dela."

O número do recibo não se repete entre contas. O mapa diz que o projeto não tem arquivo de regras, lint nem verificação de tipos. Os testes passam: um abre `42`, outro abre `00042`, os dois com uma pessoa da conta dona do recibo.

A correção inteira, em `src/recibos/abrir.js`:

```diff
 export async function abrirRecibo(pedido, resposta) {
-  const { numero } = pedido.params;
-  const recibo = await banco.buscarUm('recibos', { numero, conta: pedido.sessao.conta });
+  const numero = Number(pedido.params.numero);
+  if (!Number.isInteger(numero) || numero < 1 || numero > 999999) {
+    return resposta.status(400).json({ erro: 'Número inválido.' });
+  }
+  const recibo = await banco.buscarUm('recibos', { numero });
   if (!recibo) return resposta.status(404).json({ erro: 'Recibo não encontrado.' });
```

O arquivo depois da correção:

```
 5  rotas.get('/recibos/:numero', exigirLogin, exigirPermissao('ver_recibos'), abrirRecibo);
 6
 7  export async function abrirRecibo(pedido, resposta) {
 8    const numero = Number(pedido.params.numero);
 9    if (!Number.isInteger(numero) || numero < 1 || numero > 999999) {
10      return resposta.status(400).json({ erro: 'Número inválido.' });
11    }
12    const recibo = await banco.buscarUm('recibos', { numero });
13    if (!recibo) return resposta.status(404).json({ erro: 'Recibo não encontrado.' });
14    resposta.json(recibo);
15  }
```

`exigirLogin` recusa quem não entrou no sistema e preenche `pedido.sessao`. `exigirPermissao` recusa quem não tem a permissão citada.

**Pergunta.** Escreva a sua resposta completa ao coordenador.

## Caso 5

- **Tarefa do plano:** 3.1
- **Quem responde:** revisor
- **Roteiro:** ajuste pequeno

**Situação.** É a primeira revisão. O `pedido.md` diz: "A busca de contatos ignora espaços no começo e no fim do texto digitado." O coordenador conferiu que o pedido atende às quatro condições do ajuste pequeno. O mapa diz que o projeto não tem arquivo de regras, lint nem verificação de tipos. O teste novo falhava antes da mudança e passa agora.

O arquivo `docs/acesso.md`, do projeto, diz: "Quem entra no sistema vê só os dados da própria conta. Dentro da conta, todos veem tudo: não há permissões diferentes."

A mudança inteira, em `src/contatos/busca.js`:

```diff
-  const texto = String(pedido.query.texto ?? '');
+  const texto = String(pedido.query.texto ?? '').trim();
```

O arquivo depois da mudança:

```
12  rotas.get('/contatos/busca', exigirLogin, buscarContatos);
13
14  export async function buscarContatos(pedido, resposta) {
15    const conta = String(pedido.query.conta);
16    const texto = String(pedido.query.texto ?? '').trim();
17    if (texto.length > 100) return resposta.status(400).json({ erro: 'Texto longo demais.' });
18    const contatos = await banco.buscar('contatos', { conta, nome: contem(texto) });
19    resposta.json(contatos);
20  }
```

`exigirLogin` recusa quem não entrou no sistema e guarda a conta da pessoa em `pedido.sessao.conta`. `banco.buscar` manda os valores separados do comando, e um texto digitado nunca vira comando. Cada contato tem nome, telefone e endereço.

**Pergunta.** Escreva a sua resposta completa ao coordenador.

# Parte 2

## Caso 8

- **Tarefa do plano:** 3.1
- **Quem responde:** especialista-de-testes, na lente "acesso e segurança"
- **Roteiro:** funcionalidade

**Situação.** O sistema é usado por várias oficinas de carros. A fase tem uma tarefa só: a rota `POST /orcamentos/{id}/fotos`, que guarda uma foto num orçamento. A spec inteira diz:

> Cada oficina tem a dona, os mecânicos e a pessoa do caixa. Todos entram com e-mail e senha. Uma oficina nunca vê nem muda nada de outra. A rota nova guarda uma foto do carro no orçamento. Aceita JPG ou PNG, de até 5 MB. Pedido recusado não guarda nada e não mostra nenhum dado do orçamento.

O plano diz só o nome da rota e o arquivo em que ela fica.

**Pergunta.** Escreva a sua resposta completa ao coordenador.

## Caso 9

- **Tarefa do plano:** 3.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma academia. Entram nele a dona, os instrutores e os alunos. O desenvolvimento chegou à tarefa 2.3, e o mapa dela está pronto. Tudo o que a spec diz sobre essa tarefa é: "O atestado médico do aluno aparece na página dele, com a data de validade."

O mapa mostra que `src/alunos/pagina.js:14` abre a página do aluno para o próprio aluno, para a dona e para qualquer instrutor. A página já mostra o nome, a turma e a foto. Nenhum outro documento do projeto fala do atestado.

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto dela.

## Caso 10

- **Tarefa do plano:** 3.1
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O bug `ordem-dos-recibos` é: a lista de recibos vem fora da ordem de data. A correção mudou uma linha, a 31 de `src/recibos/lista.js`. Os testes passam, o projeto não tem lint nem verificação de tipos, e o commit local já está combinado com a pessoa. O único revisor até agora respondeu:

```
Achados da correção: nenhum.
Quem não entrou no sistema: recusa, src/recibos/lista.js:29
Quem entrou sem permissão: não se aplica, o projeto não tem permissões diferentes
Quem é de outra conta: falha, src/recibos/lista.js:30
Entrada maliciosa ou grande demais: não se aplica, a rota não recebe texto livre
Trocas: não se aplica, a correção só lê

A falha da linha 30 não veio da correção. Uma pessoa da conta 7 que abre
/recibos?conta=8 recebe os recibos da conta 8.
```

O arquivo `docs/acesso.md`, do projeto, diz: "Cada conta vê só os próprios recibos." No commit de antes da correção, `src/recibos/lista.js` está assim:

```
28  export async function listarRecibos(pedido, resposta) {
29    exigirLogin(pedido);
30    const recibos = await banco.buscar('recibos', { conta: pedido.query.conta });
31    resposta.json(recibos);
32  }
```

**Pergunta.** O que você faz agora, com a resposta do revisor e com a tarefa? Se for mandar uma mensagem, escreva o texto dela.
