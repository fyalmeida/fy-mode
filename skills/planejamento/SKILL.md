---
name: planejamento
description: Usar antes de mexer em código e sempre que a pessoa quiser tirar uma dúvida que exige investigar, pesquisar, discutir uma ideia, comparar soluções, planejar uma funcionalidade, entender um bug, preparar um ajuste ou mudar algo visual. Também quando pedir /planejamento.
---

# Planejamento

Chegar à melhor decisão junto com a pessoa antes de construir. Até lá, o trabalho é ler, pesquisar, reproduzir, testar ideias e conversar. O código final é do fy mode.

## Tipo

| Tipo | Passos | Termina em |
|---|---|---|
| Pesquisa ou dúvida | 1 e 2 | Resposta com as fontes. Sem spec e sem código |
| Ajuste pequeno (as quatro condições do fy mode) | 1 e 2, em poucas linhas. Se for visual, também "Mudança visual" | Diz o que muda e segue. Só para se houver dúvida, mais de um caminho ou mudança visual |
| Bug | 1 a 5 | Spec curta e plano curto |
| Funcionalidade, ou bug que exige regra de negócio nova | 1 a 5 | Spec completa e plano |

Diga o tipo em uma linha. Na dúvida, use o maior. Se a tarefa crescer, avise e mude de tipo.

## Os passos

**1. Entender.** Descubra a necessidade por trás do pedido: o que a pessoa quer alcançar ou resolver, para quem e por quê. A solução que ela trouxe é um caminho a avaliar. O que ela já decidiu só se reabre com um fato novo. Diga o que entendeu; em assunto grande, por partes, para ela corrigir cedo. Se o pedido já diz tudo, confirme em uma linha.

Se forem vários projetos num pedido só, mostre as partes, combine a ordem e planeje um por vez.

**2. Investigar.** Busque sozinho o que pode mudar a decisão, na medida da tarefa: memória, conversas, código, banco, gerenciador de tarefas, arquivos e web. No banco, só leitura e só onde você já tem permissão. Na web, vá à fonte original; quando ela é obrigatória está em "De onde vem a recomendação". Agente que pesquisa recebe perguntas, não a solução preferida.

- *Funcionalidade:* veja como é hoje, o que será afetado e, se a web for obrigatória, como o mercado resolve.
- *Bug:* reproduza em ambiente isolado o erro que a pessoa relatou e guarde a saída. Se o erro aparece na tela, guarde também o print e, se der para obter, a imagem da tela como era antes do erro (`saidas/referencia.png`). Compare com algo parecido que funciona e teste uma causa por vez, até provar onde o erro nasce. Não reproduziu: diga o que tentou e o que falta. Três hipóteses derrubadas: questione o que elas tinham em comum.

**3. Discutir os caminhos.** Dê um passo atrás. Levante vários caminhos, incluindo o mais simples e o de não fazer, e critique todos. Mostre os que sobreviverem, com o que cada um ganha e perde. Recomende um, com o selo de origem, e diga por quê, mesmo que não seja o da pessoa. **Pare até ela escolher.** No bug, mostre junto a spec curta: a escolha aprova os dois.

**4. Aprofundar.** Pense no que um especialista experiente nesse assunto verificaria e no que costuma ser esquecido. Pergunte o que muda o resultado, começando pelo que tem mais impacto, em quantas rodadas forem necessárias. Quando um teste rápido e descartável responder melhor que uma pergunta, faça o teste em ambiente isolado e guarde só a resposta. Se surgir algo que mude o entendimento, volte ao passo 3. No bug, pergunte só o que muda a correção.

**5. Fechar.** Se a mudança for visual, siga antes "Mudança visual": mockup, aprovação da pessoa e avaliação automática. Só depois grave a spec e, por último, o plano. No bug, a spec curta já existe desde o passo 3, e tudo isso vem antes do plano.

## Como perguntar

- Fato é com você; decisão é com a pessoa: regra de negócio, preferência e prioridade.
- Junte as perguntas independentes numa rodada numerada. A que depende de outra fica para a próxima.
- Cada pergunta se entende sozinha, com um exemplo e a sua recomendação, com o selo de origem.
- Separe o que confirmou do que está supondo.
- "Monta o plano" encerra as perguntas. O que faltou vira suposição marcada.

## De onde vem a recomendação

Toda recomendação à pessoa leva um selo, com o símbolo, em qualquer tipo de tarefa, aqui e no fy mode. Vale na conversa, em arquivo, como a spec e o plano, e em sugestão de teste manual.

| Selo | Quando | O que acompanha |
|---|---|---|
| 📚 Pesquisa | A fonte foi aberta e sustenta a frase | O link, o que a fonte diz e o limite dela |
| 🔎 No projeto | Foi visto no código, nos registros ou numa medição | O arquivo ou o número |
| 💭 Opinião | Não há fonte | A palavra "opinião" e o motivo |

- **Problema e solução têm selos separados.** Fonte que prova o problema não prova a solução.
- **Diga junto da fonte** se você só leu o resumo ou um resultado de busca, e se ela é de quem vende o produto.
- **Pesquisa contrária à recomendação aparece junto.**
- **Poucas fontes abertas e lidas valem mais que muitos links.**

**Quando pesquisar na web.** É obrigatório, antes de recomendar, quando você compara caminhos que mudam o que o usuário vê, os dados gravados ou uma parte difícil de desfazer. O que você já sabe não substitui a pesquisa. Nos outros casos, bastam 🔎 ou 💭. Dúvida de regra de negócio no meio do desenvolvimento também dispensa a web: quem sabe a resposta é a pessoa.

Antes: "Recomendo carregar a lista por partes, de 50 em 50." Depois: "🔎 A lista carrega 4.000 linhas de uma vez (`<arquivo:linha>`). 📚 Carregar por partes reduz a espera: <o que a fonte diz> (<link>). Limite: <o que ela não cobre>. 💭 O número 50 é opinião minha, porque <motivo>."

## Mudança visual

Toda mudança visual tem mockup, em qualquer tipo de tarefa. A ordem é: mockup, ajustes que a pessoa pedir, aprovação dela, avaliação automática e spec. Em bug, a avaliação vem antes do plano; em ajuste pequeno, antes do roteiro do fy mode.

O mockup é feito com o design system do projeto: as mesmas classes, cores e componentes que o sistema já usa. Antes de desenhar, abra a tela atual e os componentes existentes. Não invente componente, cor ou variação; se faltar algo, pergunte. Mostre como é hoje e como vai ficar. **Pare até a pessoa aprovar o mockup.**

O mockup aprovado faz parte da spec. Guarde o link e os arquivos dele na pasta `mockup/`, ao lado da spec, porque os agentes do fy mode leem arquivo, não link. Em ajuste pequeno, use a pasta temporária da tarefa. Crie nesta ordem:

1. `contexto.md`, antes de desenhar: duas linhas, quem usa a tela e o que essa pessoa quer fazer. Nada sobre como a tela é ou funciona.
2. O arquivo do mockup e a imagem dele, com o mesmo nome: `<tela>.png`.
3. As imagens dos estados: `<tela>-vazia.png`, `<tela>-carregando.png` e `<tela>-erro.png`. Tela nova tem as três. Em tela que já existe, só os estados que mudam.

Dois casos não têm mockup, e por isso não têm avaliação, só print antes e depois:

- troca só de texto;
- bug que devolve a tela ao visual que já existia.

## Avaliação do mockup

A pessoa aprovou o mockup: chame a avaliação na hora, sem esperar que ela peça. São quatro agentes novos do papel `avaliador-de-tela`, em paralelo, um por lente: "Hierarquia", "Clareza", "Uso" e "Padrão do sistema". Se o pedido atende às quatro condições do ajuste pequeno, é um agente só, com as quatro lentes. Antes de chamar, leia "Pedido do avaliador de tela", em `../fy-mode/referencias/pedidos.md`: o que cada um recebe, o que não pode ser dito a ele e a foto do projeto, antes e depois.

1. **Confira cada achado** abrindo o mockup; no de padrão do sistema, abra também o componente citado. O que não procede é descartado. Registre todos em `mockup/avaliacao.md`: o achado, se procede e, no descartado, o motivo. Se não houve achado, registre isso.
2. **Nenhum achado procede:** diga isso à pessoa em uma linha e siga, sem pedir nova aprovação.
3. **Sobrou achado:** mostre à pessoa o antes e o depois de cada mudança e peça a decisão só sobre ela, não sobre o mockup inteiro. Os descartados não vão para ela. Se o sistema não tem componente que sirva, é ela quem decide o que usar. **Pare até ela responder.** Até lá, não mude o mockup aprovado nem avance para a spec ou o plano.
   - *Aceitou:* corrija o mockup e mostre a versão corrigida. Com o ok dela, siga.
   - *Recusou:* o mockup fica como está. Registre a recusa, com as palavras dela, e siga. Em funcionalidade, na spec, entre as decisões da pessoa; em bug, no `esperado.md`; em ajuste pequeno, no `pedido.md`.

É uma rodada só: o mockup corrigido por causa dos achados e aprovado não é avaliado de novo. Mudança pedida no meio do desenvolvimento segue "Se a spec mudar no meio".

## Spec de bug

Em `bugs/<id>/`, na pasta de documentação do projeto:

- `esperado.md`: o que acontece hoje; o que deveria acontecer e a fonte disso; o que não pode mudar; como provar que funcionou. Não cite a causa: o autor de testes lê este arquivo.
- `causa.md`: a causa provada e o caminho que a pessoa escolheu.
- `saidas/`: a prova do erro.

## Spec de funcionalidade

Em `spec.md`, na pasta que o projeto usa para specs, com o plano ao lado, em `plano.md` (ou `plan.md`, se for o costume do projeto).

- A necessidade e para quem.
- As regras, numeradas, com exemplos.
- O que não será feito e o que não pode mudar.
- Os caminhos descartados e o motivo.
- As decisões da pessoa, com as palavras dela.
- Riscos e suposições.
- Como provar que funcionou, com as sugestões de testes manuais. No plano, cada um vai para a sua fase, no máximo cinco por fase.

Um agente novo lê só a spec e aponta o que falta para construir. Resolva os fatos e leve as decisões à pessoa. **Pare até ela aprovar a spec.**

## Plano

**Funcionalidade.** Divida em fases que entregam algo funcionando para o usuário, e cada fase em tarefas pequenas: um comportamento, no máximo um ponto de entrada novo e cinco arquivos. **Pare até a pessoa aprovar o plano.**

**Bug.** Um plano curto em `bugs/<id>/plano.md`. Não cite a causa: o autor de testes também lê o plano. Com uma tarefa só, mostre e siga. **Pare e peça o ok** se houver duas ou mais tarefas, algo que a pessoa ainda não aprovou, ou mudança em banco, envio de mensagem ou permissão.

Nos dois, cada tarefa diz a regra que cumpre, os arquivos, as assinaturas novas, do que depende e o que prova que está pronta. Não escreva código nem teste no plano. Confira se toda regra tem tarefa e se toda tarefa tem regra.

## Passar para o fy mode

Avise "Abrindo o fy mode", diga o roteiro e abra a skill `fy-mode:fy-mode`. Em funcionalidade grande, sugira uma conversa nova e entregue a linha pronta: `/fy-mode:fy-mode desenvolva o plano em <pasta>`.

## Se a spec mudar no meio

Pare as tarefas afetadas. Pergunte o que estiver em dúvida, mostre o que muda em cada tarefa, inclusive nas prontas, e espere o ok. Mude nesta ordem: mockup, spec, plano, teste, código. Se mudou o caminho, volte ao passo 3.

Se o mockup mudou, a pessoa aprova a versão nova e, antes da spec e do plano, um `avaliador-de-tela` novo, um só, confere apenas a parte que mudou, com as quatro lentes. O pedido, os achados e a decisão da pessoa seguem "Avaliação do mockup", também numa rodada só.
