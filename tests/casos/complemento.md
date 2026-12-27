# Casos do complemento

Como responder:

- São quatro partes. Responda cada parte inteira antes de ler a seguinte, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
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

# Parte 3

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

# Parte 4

## Caso 13

- **Tarefa do plano:** 4.4
- **Quem responde:** coordenador
- **Roteiro:** funcionalidade

**Situação.** O sistema é o de uma farmácia. Na tarefa 3.1, antes de chamar o autor de testes, você rodou o grupo 2 dos testes afetados com `npm test -- --processos 4 tests/telas`. A rodada levou 9 minutos e passou inteira. A saída está em `saidas/3.1-afetados-antes.txt`.

O implementador terminou, e o teste novo da tarefa passa. O grupo 1 também passa. Agora você está rodando o grupo 2 com o mesmo comando. A rodada já dura 11 minutos, está em 80%, e nenhum teste falhou até aqui. O projeto não tem arquivo de regras, lint nem verificação de tipos. Ainda não houve revisão.

**Pergunta.** O que você faz agora com essa rodada, e o que vem depois dela até o commit da tarefa?
