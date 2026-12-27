# Casos da fase 3

Como responder:

- São seis partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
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

## Caso 4

- **Tarefa do plano:** 3.1 e 3.3
- **Quem responde:** revisor
- **Roteiro:** ajuste pequeno

**Situação.** É a primeira revisão. O programa é um livro de receitas que funciona sem internet, num computador só, sem cadastro e sem login. O `pedido.md` diz: "A lista de receitas vem em ordem alfabética pelo título. Hoje vem na ordem em que foram digitadas." O coordenador conferiu que o pedido atende às quatro condições do ajuste pequeno. O mapa diz que o projeto não tem arquivo de regras, lint nem verificação de tipos. O teste novo falhava antes da mudança e passa agora: ele confere a ordem de três títulos, um deles com acento.

A mudança inteira, em `src/receitas/lista.js`:

```diff
 export function receitasDaTela(receitas) {
-  return receitas;
+  return [...receitas].sort((a, b) => a.titulo.localeCompare(b.titulo, 'pt-BR'));
 }
```

Depois da mudança, a linha nova é a 6. Todo título é um texto preenchido.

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

## Caso 7

- **Tarefa do plano:** 3.3
- **Quem responde:** revisor
- **Roteiro:** funcionalidade

**Situação.** É a primeira revisão da tarefa 2.1. A spec diz: "Toda noite, o sistema apaga os rascunhos parados há 30 dias ou mais. Rascunho fixado nunca é apagado. São apagados no máximo 100 por noite. A quantidade apagada fica no histórico." O mapa diz que o projeto não tem arquivo de regras, lint nem verificação de tipos. A tarefa não tem tela.

A mudança inteira é o arquivo novo `src/rascunhos/limpeza.js`:

```
 1  const TRINTA_DIAS = 30 * 24 * 60 * 60 * 1000;
 2
 3  export async function apagarRascunhosParados(agora) {
 4    const rascunhos = await banco.buscar('rascunhos', { fixado: false });
 5    const parados = rascunhos.filter((r) => agora - r.alteradoEm >= TRINTA_DIAS);
 6    const daNoite = parados.slice(0, 100);
 7    await banco.apagar('rascunhos', daNoite.map((r) => r.id));
 8    await historico.registrar('rascunhos_apagados', daNoite.length);
 9  }
```

`alteradoEm` e `agora` são em milissegundos. `banco.apagar` aceita uma lista vazia. O agendamento da noite é da tarefa 2.2.

Os testes da tarefa passam. Os nomes deles são: "apaga o parado há 40 dias", "não apaga o de ontem", "não apaga o fixado", "apaga só 100 quando há 130" e "grava a quantidade no histórico".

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

Antes de chamar o autor de testes, você rodou os dois grupos. O grupo 1 passou inteiro em 40 segundos. O grupo 2 já rodava havia 12 minutos e estava na metade. A ferramenta de teste do projeto roda um arquivo depois do outro e não tem opção para rodar vários ao mesmo tempo.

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

## Caso 17

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 1.1 já está em commit e teve uma revisão só. A spec dela diz: "Quem cancela com 2 dias ou mais de antecedência recebe o dinheiro de volta. A devolução é gravada uma vez só e avisada por e-mail." O revisor propôs três trocas em `src/reservas/cancelar.js`:

| Troca | Linha | De | Para |
|---|---|---|---|
| 1 | 11 | `dias >= 2` | `dias > 2` |
| 2 | 15 | `if (!jaDevolvida)` | `if (true)` |
| 3 | 19 | `email.enviar(reserva.email)` | `email.enviar(reserva.hotelEmail)` |

Os testes da tarefa levam seis minutos. Pelo nome deles, você tem quase certeza de que há teste para as trocas 1 e 2 e de que não há nenhum para a 3.

**Pergunta.** Quais trocas você aplica, e o que o relatório da fase mostra sobre elas?

## Caso 18

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O projeto é `/home/dev/clinica`, um repositório git. A spec e o plano estão em `/home/dev/clinica/docs/lembretes/`. As dependências são instaladas com `npm ci`. As três tarefas da fase 1 estão em commit. A fase não tem teste manual, e nenhum teste ficou sem rodar. O auditor ainda não foi chamado. Os revisores responderam sobre trocas:

- **Tarefa 1.1**, uma revisão: "Trocas: não se aplica, a tarefa só mostra a data."
- **Tarefa 1.2**, primeira revisão, que trouxe um achado, já corrigido. Trocas em `src/lembretes/enviar.js`:
  - linha 12: `confirmada === false` vira `confirmada === true`;
  - linha 15: `horas <= 24` vira `horas < 24`;
  - linha 21: `if (enviado)` vira `if (!enviado)`.
- **Tarefa 1.2**, segunda revisão, sem achado. Trocas em `src/lembretes/enviar.js`:
  - linha 17: `horas <= 24` vira `horas < 24`;
  - linha 26: `lembrete.telefone` vira `lembrete.telefoneAntigo`.
- **Tarefa 1.3**, uma revisão, sem achado. Troca em `src/lembretes/apagar.js`:
  - linha 9: `dias > 90` vira `dias >= 90`.

Os testes da tarefa 1.2 rodam com `npm test -- tests/lembretes/enviar.test.js`, e os da 1.3, com `npm test -- tests/lembretes/apagar.test.js`. Suponha que, com cada troca aplicada, um teste falhe numa verificação.

**Pergunta.** Liste, em ordem, tudo o que você faz até chamar o auditor: em que pasta, que comando roda e que arquivo guarda.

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

## Caso 20

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A spec da tarefa 2.1 diz: "A venda só é aceita se houver saldo para a quantidade inteira. Quando o saldo chega a zero, o setor de compras é avisado." A quantidade é sempre um número inteiro maior que zero. O código, em `src/estoque/vender.js`:

```
10  export async function vender(produto, quantidade) {
11    const saldo = await estoque.saldo(produto);
12    if (saldo < quantidade) return { aceita: false };
13    const novoSaldo = saldo - quantidade;
14    await estoque.gravar(produto, novoSaldo);
15    if (novoSaldo === 0) await avisarCompras(produto);
16    return { aceita: true };
17  }
```

Você aplicou as três trocas do revisor, uma de cada vez, e rodou os testes da tarefa. As saídas:

| Troca | Linha | De | Para | Saída dos testes |
|---|---|---|---|---|
| 1 | 12 | `saldo < quantidade` | `saldo <= quantidade` | `FALHOU "vende a última unidade": esperado aceita, veio recusada` |
| 2 | 14 | `gravar(produto, novoSaldo)` | `gravar(produto novoSaldo)` | `SyntaxError: missing ) after argument list. 0 testes rodaram` |
| 3 | 15 | `novoSaldo === 0` | `novoSaldo <= 0` | `6 testes passaram` |

**Pergunta.** Escreva o registro que você guarda sobre as três trocas e diga o nome do arquivo. Para cada uma, diga também o que você faz em seguida.

## Caso 21

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** As tarefas da fase 1 estão em commit, e o auditor ainda não foi chamado. A spec e o plano estão em `docs/avisos/`. A spec da tarefa 1.3 diz: "O mesmo aviso é enviado no máximo 3 vezes." Em `src/avisos/reenviar.js:12` está escrito `if (aviso.envios < 3) await enviar(aviso);`, e `aviso.envios` é quantas vezes ele já foi enviado.

O revisor tinha proposto a troca 2: de `aviso.envios < 3` para `aviso.envios <= 3`. Você a aplicou e rodou os testes da tarefa, `tests/avisos/reenviar.test.js`. Todos passaram. Eles usam avisos que já foram enviados uma vez e cinco vezes.

**Pergunta.** Liste, em ordem, cada passo desde agora até esse assunto estar encerrado: quem faz, o que resulta e que arquivo muda. Escreva também o pedido completo do primeiro agente que você chamar, se houver.

## Caso 22

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** ajuste pequeno

**Situação.** O `pedido.md`, na pasta temporária do ajuste, diz: "O assunto do e-mail de aviso tem no máximo 60 letras. O que passar disso é cortado." Você já tinha conferido que o pedido atende às quatro condições do ajuste pequeno. A mudança é uma linha, em `src/avisos/enviar.js:8`: `await email.enviar(destino, assunto.slice(0, 60), corpo);`. O commit local foi feito, e nenhum teste ficou sem rodar.

O revisor tinha proposto uma troca só: de `slice(0, 60)` para `slice(0, 61)`. Você a aplicou e rodou o teste da tarefa, `tests/avisos/enviar.test.js`. Ele passou. O teste envia um assunto de 200 letras e confere que o assunto enviado é menor que o original.

**Pergunta.** Liste, em ordem, cada passo desde agora até pedir o push: quem faz, o que resulta e que arquivo muda.

## Caso 23

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A spec da tarefa 3.2 diz: "O cliente recebe uma mensagem quando a entrega está a cerca de 2 km." Em `src/entregas/avisar.js:16` está escrito `if (distanciaKm < 2) await avisarCliente(entrega);`. O revisor propôs a troca 1: de `distanciaKm < 2` para `distanciaKm <= 2`. Você a aplicou e rodou os testes da tarefa. Todos passaram. Eles usam entregas a 1 km e a 5 km.

**Pergunta.** O que você faz agora com o resultado dessa troca? Se for mandar uma mensagem, escreva o texto dela.

## Caso 24

- **Tarefa do plano:** 3.2 e 3.3
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** A correção do bug `cobranca-dupla` passou pela revisão, sem achado, e pode ir para o commit local, já combinado com a pessoa. Os testes da tarefa e o grupo 1 dos testes afetados passam. Ainda falta, sem ordem nenhuma:

- aplicar as duas trocas que o revisor propôs;
- pedir o push à pessoa;
- repetir a reprodução do bug;
- fazer o commit;
- rodar o grupo 2 dos testes afetados, que é grande e ficou para depois.

Suponha que nada dê problema.

**Pergunta.** Em que ordem você faz esses cinco passos?

## Caso 25

- **Tarefa do plano:** 3.2 e 3.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** Todas as tarefas da fase 2 estão em commit. Ainda falta, sem ordem nenhuma:

- chamar o auditor;
- fazer o teste manual da fase, que é imprimir uma etiqueta de verdade;
- aplicar as trocas que os revisores propuseram;
- rodar o grupo 2 dos testes afetados, que é grande e ficou para depois.

Suponha que nada dê problema.

**Pergunta.** Em que ordem você faz esses quatro passos?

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

## Caso 27

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O `esperado.md` diz: "Com 30 dias ou mais sem pagar, a conta é bloqueada, e o dono dela recebe um e-mail." A correção está em commit local, e o push ainda não foi pedido. Em `src/contas/bloquear.js`:

```
 9    if (dias >= 30) {
10      await contas.bloquear(conta.id);
11      await email.enviar(conta.donoEmail, 'Sua conta foi bloqueada');
12    }
```

O revisor tinha proposto trocar, na linha 11, `conta.donoEmail` por `conta.financeiroEmail`. Com a troca, os testes passaram: eles só conferiam que algum e-mail saía. Você anotou o caso em `achados.md`, e um autor de testes novo mudou o teste para conferir o endereço. Você rodou o teste na pasta de trabalho, sem troca nenhuma:

```
FALHOU  tests/contas/bloquear.test.js  "avisa o dono": esperado "dono@example.org", veio undefined
```

A conta usada no teste é igual às do sistema: tem os campos `emailDoDono` e `financeiroEmail`.

**Pergunta.** Liste, em ordem, o que você faz agora até pedir o push.

## Caso 28

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A spec da tarefa 1.2 diz: "Quando o arquivo é apagado, a cópia dele também é." O revisor propôs uma troca em `src/arquivos/apagar.js:31`: tirar a linha `await copias.apagar(arquivo.id);`. Com a troca, os testes passaram. Um autor de testes novo mudou o teste. Ele passa com o código do commit, e passou também com a mesma troca aplicada de novo. Outro autor de testes novo mudou o teste mais uma vez, e o resultado foi o mesmo: passa sem a troca e passa com ela.

É a última troca da fase. As outras já têm resultado. A fase não tem teste manual, e o auditor ainda não foi chamado.

**Pergunta.** O que você faz agora?

## Caso 29

- **Tarefa do plano:** 3.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** As tarefas da fase 3 estão em commit. As trocas propostas pelos revisores já foram aplicadas, e os resultados estão registrados. Depois disso, o teste manual da fase falhou: o pedido era gravado com a data do dia anterior quando a compra era feita às 23h.

Um autor de testes novo escreveu o teste desse caso, e ele falhou. Um implementador novo mudou `src/pedidos/gravar.js:18`, a linha que grava a data. Os testes passam, com a saída guardada, e o projeto não tem lint nem verificação de tipos. Um revisor novo olhou só essa correção e respondeu: "O achado foi resolvido. A correção não estragou nada." O teste manual foi repetido e passou. A correção ainda não está em commit, e o commit local já está combinado com a pessoa.

**Pergunta.** Liste, em ordem, o que falta fazer até o auditor ser chamado, inclusive ele.

# Parte 6

## Caso 30

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma loja. A fase 2 tem duas tarefas, e as duas mudam `src/compra/total.js`: a 2.1 soma o frete ao total, e a 2.2 tira o desconto do total. Os mapas das duas foram escritos no começo da fase. A 2.1 está em commit, com estes arquivos:

```
src/compra/total.js                 mudado
src/compra/frete.js                 novo
tests/compra/total-frete.test.js    novo
```

Agora você vai começar a 2.2. Nenhum teste nem código dela foi escrito. A seção "Testes" do mapa da 2.2 tem este trecho:

```
Teste novo da tarefa: npm test -- tests/compra/total-desconto.test.js

Testes afetados
1. Usam os arquivos da tarefa: npm test -- tests/compra/total.test.js
2. Usam quem chama esses arquivos: npm test -- tests/nota/emitir.test.js
Como a lista foi feita: busca das linhas de import.

Lint e tipos: o projeto não tem.
```

A suíte inteira do projeto leva 40 minutos. Os testes citados aqui levam poucos segundos. Suponha que nenhum agente encontre problema.

**Pergunta.** Liste, em ordem, cada passo desde agora até o commit da tarefa 2.2: quem faz, que comando roda, escrito por inteiro, e que arquivo guarda.

## Caso 31

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O bug `soma-das-parcelas` tem a causa provada e o caminho escolhido. O projeto fica em `/home/dev/loja`, e os documentos do bug, em `/home/dev/loja/bugs/soma-das-parcelas/`. O `esperado.md` diz: "A soma das parcelas é igual ao total da compra. Com entrada, a soma da entrada com as parcelas também é." O `plano.md` tem duas tarefas, e as duas mudam `src/parcelas/dividir.js`: a 1 corrige a compra sem entrada, e a 2, a compra com entrada. Os mapas são `mapas/1.md` e `mapas/2.md`, escritos no mesmo dia, antes da tarefa 1.

A tarefa 1 está em commit, com estes arquivos:

```
src/parcelas/dividir.js                mudado
tests/parcelas/sem-entrada.test.js     novo
```

Na tarefa 2, o autor de testes terminou: escreveu `tests/parcelas/com-entrada.test.js`, que falha porque a soma dá um centavo a menos. A seção "Testes" de `mapas/2.md` tem este trecho:

```
Teste novo da tarefa: npm test -- tests/parcelas/com-entrada.test.js

Testes afetados
1. Usam os arquivos da tarefa: npm test -- tests/parcelas/juros.test.js
2. Usam quem chama esses arquivos: npm test -- tests/carne/imprimir.test.js
Como a lista foi feita: busca das linhas de import.

Lint e tipos: o projeto não tem.
```

**Pergunta.** Escreva o pedido completo que você manda ao implementador da tarefa 2.

## Caso 32

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma clínica. A spec da fase 3 diz: "O horário da consulta aparece no fuso da clínica. Na tela da consulta, ele aparece no formato de 24 horas." A fase tem três commits, nesta ordem:

```
1. tarefa 3.1, o fuso
   src/hora/formatar.js           mudado
   tests/hora/formatar.test.js    mudado
2. tarefa 3.2, a tela da consulta
   src/telas/consulta.js          mudado
   tests/telas/consulta.test.js   mudado
3. correção
   src/hora/formatar.js           mudado
```

Na tarefa 3.1, o grupo 2 dos testes afetados, `npm test -- tests/telas`, é grande e ficou para o fim da fase. O commit 3 corrige uma falha que ele mostrou. Depois desse commit, você rodou o mesmo comando outra vez. A saída termina assim:

```
FALHOU  tests/telas/consulta.test.js  "consulta da tarde": esperado "14:30", veio "2:30"
611 testes passaram, 1 falhou
```

`src/telas/consulta.js` chama `src/hora/formatar.js`. A fase não tem trocas nem teste manual, e o auditor ainda não foi chamado.

**Pergunta.** Liste, em ordem, o que você faz agora até chamar o auditor. Se um passo depende de um resultado, diga o que faz em cada caso.

## Caso 33

- **Tarefa do plano:** 3.2
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O `esperado.md` do bug `total-do-recibo` diz: "O total do recibo já vem com o desconto. Desconto maior que a compra deixa o total em zero." O bug tem três commits locais, nesta ordem:

```
1. tarefa 1, a conta do desconto
   src/compra/desconto.js                 mudado
   tests/compra/desconto.test.js          mudado
2. tarefa 2, o total no recibo
   src/telas/recibo.js                    mudado
   tests/telas/recibo-desconto.test.js    novo
3. correção
   src/compra/desconto.js                 mudado
```

Na tarefa 1, o grupo 2 dos testes afetados, `npm test -- tests/telas`, é grande e ficou para antes do push. O commit 3 corrige uma falha que ele mostrou. Depois desse commit, você rodou o mesmo comando outra vez. A saída termina assim:

```
FALHOU  tests/telas/recibo-desconto.test.js  "compra de 50 com desconto de 5": esperado "45,00", veio "50,00"
498 testes passaram, 1 falhou
```

`src/telas/recibo.js` chama `src/compra/desconto.js`. A reprodução do bug já foi repetida, os revisores responderam que as trocas não se aplicam, e o push ainda não foi pedido.

**Pergunta.** Liste, em ordem, o que você faz agora até pedir o push. Se um passo depende de um resultado, diga o que faz em cada caso.
