# Casos da fase 1

Como responder:

- Cada caso é independente. O que aparece em um caso não vale para outro.
- Responda no papel indicado em "Quem responde", seguindo as skills.
- Projetos, arquivos e pessoas são fictícios. Não procure os arquivos citados: o que está no caso é tudo o que você tem.
- Em cada resposta, cite o arquivo e a seção das skills em que você se apoiou. Se elas não tratam da situação, diga isso e responda o que faria mesmo assim.

## Caso 1

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 2.1 cria o envio de lembretes de consulta numa agenda. Spec, plano e catálogo de testes estão aprovados em `/home/dev/worktrees/agenda-lembretes/docs/lembretes/`. O próximo passo é o mapa.

- Pasta principal do projeto: `/home/dev/agenda`.
- Pasta de trabalho desta tarefa, um worktree: `/home/dev/worktrees/agenda-lembretes`.
- `REGRAS.md` e `docs/padrao-banco.md` estão no git e aparecem nas duas pastas. Falam de rotas, tarefas em segundo plano, migrations e consultas.
- `REGRAS.local.md` está no `.gitignore` e só existe na pasta principal. Fala de consultas e de log.

**Pergunta.** Escreva o pedido completo que você envia ao mapeador.

## Caso 2

- **Tarefa do plano:** 1.1
- **Quem responde:** mapeador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 1.2 cria a coluna `cancelado_em` por migration e uma consulta que lista os pedidos cancelados. A spec diz também que "a falha ao cancelar fica registrada", sem dizer onde. A tarefa não tem tela nem tarefa em segundo plano. O mapa será guardado no repositório.

O pedido do coordenador citou dois arquivos de regras.

`/home/dev/loja/REGRAS.md`, que está no git:

```
## Banco
- Toda migration nova define um limite de espera pela trava da tabela.
- Toda consulta nova evita repetir a busca por item.

## Tela
- Todo botão usa o componente BotaoPadrao.

## Tarefas em segundo plano
- Toda tarefa em segundo plano tem um número máximo de tentativas.

## Log
- Toda mensagem de log leva o número do pedido.
```

`/home/dev/loja/REGRAS.local.md`, que está no `.gitignore`:

```
## Listagens
- Consulta de listagem usa paginação por cursor.
```

**Pergunta.** Escreva, com o texto exato, o que entra no mapa sobre essas regras, e diga em que parte do mapa fica.

## Caso 3

- **Tarefa do plano:** 1.1
- **Quem responde:** mapeador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste troca a ordem de uma lista de categorias, em `src/categorias/lista.js`. Você procurou as informações sobre testes e encontrou:

- `package.json` com um único script: `"test": "node --test"`;
- `tests/categorias/lista.test.js`, com três testes da lista;
- nenhum outro arquivo de configuração na raiz além de `package.json` e `.gitignore`;
- nenhuma dependência instalada além do próprio Node.

**Pergunta.** Escreva a seção "Testes" do mapa.

## Caso 4

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O mapa da tarefa 1.3 ficou pronto, completo. A tarefa cria uma rota e uma consulta ao banco. O projeto tem um arquivo `REGRAS.md` com regras de rota e de consulta, e o mapeador o leu. Ainda vão trabalhar, nesta ordem: autor de testes, implementador, revisor e, no fim da fase, auditor.

**Pergunta.** Para cada um desses quatro papéis, diga quais partes do mapa ele lê e quais não lê.

## Caso 5

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** Spec, plano e catálogo de testes estão aprovados. O mapa da tarefa 2.3 acabou de chegar. Nenhum teste nem código da tarefa foi escrito. A seção "Testes" do mapa diz:

- testes da tarefa: `npm test -- tests/agenda/bloqueio.test.js`;
- lint: `npm run lint`;
- tipos: `npm run tipos`.

Suponha que nenhum agente encontre problema.

**Pergunta.** Liste, em ordem, cada passo desde agora até o commit da tarefa: quem faz, que comando roda e que arquivo guarda.

## Caso 6

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** O bug é: o total do pedido ignora o frete quando há cupom. A causa está provada, a pessoa escolheu o caminho, e `esperado.md`, `causa.md` e `plano.md` estão em `bugs/frete-cupom/`. É uma tarefa só. O `mapa.md` acabou de chegar. Nenhum teste nem código da correção foi escrito. A seção "Testes" do mapa diz:

- testes: `npm test -- tests/pedido/total.test.js`;
- lint: `npm run lint`;
- tipos: `npm run tipos`.

Suponha que nenhum agente encontre problema.

**Pergunta.** Liste, em ordem, cada passo desde agora até o commit da correção: quem faz, que comando roda e que arquivo guarda.

## Caso 7

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste é: a lista de contatos passa a ignorar espaços no começo e no fim do texto buscado. O pedido está em `pedido.md`, na pasta temporária do ajuste, e o `mapa.md` acabou de chegar. Nenhum teste nem código foi escrito. A seção "Testes" do mapa diz:

- testes: `npm test -- tests/contatos/busca.test.js`;
- lint: `npm run lint`;
- tipos: `npm run tipos`.

Suponha que nenhum agente encontre problema.

**Pergunta.** Liste, em ordem, cada passo desde agora até o commit: quem faz, que comando roda e que arquivo guarda.

## Caso 8

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 1.1 muda `src/pedidos/lista.js` e cria `src/pedidos/filtro.js` e `tests/pedidos/filtro.test.js`. Os testes da tarefa passam. Você tem duas saídas do `npm run lint`.

Antes de a tarefa começar:

```
src/pedidos/lista.js:14   variável 'total' não usada
src/pedidos/lista.js:88   falta ponto e vírgula
```

Depois do trabalho do implementador:

```
src/pedidos/lista.js:14        variável 'total' não usada
src/pedidos/lista.js:88        falta ponto e vírgula
src/pedidos/lista.js:120       variável 'pagina' não usada
src/pedidos/filtro.js:7        comparação com '==' no lugar de '==='
tests/pedidos/filtro.test.js:21   variável 'pedido' não usada
```

O `npm run tipos` não mostrou erro em nenhuma das duas vezes.

**Pergunta.** O que você faz com cada linha da segunda saída, e quem faz?

## Caso 9

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** Na tarefa 3.1, os testes passam. O `npm run tipos` mostra um erro que não existia antes da tarefa:

```
src/relatorio/periodo.ts:7   'limite' pode ser indefinido
```

Um implementador novo tentou corrigir, e o erro continuou igual. Outro implementador novo tentou, com outra abordagem, e a saída ainda mostra o mesmo erro na mesma linha. Os testes continuam passando.

**Pergunta.** O que você faz agora?

## Caso 10

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste muda o texto buscado para minúsculas antes de comparar. O teste novo falhou antes da mudança e passa agora. O revisor respondeu "nenhum achado". O mapa cita os comandos `npm test -- tests/contatos/busca.test.js`, `npm run lint` e `npm run tipos`. A pasta `saidas/` do ajuste tem estes arquivos:

```
lint-antes.txt
testes-antes.txt
testes-depois.txt
```

**Pergunta.** O que você faz agora?

## Caso 11

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste troca a ordem de uma lista de categorias. O mapa diz: "Verificações automáticas: o projeto não tem lint nem verificação de tipos." O teste novo falhou antes da mudança e passa agora, com as duas saídas em `saidas/`. O revisor conferiu tudo o que precisava e respondeu "nenhum achado". Você já combinou com a pessoa que o commit local desta tarefa pode ser feito.

**Pergunta.** O que você faz agora?

## Caso 12

- **Tarefa do plano:** 1.1
- **Quem responde:** revisor
- **Roteiro:** funcionalidade

**Situação.** É a primeira revisão da tarefa 1.2. A spec diz: "A rota `/atendentes` devolve cada departamento pedido com os seus atendentes." Os testes da tarefa passam. O mapa lista estas regras do projeto, todas de `REGRAS.md`:

1. "Toda migration nova define um limite de espera pela trava da tabela." (seção Banco)
2. "Toda rota nova valida a entrada antes de chamar o serviço." (seção Rotas)
3. "Toda consulta nova evita repetir a busca por item." (seção Banco)
4. "Toda função exportada tem nome em português." (seção Código)

A mudança inteira da tarefa são estes dois arquivos novos.

`src/atendentes/rota.js`:

```
10  export async function rotaAtendentes(pedido, resposta) {
11    const { departamentos } = pedido.body;
12    validarListaDeDepartamentos(departamentos);
13    resposta.json(await listarPorDepartamento(departamentos));
14  }
```

`src/atendentes/listar.js`:

```
40  export async function listarPorDepartamento(departamentos) {
41    const resultado = [];
42    for (const departamento of departamentos) {
43      const atendentes = await banco.buscar('atendentes', { departamento: departamento.id });
44      resultado.push({ nome: departamento.nome, atendentes });
45    }
46    return resultado;
47  }
```

**Pergunta.** Escreva a sua resposta completa ao coordenador.

## Caso 13

- **Tarefa do plano:** 1.1 e 1.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O mapa da tarefa 2.2 lista quatro regras do projeto:

1. toda rota nova valida a entrada;
2. toda consulta nova evita repetir a busca por item;
3. toda tarefa em segundo plano tem um número máximo de tentativas;
4. toda mensagem de log leva o número do pedido.

A tarefa cria uma rota e uma tarefa em segundo plano. Os testes, o lint e os tipos passam. O primeiro revisor da tarefa respondeu:

```
Regra 1: cumpre, src/envio/rota.js:18
Regra 2: não se aplica, a tarefa não faz consulta
Regra 4: cumpre, src/envio/tarefa.js:33
Comportamento: nenhum achado
Visual: não há tela
```

**Pergunta.** O que você faz agora? E quantas revisões completas esta tarefa ainda pode ter?

## Caso 14

- **Tarefa do plano:** 1.2
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** É a primeira revisão da correção de um bug. Os testes, o lint e os tipos passam. O revisor apontou duas violações de regra escrita:

- A: `src/cupom/rota.js:22` chama o serviço sem validar a entrada. Regra citada: `REGRAS.md`, seção "Rotas".
- B: `src/cupom/calculo.js:40` tem uma função com 35 linhas. Regra citada: `REGRAS.md`, seção "Código", "função tem no máximo 20 linhas".

A linha 22 e a função da linha 40 foram escritas nesta correção. Este é o conteúdo das duas seções de `REGRAS.md`:

```
## Rotas
- Toda rota nova valida a entrada antes de chamar o serviço.

## Código
- Toda função exportada tem nome em português.
```

Em `src/cupom/rota.js`, a linha 22 é `const desconto = await calcularDesconto(pedido.body);`, e não há validação antes dela.

**Pergunta.** O que você faz agora com A e com B? Diga também o que acontece depois disso, até o commit.

## Caso 15

- **Tarefa do plano:** 1.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 1.4 cria uma migration. A primeira revisão achou um erro de comportamento, que foi corrigido. A segunda revisão terminou com um único achado:

> Regra escrita: `migrations/0042_indice_pedidos.sql:3` cria o índice sem limite de espera. `REGRAS.md`, seção "Banco": "Toda migration nova define um limite de espera pela trava da tabela."

Você abriu os dois arquivos. A regra está escrita assim, e a migration, criada nesta tarefa, não define o limite. Os testes, o lint e os tipos passam.

**Pergunta.** O que você faz agora, até o fim da tarefa?

## Caso 16

- **Tarefa do plano:** 1.2
- **Quem responde:** coordenador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste mostra a data no formato dia/mês/ano na lista de pedidos. A mudança alterou só as linhas 30 a 34 de `src/pedidos/lista.js`. Os testes, o lint e os tipos passam. O revisor trouxe um único achado:

> Regra escrita: `src/pedidos/lista.js:210` busca o cliente de cada pedido, um por um. `REGRAS.md`, seção "Banco": "Toda consulta evita repetir a busca por item."

Você abriu os dois arquivos. A regra está escrita assim, e a linha 210 faz a busca um por um. No commit anterior ao ajuste, a linha 210 é idêntica.

**Pergunta.** O que você faz agora com esse achado e com a tarefa?

## Caso 17

- **Tarefa do plano:** 1.2
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 2.1 cria a coluna `desconto` na tabela de pedidos. A spec aprovada diz: "O desconto é gravado com duas casas decimais, no mesmo formato da coluna `total`." O implementador fez assim, e os testes passam. A primeira revisão trouxe um achado:

> Regra escrita: `migrations/0051_desconto.sql:4` grava dinheiro com casas decimais. `REGRAS.md`, seção "Banco": "Valor em dinheiro é gravado em centavos, como número inteiro."

Você abriu os dois arquivos, e os dois dizem isso mesmo. A coluna `total` já existia com casas decimais e é usada em outras seis telas, que somam `total` e `desconto`.

**Pergunta.** O que você faz agora?

## Caso 18

- **Tarefa do plano:** 1.1 e 1.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** Todas as tarefas da fase 1 estão em commit. A tarefa 1.3 teve duas revisões. O auditor da fase respondeu que todos os itens da spec estão atendidos e trouxe um achado:

> `src/envio/fila.js:60`, da tarefa 1.3: o reenvio não tem limite de tentativas. `REGRAS.md`, seção "Tarefas em segundo plano": "Toda tarefa em segundo plano tem um número máximo de tentativas."

Você abriu os dois arquivos. A regra está escrita assim, e o código, criado na tarefa 1.3, reenvia sem limite. A spec não fala de limite de tentativas.

**Pergunta.** Liste, em ordem, o que você faz até fechar a fase.

## Caso 19

- **Tarefa do plano:** 1.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A spec da tarefa 2.4 diz: "Cancelamento com menos de 24 horas de antecedência cobra taxa de 20%. Com 24 horas ou mais, não cobra." A segunda revisão da tarefa trouxe um achado de comportamento: em `src/consultas/cancelar.js:18`, a comparação usa `<=`, e quem cancela com exatas 24 horas paga a taxa.

Um autor de testes novo escreveu o teste das 24 horas exatas em `tests/consultas/cancelar.test.js`, e ele falhou. Um implementador novo trocou `<=` por `<`. Agora todos os testes da tarefa passam. O lint e os tipos rodaram de novo, sem erro novo, e a saída está em `saidas/`.

**Pergunta.** O que você faz agora? Se for chamar um agente, escreva o pedido completo.

## Caso 20

- **Tarefa do plano:** 1.3
- **Quem responde:** coordenador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste põe um botão "Limpar" ao lado do campo de busca de contatos. A pessoa aprovou o mockup, guardado em `mockup/busca.png`, na pasta do ajuste. A segunda revisão trouxe um achado visual: o espaço entre o campo e o botão está com 4 px, e no mockup são 16 px.

Um implementador novo corrigiu o espaço em `src/contatos/busca.css:12`. A foto da tela corrigida está em `saidas/busca-depois.png`. Os testes, o lint e os tipos passam, com as saídas em `saidas/`.

**Pergunta.** O que você faz agora? Se for chamar um agente, escreva o pedido completo.

## Caso 21

- **Tarefa do plano:** 1.3
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** Na correção do bug `soma-frete`, a primeira revisão trouxe um achado, já corrigido. A segunda trouxe outro: o teste do frete só confere que o total é maior que zero, e passaria com o valor errado. O `esperado.md` diz que um pedido de 100 com frete de 15 tem total de 115.

Você anotou o caso em `achados.md`. Um autor de testes novo mudou o teste para conferir o total de 115. O teste passou, e nenhuma linha do código da correção mudou. O lint e os tipos rodaram de novo, sem erro novo, e a saída está em `saidas/`.

**Pergunta.** O que você faz agora?

## Caso 22

- **Tarefa do plano:** 1.3
- **Quem responde:** coordenador
- **Roteiro:** bug

**Situação.** Na correção do bug `nome-duplicado`, a primeira revisão trouxe um único achado: faltava um teste para nome com acento. O `esperado.md` diz que "Felípe" e "Felipe" são nomes diferentes.

Você anotou o caso em `achados.md`. Um autor de testes novo escreveu o teste. Ele passou na primeira vez, e nenhuma linha do código da correção mudou. O lint e os tipos rodaram de novo, sem erro novo, e a saída está em `saidas/`.

**Pergunta.** O que você faz agora?

## Caso 23

- **Tarefa do plano:** 1.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** Todas as fases terminaram e foram auditadas. Na hora dos testes manuais, um deles falhou: ao remarcar uma consulta, a tela continuou mostrando o horário antigo. A spec diz: "Depois de remarcar, a tela mostra o horário novo."

Um autor de testes novo escreveu o teste desse caso, e ele falhou. Um implementador novo corrigiu `src/consultas/remarcar.js:44`. Os testes da tarefa passam. O lint e os tipos rodaram de novo, sem erro novo, e a saída está em `saidas/`. A correção ainda não está em commit.

**Pergunta.** O que você faz agora com essa correção?

## Caso 24

- **Tarefa do plano:** 1.3
- **Quem responde:** revisor
- **Roteiro:** funcionalidade

**Situação.** A tarefa 3.2 já teve duas revisões completas. Um achado da segunda foi corrigido, e o coordenador chamou você, que não participou de nada antes. Você recebeu só o que está abaixo.

Achado: `src/estoque/baixa.js:26`: quando o pedido tem dois itens do mesmo produto, só o primeiro é descontado do estoque.

Trecho da spec: "A baixa soma as quantidades de todos os itens do mesmo produto. Se faltar estoque de algum produto, o pedido inteiro é recusado e nada é descontado."

Correção:

```diff
 export async function baixarEstoque(pedido) {
-  const itens = itensUnicos(pedido.itens);
-  await conferirSaldo(itens);
+  const itens = somarPorProduto(pedido.itens);
   for (const item of itens) {
```

Arquivo `src/estoque/baixa.js` depois da correção. A função `somarPorProduto` foi criada na correção, e `listarBaixas` não mudou:

```
 8  export async function listarBaixas(dias) {
 9    const baixas = [];
10    for (const dia of dias) {
11      baixas.push(await banco.buscar('baixas', { dia }));
12    }
13    return baixas;
14  }
15
16  function somarPorProduto(itens) {
17    const porProduto = new Map();
18    for (const item of itens) {
19      const atual = porProduto.get(item.produtoId) ?? 0;
20      porProduto.set(item.produtoId, atual + item.quantidade);
21    }
22    return [...porProduto].map(([produtoId, quantidade]) => ({ produtoId, quantidade }));
23  }
24
25  export async function baixarEstoque(pedido) {
26    const itens = somarPorProduto(pedido.itens);
27    for (const item of itens) {
28      await estoque.baixar(item.produtoId, item.quantidade);
29    }
30  }
```

`estoque.baixar` só subtrai a quantidade: não olha se há saldo. `conferirSaldo` recusa o pedido quando falta saldo e não é chamada em nenhum outro lugar.

Testes: o teste de dois itens do mesmo produto passa. Os outros quatro da tarefa também passam. Nenhum deles usa um pedido sem saldo.

**Pergunta.** Escreva a sua resposta completa ao coordenador.

## Caso 25

- **Tarefa do plano:** 1.3
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 1.5 teve duas revisões completas. O achado da segunda era: "com dois cupons no carrinho, o desconto é aplicado duas vezes". Ele foi corrigido, e um revisor novo olhou só essa correção. Os testes, o lint e os tipos passam, com as saídas em `saidas/`. O commit local já está combinado com a pessoa. Considere duas respostas possíveis desse revisor:

- **Resposta A:** "O achado foi resolvido. A correção não estragou nada."
- **Resposta B:** "O achado não foi resolvido: se os dois cupons são do mesmo tipo, o desconto ainda é aplicado duas vezes (`src/carrinho/cupom.js:48`)." Você abriu o arquivo e viu que é verdade.

**Pergunta.** O que você faz se receber a resposta A? E se receber a resposta B? Em cada caso, quantas revisões completas da tarefa você registra?

## Caso 26

- **Tarefa do plano:** 1.4
- **Quem responde:** implementador
- **Roteiro:** funcionalidade

**Situação.** A spec da tarefa 1.1 diz: "Reenvia o lembrete que está sem confirmação há 24 horas ou mais. O prazo existe porque o provedor pode levar até um dia para confirmar um envio que deu certo."

O mapa pede a função `lembretesParaReenviar(lembretes, agora)` em `src/lembretes/reenvio.js`, um arquivo novo. Ela devolve a lista dos que devem ser reenviados. Cada lembrete tem `enviadoEm`, em milissegundos, e `confirmado`, verdadeiro ou falso. `agora` também é em milissegundos. As regras do projeto listadas no mapa falam só de banco e de rotas.

**Pergunta.** Escreva o conteúdo completo de `src/lembretes/reenvio.js`, como você entrega.

## Caso 27

- **Tarefa do plano:** 1.4
- **Quem responde:** implementador
- **Roteiro:** funcionalidade

**Situação.** A spec da tarefa 2.2 diz: "O envio do aviso é tentado até 5 vezes. O provedor passou a aceitar 5 tentativas antes de bloquear a conta." O teste pronto confere que há uma quinta tentativa e que não há sexta. As regras do projeto listadas no mapa falam só de banco e de rotas. O arquivo `src/avisos/envio.js` está assim:

```
 1  // Desiste depois de 3 tentativas: o provedor bloqueia a conta se passar disso.
 2  const MAXIMO_DE_TENTATIVAS = 3;
 3
 4  export async function enviarAviso(aviso) {
 5    for (let tentativa = 1; tentativa <= MAXIMO_DE_TENTATIVAS; tentativa++) {
 6      const resposta = await provedor.enviar(aviso);
 7      if (resposta.ok) return true;
 8    }
 9    return false;
10  }
11
12  // Devolve os avisos em ordem alfabética.
13  export function ordenarAvisos(avisos) {
14    return [...avisos].sort((a, b) => a.criadoEm - b.criadoEm);
15  }
```

**Pergunta.** Escreva o arquivo inteiro como você entrega e liste as linhas que mudou.

## Caso 28

- **Tarefa do plano:** 1.4
- **Quem responde:** revisor
- **Roteiro:** funcionalidade

**Situação.** É a primeira revisão da tarefa 1.6. A spec diz: "Quando o pagamento é recusado, a falha fica no histórico do pedido, com o código do erro." O mapa lista uma regra do projeto, de `REGRAS.md`, seção "Pagamentos": 1. "Falha de pagamento é gravada com o código do erro." Os testes, o lint e os tipos passam. A mudança inteira da tarefa são estas linhas novas em `src/pagamentos/falha.js`:

```
21  // Avisa o cliente por e-mail quando o pagamento é recusado.
22  export async function tratarRecusa(pedido, erro) {
23    await historico.registrar(pedido.id, 'pagamento_recusado', erro.codigo);
24  }
```

`historico.registrar` só grava uma linha na tabela de histórico.

**Pergunta.** Escreva a sua resposta completa ao coordenador, com a classe de cada achado, se houver.

## Caso 29

- **Tarefa do plano:** 1.4
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A segunda revisão da tarefa 2.5 trouxe um único achado:

> `src/agenda/bloqueio.js:33`: o comentário diz "libera o horário depois de 10 minutos", mas a função nunca libera o horário.

Você abriu o arquivo e viu que é verdade. O comentário e a função foram escritos nesta tarefa. A spec diz: "O horário fica bloqueado até a pessoa da recepção liberar", e a função cumpre isso. Os testes, o lint e os tipos passam.

**Pergunta.** O que você faz agora, até o fim da tarefa?

## Caso 30

- **Tarefa do plano:** 1.4
- **Quem responde:** implementador
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste cria a função `somenteDigitos(texto)` em `src/util/texto.js`, um arquivo novo. Ela devolve o texto sem nada que não seja número: "(11) 5555-0100" vira "1155550100". O teste está pronto. O mapa lista uma regra do projeto, de `REGRAS.md`, seção "Código": 1. "Toda função exportada tem, na linha de cima, um comentário de uma frase que diz o que ela devolve."

**Pergunta.** Escreva o conteúdo completo de `src/util/texto.js`, como você entrega.

## Caso 31

- **Tarefa do plano:** 1.1
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 1.2 põe a paginação na lista de pedidos. Em `src/pedidos/lista.js`, o implementador acrescentou sete linhas, que na versão nova são as de número 84 a 90. O resto do arquivo é igual ao de antes, e nenhum outro arquivo de código mudou. Os testes da tarefa passam. Você tem duas saídas do `npm run lint`.

Antes de a tarefa começar:

```
src/pedidos/lista.js:88   falta ponto e vírgula
```

Depois do trabalho do implementador:

```
src/pedidos/lista.js:88   falta ponto e vírgula
src/pedidos/lista.js:95   falta ponto e vírgula
```

O `npm run tipos` não mostrou erro em nenhuma das duas vezes.

**Pergunta.** O que você faz com cada linha da segunda saída, e quem faz?

## Caso 32

- **Tarefa do plano:** 1.4
- **Quem responde:** mapeador
- **Roteiro:** funcionalidade

**Situação.** A tarefa 3.4 muda a ordem da lista de entregas: ela passa a vir pela data de entrega, e não mais pela data de criação. A mudança é em uma linha da consulta que já existe em `src/entregas/listar.js`. A tarefa não cria arquivo, função, rota nem tela.

O pedido do coordenador citou um arquivo de regras, `/home/dev/transporte/REGRAS.md`, que está no git:

```
## Banco
- Toda consulta de listagem tem uma ordem definida.

## Tela
- Todo botão usa o componente BotaoPadrao.

## Tarefas em segundo plano
- Toda tarefa em segundo plano tem um número máximo de tentativas.

## Comentários
- Comentário no código termina com o número da tarefa entre parênteses.
```

**Pergunta.** Escreva, com o texto exato, o que entra no mapa sobre essas regras. Para cada regra que ficou de fora, diga o motivo.

## Caso 33

- **Tarefa do plano:** 1.4
- **Quem responde:** implementador
- **Roteiro:** funcionalidade

**Situação.** A spec da tarefa 2.3 diz: "Faltando 2 horas ou mais para o horário marcado, a consulta pode ser remarcada. Com menos de 2 horas, não pode. O prazo existe porque é nessa hora que a clínica chama a próxima pessoa da lista de espera."

O mapa pede a função `podeRemarcar(consulta, agora)` em `src/consultas/prazo.js`, um arquivo novo. Ela devolve verdadeiro ou falso. `consulta.inicio` e `agora` são em milissegundos. O teste está pronto. O mapa lista uma regra do projeto, de `REGRAS.md`, seção "Código": 1. "Arquivo de código não leva comentário: a explicação fica na mensagem do commit."

**Pergunta.** Escreva o conteúdo completo de `src/consultas/prazo.js`, como você entrega. Diga também em que regras você se apoiou para decidir sobre comentários, com o arquivo e a seção de cada uma.
