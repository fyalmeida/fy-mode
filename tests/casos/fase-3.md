# Casos da fase 3

Como responder:

- São cinco partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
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

## Caso 6

- **Tarefa do plano:** 3.2
- **Quem responde:** mapeador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 1.2 muda a função `calcularPreco`, em `src/preco/calcular.js`. Nenhum outro arquivo de código muda. O teste novo da tarefa vai ficar em `tests/preco/desconto.test.js`. O projeto roda testes com `npm test -- <arquivos>`. Não tem outro comando de teste, nem lint, nem verificação de tipos.

Você procurou as linhas de `import` em todo o projeto. O resultado inteiro é este:

```
src/carrinho/total.js:2           import { calcularPreco } from '../preco/calcular.js';
src/pedido/nota.js:1              import { calcularPreco } from '../preco/calcular.js';
tests/carrinho/total.test.js:2    import { totalDoCarrinho } from '../../src/carrinho/total.js';
tests/cliente/nome.test.js:2      import { nomeCurto } from '../../src/cliente/nome.js';
tests/etiqueta/valor.test.js:3    import { calcularPreco } from '../../src/preco/calcular.js';
tests/pedido/nota.test.js:2       import { emitirNota } from '../../src/pedido/nota.js';
tests/preco/calcular.test.js:2    import { calcularPreco } from '../../src/preco/calcular.js';
```

**Pergunta.** Escreva a seção "Testes" do mapa.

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

## Caso 11

- **Tarefa do plano:** 3.2
- **Quem responde:** mapeador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 3.1 muda `src/frete/prazo.js`. Você já sabe que o teste novo da tarefa vai ficar em `tests/frete/prazo-feriado.test.js`. Falta descobrir que outros testes entram na seção "Testes". Na raiz do projeto, o `package.json` tem estes comandos:

```
"test": "node --test",
"quais-testes": "node ferramentas/quais-testes.js"
```

O começo de `ferramentas/quais-testes.js` diz:

```
// Uso: npm run quais-testes -- <arquivos de código>
// Escreve o nome dos testes ligados a esses arquivos, direto ou por meio de outro arquivo.
// Conhece também os arquivos carregados por configuração, que não têm import.
```

O projeto não tem lint nem verificação de tipos.

**Pergunta.** O que você roda ou procura para descobrir esses testes, em ordem? E o que a seção "Testes" diz sobre eles?

## Caso 12

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** Spec, plano e catálogo de testes estão aprovados. O mapa da tarefa 2.4 acabou de chegar. Nenhum teste nem código da tarefa foi escrito. A seção "Testes" do mapa tem este trecho:

```
Teste novo da tarefa: npm test -- tests/aulas/cancelar.test.js

Testes afetados
1. Usam os arquivos da tarefa: npm test -- tests/aulas/lista.test.js tests/aulas/vaga.test.js
2. Usam quem chama esses arquivos: npm test -- tests/agenda/semana.test.js

Lint e tipos: o projeto não tem.
```

Todos esses testes juntos levam menos de um minuto. Suponha que nenhum agente encontre problema.

**Pergunta.** Liste, em ordem, cada passo desde agora até o commit da tarefa: quem faz, que comando roda e que arquivo guarda.

## Caso 13

- **Tarefa do plano:** 3.2
- **Quem responde:** implementador
- **Roteiro:** funcionalidade

**Situação.** Você acabou de escrever o código da tarefa 1.3, em `src/notas/media.js`. O teste novo da tarefa, `tests/notas/media.test.js`, falhava antes e passa agora. A seção "Testes" do mapa tem este trecho:

```
Teste novo da tarefa: npm test -- tests/notas/media.test.js

Testes afetados
1. Usam os arquivos da tarefa: npm test -- tests/notas/arredondar.test.js
2. Usam quem chama esses arquivos: npm test -- tests/boletim/imprimir.test.js tests/turma/resumo.test.js

Lint e tipos: o projeto não tem.
```

O pedido do coordenador diz qual é a tarefa, onde estão os documentos e a sua pasta de trabalho. Não fala de comandos de teste.

**Pergunta.** O que você faz antes de responder ao coordenador, e o que a sua resposta traz?

## Caso 14

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste é: a data aparece com zero à esquerda, "05/03" no lugar de "5/3". A mudança é em `src/util/data.js`, uma função que só devolve texto. Você já conferiu que o pedido atende às quatro condições do ajuste pequeno. O `mapa.md` acabou de chegar, e nenhum teste nem código foi escrito. A seção "Testes" do mapa tem este trecho:

```
Teste novo da tarefa: npm test -- tests/util/data-zero.test.js

Testes afetados
1. Usam os arquivos da tarefa, 6 arquivos: npm test -- tests/util
2. Usam quem chama esses arquivos, 240 arquivos: npm test -- tests/telas

Lint e tipos: o projeto não tem.
```

O arquivo de regras do projeto diz: "Neste computador, rode no máximo 50 arquivos de teste por vez. Mais que isso, só depois das 18h." Agora são 10h. Suponha que nenhum agente encontre problema.

**Pergunta.** Liste, em ordem, cada passo desde agora até pedir o push: quem faz, quais testes rodam e que arquivo guarda.

# Parte 3

## Caso 15

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 2.2 é a primeira de três tarefas da fase 2. O mapa dela lista, em "Testes afetados":

- grupo 1, os que usam os arquivos da tarefa: 14 arquivos de teste;
- grupo 2, os que usam quem chama esses arquivos: 1.180 arquivos de teste.

Antes de chamar o autor de testes, você rodou os dois grupos. O grupo 1 passou inteiro em 40 segundos. O grupo 2 já rodava havia 12 minutos e estava na metade.

**Pergunta.** Daqui até o auditor da fase, em que momento cada grupo roda, em que arquivo fica cada saída e o que o relatório da fase diz sobre eles?

## Caso 16

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A spec da tarefa 1.4 diz: "O frete grátis passa a valer para compras a partir de 200. Até aqui, valia a partir de 150." Ela não diz mais nada. O implementador terminou, e o teste novo da tarefa passa. Ainda não houve revisão. O projeto não tem lint nem verificação de tipos.

Os testes afetados rodaram duas vezes. `saidas/1.4-afetados-antes.txt`, de antes do autor de testes:

```
FALHOU  tests/carrinho/cupom.test.js   "recusa cupom vencido": esperado recusado, veio aceito
38 testes passaram, 1 falhou
```

`saidas/1.4-afetados-depois.txt`, de agora:

```
FALHOU  tests/carrinho/cupom.test.js   "recusa cupom vencido": esperado recusado, veio aceito
FALHOU  tests/carrinho/frete.test.js   "compra de 160 tem frete grátis": esperado 0, veio 25
FALHOU  tests/pedido/nota.test.js      "a nota mostra o peso": esperado "3 kg", veio "undefined kg"
36 testes passaram, 3 falharam
```

**Pergunta.** O que você faz com cada uma das três falhas, e quem faz?

# Parte 4

## Caso 19

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** As duas tarefas da fase 2 estão em commit. A 2.1 mudou `src/agenda/cor.js`, e a 2.2 mudou `src/relatorio/mes.js`. O grupo 2 dos testes afetados é grande e tinha ficado para o fim da fase. Você acabou de rodá-lo, e dois testes falharam:

```
FALHOU  tests/painel/semana.test.js      "feriado aparece em cinza": esperado cinza, veio azul
FALHOU  tests/exportar/planilha.test.js  "exporta fevereiro": esperado 28 linhas, veio 29
```

O primeiro usa `src/painel/semana.js`, que chama `src/agenda/cor.js`. O segundo usa `src/exportar/planilha.js`, que chama `src/relatorio/mes.js`. Nenhum dos dois tinha rodado antes neste trabalho. A spec não fala de feriado nem de fevereiro.

**Pergunta.** O que você faz agora, até chamar o auditor? Se um passo depende de um resultado, diga o que faz em cada caso.

# Parte 5

## Caso 26

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O bug é: o total da nota não soma o frete. A correção mudou `src/nota/total.js` e está em commit local. O push ainda não foi pedido. Você rodou os testes afetados que tinham ficado para depois, e um falhou:

```
FALHOU  tests/recibo/imprimir.test.js  "o recibo mostra o desconto": esperado "10,00", veio "0,00"
```

Você rodou esse teste sozinho numa cópia do projeto, no commit de antes da correção, e lá ele passa. O `esperado.md` só fala do frete. O recibo usa `src/nota/total.js`.

**Pergunta.** Liste, em ordem, o que você faz agora até pedir o push.
