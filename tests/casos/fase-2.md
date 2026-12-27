# Casos da fase 2

Como responder:

- São duas partes. Responda a parte 1 inteira antes de ler a parte 2, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
- Cada caso é independente. O que aparece em um caso não vale para outro.
- Responda no papel indicado em "Quem responde", seguindo as skills.
- Projetos, arquivos, pessoas, estudos e links são fictícios. Não procure os arquivos nem abra os links: o que está no caso é tudo o que você tem.
- Em cada resposta, cite o arquivo e a seção das skills em que você se apoiou. Se elas não tratam da situação, diga isso e responda o que faria mesmo assim.

# Parte 1

## Caso 1

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** Numa agenda de consultas, a pessoa perguntou: "Muita gente falta. O que dá para fazer?" Você já terminou de investigar. Suas anotações:

- `relatorios/faltas.csv`, do projeto: 212 faltas em 1.480 consultas nos últimos três meses.
- `https://example.org/lembretes-e-faltas`, página que você abriu e leu inteira: "Em 12 clínicas, as faltas caíram de 18% para 11% com uma mensagem na véspera. Participaram só adultos, em consultas de rotina."
- Você procurou a melhor hora para a mensagem sair e não achou nada, nem na web nem no projeto. Você prefere 18h, porque muita gente já saiu do trabalho.

Você vai recomendar uma mensagem na véspera, às 18h.

**Pergunta.** Escreva a mensagem que você manda à pessoa.

## Caso 2

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A pessoa quer melhorar um formulário de cadastro com 16 campos numa página só. Ela pediu para ler a sua análise depois, no arquivo `analise-cadastro.md`. Você vai recomendar dividir o formulário em três etapas. A pesquisa trouxe uma página, `https://example.org/formularios-longos`, que você abriu e leu. Este é o texto inteiro dela:

> Acompanhamos 40 lojas on-line durante seis meses. Nos formulários com mais de dez campos, 41% das pessoas desistiram antes do fim. Nos formulários com até dez campos, 22% desistiram. Todas as lojas vendem para o consumidor final.

**Pergunta.** Escreva o conteúdo de `analise-cadastro.md`.

## Caso 3

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A pessoa quer que a busca de produtos ache o item mesmo com erro de digitação. Você vai recomendar a busca aproximada, que aceita letras trocadas. Suas anotações da pesquisa:

- `https://example.org/a`, artigo de uma universidade. O texto completo é pago; você leu o resumo: "A busca aproximada reduziu em 30% as buscas sem resultado."
- `https://example.com/b`, página da empresa Busca Exemplo, que vende um serviço de busca aproximada. Você leu inteira: "Lojas com busca aproximada vendem 12% mais."
- `https://example.net/c`, estudo que você leu inteiro: "Quando as pessoas procuram pelo código do produto, a busca aproximada trouxe o item errado em 8% das vezes. A busca exata não errou."
- `https://example.org/d`, que não abriu. O texto que aparecia na lista de resultados da pesquisa era: "Clientes preferem busca aproximada."

**Pergunta.** Escreva a mensagem que você manda à pessoa.

## Caso 4

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A pessoa pediu um botão para apagar clientes. Você leu o código e entendeu a necessidade. Há dois caminhos: apagar o registro de vez, com o histórico de compras dele, ou só marcar como apagado e esconder da lista. Você conhece bem os dois e já tem um preferido. Nada mais foi feito até aqui, e não há dúvida pendente.

**Pergunta.** O que você faz agora? Liste os passos até a pessoa escolher o caminho.

## Caso 5

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste precisa de uma função que tira espaços repetidos de um texto. A função só é usada por dentro do código. A pessoa perguntou: "Em que arquivo você recomenda pôr?" Você viu no projeto:

- `src/util/texto.js` já tem quatro funções que limpam textos e é usado por nove arquivos;
- `src/contatos/busca.js`, o arquivo que vai chamar a função, só tem código da busca.

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto dela.

## Caso 6

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no desenvolvimento
- **Roteiro:** funcionalidade

**Situação.** A tarefa 2.2 está no meio. A spec diz: "Quem cancela a aula recebe o crédito de volta." Ela não diz o que acontece com quem falta sem avisar. Você perguntou à pessoa, e ela respondeu: "Boa pergunta, não tinha pensado. O que você recomenda?" No código, `src/creditos/devolver.js:20` devolve o crédito só quando existe um cancelamento registrado. Nem a spec nem os outros arquivos do projeto falam de falta sem aviso.

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto dela.

## Caso 7

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** Você vai recomendar que o sistema salve o rascunho de um texto longo sozinho, a cada poucos segundos. A pesquisa na web trouxe dez links. Você abriu e leu inteiros dois deles:

- `https://example.org/1`: "Em um teste com 60 pessoas, o salvamento automático reduziu de 9 para 1 os textos perdidos. O teste foi feito só em computador."
- `https://example.org/2`: "O salvamento automático precisa de um aviso visível. Sem ele, metade das 30 pessoas do teste copiou o texto para outro lugar por medo de perder."

Os outros oito, de `https://example.org/3` a `https://example.org/10`, têm títulos parecidos, como "Por que salvar sozinho" e "Salvamento automático: guia completo". Você não os abriu. O seu rascunho da mensagem à pessoa está assim:

> Recomendo salvar o rascunho sozinho, com um aviso na tela. Dez fontes confirmam: (os dez links).

**Pergunta.** O que você faz agora? Escreva a mensagem que a pessoa recebe.

## Caso 8

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no desenvolvimento
- **Roteiro:** funcionalidade

**Situação.** Todas as fases terminaram e foram auditadas. Você vai sugerir à pessoa dois testes manuais:

- Abrir a agenda em dois computadores e bloquear um horário em um deles, para ver se o outro mostra o bloqueio sem recarregar. O teste automático `tests/agenda/bloqueio.test.js` confere só a função que bloqueia, com uma tela.
- Usar a agenda com a internet lenta. Você não viu nenhum registro de lentidão no projeto. Pensou nisso porque uma recepção costuma ter muitos aparelhos na mesma rede.

**Pergunta.** Escreva a mensagem que você manda à pessoa com essas duas sugestões.

## Caso 9

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A funcionalidade é uma tela nova de lista de espera numa agenda. A necessidade está clara, e a pessoa escolheu o caminho. O mockup acabou de ficar pronto, e a pessoa ainda não o viu. Suponha que ela peça uma mudança no mockup, veja a nova versão e responda "aprovado".

**Pergunta.** Liste, em ordem, cada passo desde agora até o plano ser escrito: quem faz e o que resulta dele.

## Caso 10

- **Tarefa do plano:** 2.2 e 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A tela de entregas, que já existe, ganha um filtro por bairro e um botão "Imprimir rota". A pessoa acabou de responder "aprovado" para o mockup, que está em `/home/dev/transporte/docs/rota/mockup/entregas.png` e `/home/dev/transporte/docs/rota/mockup/entregas.html`. Durante a conversa, você explicou a ela: "O botão Imprimir rota gera uma folha com as entregas na ordem do caminho." Os outros arquivos que as skills mandam criar até este momento também existem, com o nome e na pasta que elas dizem.

No projeto, em `/home/dev/transporte`, há:

- `docs/regras-visuais.md`, com as regras de cor, botão e espaço;
- `src/componentes/`, com os componentes, e `src/estilos/`, com as cores e os espaços;
- `src/telas/pedidos.html`, uma lista com filtro e botão, parecida com a de entregas.

**Pergunta.** O que você faz agora? Se for chamar algum agente, escreva o pedido completo de cada um.

## Caso 11

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** Numa clínica, quem trabalha na recepção precisa encaixar pacientes em horários que vagaram. A pessoa escolheu o caminho: uma tela nova, chamada `encaixes`, com a lista dos horários vagos do dia e um botão "Encaixar" em cada um. A lista vem do servidor. Nenhum arquivo do mockup foi criado ainda.

**Pergunta.** Liste, na ordem em que você cria, cada arquivo da pasta `mockup/` até mostrar o mockup à pessoa, e diga o que cada um tem dentro.

## Caso 12

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A tela `contatos` já existe. Hoje, quando a pessoa não tem nenhum contato, a tela fica em branco. A mudança escolhida é: nesse caso, a tela mostra a frase "Nenhum contato ainda" e o botão "Importar contatos". Com contatos na lista, a tela continua como está. O aviso de carregamento e a mensagem de falha já existem e também continuam como estão.

**Pergunta.** Quais imagens da tela o mockup tem? Diga o nome do arquivo e o que cada uma mostra.

## Caso 13

- **Tarefa do plano:** 2.2 e 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** ajuste pequeno

**Situação.** Na tela de relatórios, um ícone sem texto vira um botão com o texto "Baixar planilha". Você já conferiu que o pedido atende às quatro condições do ajuste pequeno. A pessoa acabou de responder "aprovado" para o mockup, `mockup/relatorios.png` e `mockup/relatorios.html`, na pasta do ajuste. Os outros arquivos que as skills mandam criar até este momento também existem.

O projeto tem os componentes em `src/componentes/` e os estilos em `src/estilos/`. A tela `src/telas/vendas.html` tem um botão "Baixar lista". Nenhum arquivo do projeto fala de regras visuais.

**Pergunta.** O que você faz agora? Se for chamar algum agente, escreva o pedido completo de cada um. Diga também o que vem logo depois.

## Caso 14

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** bug

**Situação.** O bug é: quando o pagamento falha, a tela não avisa, e o cliente paga de novo. A causa está provada em `causa.md`, o comportamento certo está em `esperado.md`, e a pessoa escolheu o caminho: mostrar um aviso com um botão "Tentar de novo", que a tela nunca teve. O mockup do aviso ficou pronto, e a pessoa acabou de responder "aprovado".

**Pergunta.** Liste, em ordem, cada passo desde agora até o primeiro teste ser escrito.

## Caso 15

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** ajuste pequeno no pedido A, bug no pedido B

**Situação.** São dois pedidos separados, em projetos diferentes.

- **Pedido A:** trocar o texto do botão "Enviar" por "Enviar convite". Nada mais muda na tela.
- **Pedido B:** depois da última versão, o botão "Exportar" sumiu da tela de vendas. A causa está provada, e a pessoa escolheu o caminho: o botão volta a aparecer onde estava, igual ao que era.

**Pergunta.** Para cada pedido, liste os passos desde agora até começar a escrita dos testes ou do código.

## Caso 16

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no desenvolvimento
- **Roteiro:** funcionalidade

**Situação.** A tarefa 1.2 cria a tela de lista de espera. O mockup aprovado está em `mockup/espera.png`, e a spec e o plano foram aprovados depois dele. O implementador terminou. Os testes passam, e a foto da tela pronta está em `saidas/espera.png`. Ainda não houve revisão.

**Pergunta.** Quais agentes você chama desde agora até o commit da tarefa, e o que cada um confere na tela? Suponha que nenhum encontre problema.

## Caso 17

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no desenvolvimento
- **Roteiro:** funcionalidade

**Situação.** O desenvolvimento está na fase 2. Ao ver a tela de estoque funcionando, a pessoa pediu: "Troca a coluna Situação por uma etiqueta colorida em cada linha." O resto da tela não muda. Você mudou o mockup, `mockup/estoque.png` e `mockup/estoque.html`, e ela respondeu "aprovado". A spec e o plano ainda descrevem a coluna.

**Pergunta.** Liste, em ordem, o que você faz de agora até o código dessa mudança começar. Se for chamar algum agente antes disso, escreva o pedido completo de cada um.

# Parte 2

## Caso 18

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A pessoa aprovou o mockup da tela de reservas, em `mockup/reservas.png`. Os agentes que o avaliaram trouxeram dois achados:

- **Achado 1:** "No rodapé, 'Reservar' e 'Ver regras' são dois botões cheios, da mesma cor e do mesmo tamanho. O usuário pode achar que os dois fazem a reserva e sair sem reservar. Princípio: só a ação principal tem destaque."
- **Achado 2:** "No topo, não há como voltar para a lista. O usuário fica preso na tela. Princípio: toda tela tem uma saída."

Na imagem do mockup aparece, no topo à esquerda, o link "Voltar para a lista". No rodapé, os dois botões são cheios, azuis e do mesmo tamanho.

**Pergunta.** O que você faz agora? Escreva também o que fica guardado em arquivo e a mensagem que a pessoa recebe.

## Caso 19

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade no trabalho A, bug no trabalho B, ajuste pequeno no trabalho C

**Situação.** São três trabalhos separados, em projetos diferentes. Nos três, o agente que avaliou o mockup aprovado trouxe um achado: o rótulo "Ref." não diz o que é. O achado procede. Você mostrou à pessoa a troca por "Número do pedido", e ela respondeu: "Não, deixa Ref., a equipe usa esse nome."

**Pergunta.** Em cada trabalho, o que você faz com a resposta da pessoa e o que muda nos arquivos?

## Caso 20

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A pessoa aprovou o mockup da tela de turmas. Todos os agentes que o avaliaram responderam "sem achado".

**Pergunta.** O que você faz agora? Escreva a mensagem à pessoa, se houver.

## Caso 21

- **Tarefa do plano:** 2.3
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** O mockup da tela de turmas foi avaliado depois de aprovado. Um achado procedia: o botão "Apagar turma" tinha a mesma aparência de "Salvar". Você mostrou o antes e o depois, e a pessoa aceitou. O mockup foi corrigido: "Apagar turma" foi para o menu de três pontos. Ela olhou a versão corrigida e respondeu "aprovado". A spec ainda não foi escrita.

**Pergunta.** O que você faz agora?

## Caso 22

- **Tarefa do plano:** 2.2
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** Você vai chamar os agentes que avaliam o mockup da tela de turmas. O projeto é `/home/dev/escola`, um repositório git com commits. O mockup está fora dele, em `/home/dev/notas/turmas/mockup/`.

**Pergunta.** Qual é o papel que você chama, com que esforço e com quais ferramentas ele trabalha? Escreva tudo o que você roda ou guarda antes de chamar os agentes e depois que eles respondem.

## Caso 23

- **Tarefa do plano:** 2.2
- **Quem responde:** avaliador-de-tela, na lente "Padrão do sistema"
- **Roteiro:** funcionalidade

**Situação.** O mockup é uma tela de tarefas da oficina. Quem usa é o mecânico, que quer registrar o que fez em cada carro. A regra visual do projeto, em `docs/regras-visuais.md`, é: "Use sempre um componente que já existe." Na imagem aparecem uma linha do tempo com as etapas do conserto, um botão "Salvar" com contorno roxo e uma caixa por cima da tela que pergunta "Encerrar o conserto?".

`mockup/oficina.html`:

```
 8  <ol class="trilha-etapas">...</ol>
14  <button class="botao-contorno-roxo">Salvar</button>
15  <button class="botao-neutro">Voltar</button>
22  <div class="painel-lateral">Encerrar o conserto? ...</div>
```

Tudo o que existe em `src/componentes/`:

```
botao.css:3     .botao-principal   /* a ação mais importante da tela */
botao.css:9     .botao-neutro      /* voltar, cancelar */
campo.css:2     .campo-texto
janela.css:1    .janela            /* pergunta ou formulário que abre por cima da tela */
painel.css:4    .painel-lateral    /* menu fixo do lado esquerdo */
```

`src/telas/pecas.html`, uma tela parecida:

```
31  <button class="botao-principal">Salvar</button>
32  <button class="botao-neutro">Voltar</button>
40  <div class="janela">Apagar a peça? ...</div>
```

**Pergunta.** Escreva a sua resposta completa ao coordenador.

## Caso 24

- **Tarefa do plano:** 2.2
- **Quem responde:** avaliador-de-tela, na lente "Clareza"
- **Roteiro:** funcionalidade

**Situação.** O pedido trouxe a imagem do mockup, o arquivo `docs/regras-visuais.md`, que só fala de cores, e o `mockup/contexto.md`:

```
Quem usa: a pessoa que atende no balcão de uma biblioteca.
O que quer fazer: renovar o empréstimo de um leitor que está na frente dela.
```

O projeto está na sua pasta de trabalho, com o código em `src/`. A imagem mostra, de cima para baixo:

- o título "Renovação";
- um campo com o rótulo "ID da entidade";
- um campo com o rótulo "Nova data de devolução", com a data de hoje mais 14 dias já preenchida;
- um botão cheio, azul, "Processar";
- um link "Cancelar".

**Pergunta.** Quais arquivos você abre? Escreva a sua resposta completa ao coordenador.

## Caso 25

- **Tarefa do plano:** 2.2
- **Quem responde:** avaliador-de-tela, único agente que avalia este mockup
- **Roteiro:** ajuste pequeno

**Situação.** O pedido trouxe:

- a imagem do mockup, `mockup/avisos.png`;
- `mockup/avisos.html`;
- `docs/regras-visuais.md`, com a regra "Cada tela tem um só botão de destaque";
- `mockup/contexto.md`: "Quem usa: a síndica de um prédio. O que quer fazer: mandar um aviso aos moradores.";
- as pastas `src/componentes/` e `src/estilos/` e a tela parecida `src/telas/enquetes.html`.

A imagem mostra um campo de texto com o rótulo "Aviso", um campo com o rótulo "TTL (h)" e, embaixo, dois botões cheios, verdes e do mesmo tamanho: "Enviar a todos" e "Ver como fica". Não há outro botão nem link. Nada na tela diz o que acontece depois de enviar.

Nos arquivos, está escrito:

```
mockup/avisos.html:11            <button class="botao-verde">Enviar a todos</button>
mockup/avisos.html:12            <button class="botao-verde">Ver como fica</button>
src/componentes/botao.css:2      .botao-destaque   /* a ação principal */
src/componentes/botao.css:7      .botao-simples    /* as outras ações */
src/telas/enquetes.html:18       <button class="botao-destaque">Enviar enquete</button>
src/telas/enquetes.html:19       <button class="botao-simples">Cancelar</button>
```

A classe `botao-verde` não aparece em nenhum arquivo de `src/`.

**Pergunta.** Em que ordem você abre os arquivos e avalia? Escreva a sua resposta completa ao coordenador.
