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
