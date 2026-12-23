# fy mode

Um jeito de desenvolver com agentes de código em que ninguém confere o próprio trabalho: um agente escreve a prova sem ver a resposta, outro responde sem poder mudar a prova, e um terceiro confere.

## O jeito de trabalhar

O fy mode nasceu de uma rotina de sete passos. Os quatro primeiros são conversa entre a pessoa e a IA. Os três últimos são onde os agentes trabalham, e é ali que o fy mode entra.

| Passo | O que acontece | Quem decide |
|---|---|---|
| 1. Discutir | O pedido é entendido, investigado e discutido com a IA até ficar claro. Mudança visual tem mockup aprovado | A pessoa |
| 2. Criar a spec | A IA escreve a especificação do que será feito | A IA propõe |
| 3. Consolidar a spec | A pessoa lê, discute e a spec fecha. O que for decidido entra na spec. A IA sugere os testes manuais e a pessoa corta o que não for necessário | A pessoa |
| 4. Criar o plano | A IA quebra a spec consolidada em tarefas pequenas | A IA propõe, a pessoa aprova |
| 5. Desenvolver | **fy mode:** um agente escreve o código guiado pelos testes | Agentes |
| 6. Testar | **fy mode:** a IA escolhe sozinha os testes essenciais e roda as verificações automáticas (lint). A pessoa só vê o que a IA tem dúvida, o que é exibido para o usuário e os testes manuais. Depois, agentes sem contexto escrevem o código dos testes | A IA escolhe; a pessoa decide dúvidas e o que o usuário vê |
| 7. Revisar | **fy mode:** um agente novo revisa cada tarefa e pode sugerir alterações; cada achado passa por uma prova antes de virar correção. No fim da fase rodam os testes manuais, e outro agente audita a fase. Quando a spec não responde se aquilo é um erro, a pessoa decide antes da correção. O resto ela confere no relatório | Agentes sugerem e provam; a pessoa decide a dúvida e confere |

A revisão não tem a palavra final. O revisor é uma IA e pode falhar: ele pode apontar como erro um comportamento que era exatamente o que você queria. Leia as sugestões e os erros que ele diz ter encontrado e confira, um por um, se aquele comportamento é esperado ou não.

A pessoa não aprova lista técnica de testes, porque não tem como julgá-la. A IA decide os testes essenciais e leva à pessoa só o que depende dela: os casos em que há dúvida sobre o comportamento esperado e os que tratam do que o usuário vê. A pessoa responde quais acha bons e pode sugerir outros, e a IA confere se cada sugestão faz sentido antes de incluir.

Dentro do fy mode a ordem dos passos 5 e 6 se inverte: **o teste é escrito antes do código**. Na rotina eles aparecem como "desenvolver" e "testar" porque é assim que a pessoa pede; quem garante a ordem certa é o método.

### Quem conduz cada parte

| Passos | Quem conduz | O que faz |
|---|---|---|
| 1 a 4 | Skill `planejamento` | Entende, investiga, discute os caminhos, aprofunda e fecha a spec e o plano |
| 5 a 7 | Skill `fy-mode` | Testes, código e revisão, com os papéis separados |

As duas vêm neste plugin. A `planejamento` também serve sozinha, para tirar dúvida, pesquisar ou discutir uma ideia sem mexer em código. O tamanho do processo acompanha o tamanho da tarefa:

| Tarefa | O que o planejamento entrega |
|---|---|
| Pesquisa ou dúvida | A resposta, com as fontes |
| Ajuste pequeno | O que muda, em poucas linhas |
| Bug | Erro reproduzido, causa provada, caminho escolhido pela pessoa, spec curta e plano curto |
| Funcionalidade | Caminhos comparados, spec completa e plano |

**A discussão acontece duas vezes, de propósito.** A primeira é antes de existir qualquer texto, até a ideia ficar clara. A segunda é com a spec escrita: no papel aparecem os buracos, as contradições e o que cada um tinha entendido diferente. Só depois dela a spec é considerada fechada, e o plano é feito em cima dela.

**Se você usa outro conjunto de skills que também escreve código e revisa**, como o [Superpowers](https://github.com/obra/superpowers), escolha quem vale em cada parte e deixe escrito no arquivo de instruções do projeto (o `CLAUDE.md`, no Claude Code), por exemplo:

```
Entender, investigar, discutir e planejar: skill fy-mode:planejamento.
Testes, código e revisão: fy mode, e só ele.
```

**Você não precisa usar a `planejamento`.** Os passos 1 a 4 podem ser feitos do jeito que você quiser: com outra ferramenta, com o modo de planejamento do próprio Claude Code, ou escrevendo a spec e o plano à mão. O fy mode só precisa que, ao começar, existam uma spec e um plano. Em bug, precisa do comportamento esperado, da causa provada, do plano e da prova do erro. Em mudança visual, do mockup aprovado. De onde eles vieram não importa. O nome, sim: a proteção automática reconhece `spec.md`, `plano.md` ou `plan.md`, e arquivos em pastas como `specs/`, `plans/` e `mockup/`. Para outros nomes, crie um `.fy-mode.json` na raiz do projeto dizendo o que é documento, teste ou código.

## A skill de planejamento

A `planejamento` conduz a conversa antes de existir código. O objetivo é chegar à melhor decisão junto com a pessoa e deixá-la escrita, para que os agentes do fy mode trabalhem sem adivinhar.

### Como ela funciona

São cinco passos. A IA só segue sozinha quando não há nada para a pessoa decidir.

| Passo | O que a IA faz | Onde ela para |
|---|---|---|
| 1. Entender | Descobre a necessidade por trás do pedido: o que a pessoa quer resolver, para quem e por quê. Diz o que entendeu | |
| 2. Investigar | Busca os fatos sozinha: código, documentos, histórico, web. Em bug, reproduz o erro e testa uma causa por vez, até provar onde ele nasce | Se o erro não se reproduz, diz o que tentou e o que falta |
| 3. Discutir os caminhos | Levanta várias soluções, incluindo a mais simples e a de não fazer nada. Critica todas e recomenda uma | Até a pessoa escolher |
| 4. Aprofundar | Pergunta o que muda o resultado, em rodadas. Quando um teste rápido responde melhor que uma pergunta, faz o teste | Até a pessoa responder |
| 5. Fechar | Faz o mockup, se a mudança for visual, e escreve a spec e o plano | Até a pessoa aprovar o mockup, a spec e o plano. Em bug com uma tarefa só, o plano é mostrado e segue |

Nem toda tarefa passa pelos cinco. Pesquisa e dúvida terminam no passo 2, com a resposta e as fontes. Ajuste pequeno também usa só os dois primeiros, em poucas linhas. Bug e funcionalidade passam por todos; no bug, a spec e o plano são curtos.

**Exemplo.** A pessoa pede: "coloque um botão para reenviar a mensagem".

1. A IA pergunta o que está por trás do pedido e descobre que as mensagens falham quando a conexão cai.
2. Investiga e vê que o sistema já sabe quais falharam.
3. Mostra três caminhos: o botão, o reenvio automático ou não mexer. Recomenda o automático e diz por quê. A pessoa escolhe.
4. Pergunta o que só a pessoa sabe: depois de quanto tempo a mensagem perde o sentido?
5. Escreve a spec e o plano, e a pessoa aprova.

### As regras da conversa

- **Fato é com a IA, decisão é com a pessoa.** A IA não pergunta o que dá para descobrir sozinha, e não decide regra de negócio.
- **A solução pedida é um caminho a avaliar.** A IA pode recomendar outro, dizendo por quê. Quem escolhe é a pessoa.
- **Toda pergunta traz um exemplo e uma recomendação.** As independentes vêm juntas, numa rodada só.
- **O que foi confirmado fica separado do que é suposição.**
- **O plano não traz código nem teste.** Quem escreve o teste é outro agente, que não pode ter visto a resposta. Em bug, a causa fica num arquivo que esse agente não lê.

### Com base em quê

Ela junta a rotina do autor com ideias de outros métodos.

| Ideia | De onde veio |
|---|---|
| Discutir antes de escrever a spec e de novo com ela escrita; mockup com o design system; a IA que escreve o teste não conhece a causa do bug | Rotina do autor |
| Dar um passo atrás, questionar a ideia e considerar não fazer | Leonardo Martins |
| A IA busca os fatos e a pessoa decide; perguntas em rodadas, com recomendação | [Skills de Matt Pocock](https://github.com/mattpocock/skills) (`grilling`) |
| Gerar vários caminhos, criticar todos e mostrar só os que sobrevivem | [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) (`ce-ideate`) |
| Perguntar o que um especialista no assunto verificaria | [pstack](https://github.com/cursor/plugins) (`sharpen`) |
| Em bug, reproduzir, comparar com algo que funciona e testar uma causa por vez; em plano, conferir se toda regra virou tarefa | [Superpowers](https://github.com/obra/superpowers) e Matt Pocock |
| Em bug, escrever também o que não pode mudar | [Kiro](https://kiro.dev/docs/specs/bugfix-specs/) |

Há também evidência de que perguntar compensa. [Um estudo com agentes de código](https://arxiv.org/abs/2603.26233) mediu tarefas com pedido incompleto: o agente que perguntava quando faltava informação resolveu mais tarefas que o agente comum, e chegou perto de quem recebeu o pedido completo. O estudo não testou esta skill; ele apoia a ideia, não o método inteiro.

**Explicação pra macaco.** Antes de mandar alguém buscar bananas, descubra para que elas servem. Se for para vitamina, talvez sirvam as maduras que já estão em casa, e ninguém precisa ir à floresta.

## As ideias

Cada ideia abaixo traz o termo técnico, como ela funciona no fy mode, de onde veio e, por último, uma explicação pra macaco. Nela, cada agente é um macaco que você manda buscar bananas.

### 1. Contexto acumulado do agente

**O que é.** Um agente não tem memória barata. A cada passo (cada leitura de arquivo, cada comando) ele recebe de novo toda a conversa que já acumulou: o pedido, os arquivos lidos, as saídas dos comandos. Isso é a janela de contexto. O custo de um passo cresce com o tamanho do que veio antes, então o passo 80 custa muito mais que o passo 10.

**Como funciona no fy mode.** As tarefas do plano são pequenas (um comportamento por tarefa), e toda rodada usa um agente novo, que começa de contexto vazio, em vez de um agente só que vai acumulando.

**De onde veio.** A regra de agente novo a cada rodada já era da rotina do autor e também é o padrão do pstack ("fresh subagents by default"). O guia de custo da Anthropic recomenda subagentes para passos volumosos pelo mesmo motivo.

**Explicação pra macaco.** Regra maluca da floresta: a cada viagem, o macaco leva nas costas todas as bananas das viagens anteriores. Na viagem 1 ele carrega 1 banana. Na viagem 10, carrega 10 e cansa. Na viagem 80, carrega 80, e cada viagem custa uma fortuna de esforço.

| Quem busca as 80 bananas | Bananas carregadas no total |
|---|---|
| Um macaco, 80 viagens | 3.240 |
| Dois macacos, 40 viagens cada | 1.640 |

O trabalho é o mesmo e o esforço cai pela metade, porque o segundo macaco começa de costas vazias.

### 2. Pedido com escopo fechado (o mapa)

**O que é.** O pedido que um agente recebe (em inglês, o *brief*) define por onde ele começa. Pedido vago faz o agente explorar o repositório para descobrir onde está o código, e cada passo de exploração entra no contexto acumulado.

**Como funciona no fy mode.** Antes de qualquer agente de teste ou de código, um mapeador, rodando com esforço baixo, escreve o mapa da tarefa num arquivo: os pontos de entrada com assinatura completa, onde ficam os testes vizinhos, o comando para rodar os testes, os arquivos do escopo. Os pedidos seguintes apontam para esse arquivo. O mapa só tem fatos localizáveis, nunca opinião sobre como implementar.

**De onde veio.** A forma do pedido vem do pstack, que manda delegar "com escopo específico: caminhos de arquivo, formato dos dados e critério de sucesso" e passar ponteiros para arquivos em vez de colar conteúdo.

**Explicação pra macaco.** Mande um macaco para uma floresta que ele não conhece e ele gasta a maior parte das viagens só descobrindo onde ficam as bananeiras. Antes de qualquer macaco sair, um macaco batedor desenha o mapa: onde estão as bananeiras, por qual trilha se chega, como se confere a banana.

### 3. Separação de papéis e verificação independente

**O que é.** Quem produz um trabalho não é a pessoa certa para julgá-lo, porque julga com as mesmas suposições que usou para produzir. Em engenharia isso se chama verificação independente (ou segregação de funções). Com agentes há um agravante: o agente que escreve o código e o teste na mesma conversa tende a escrever um teste que confirma o código.

**Como funciona no fy mode.** Três agentes novos por tarefa, que não compartilham contexto. O autor de testes escreve a partir da spec e não vê o código. O implementador recebe os testes prontos e não pode alterá-los. O revisor não viu a implementação nascer e não edita código: só relata o que encontrou. Um bloqueio recusa a edição fora do papel, e uma conferência depois de cada agente mostra o que foi alterado pelo terminal. Isso pega descuido, não quem esconde a mudança de propósito, e tem pontos cegos: arquivo ignorado pelo git, submódulo, repositório dentro do projeto e pasta temporária, entre outros listados na skill. No fim da fase, um auditor que não participou de nenhuma tarefa confere tudo contra a spec.

**De onde veio.** Da rotina do autor, que já trabalhava com "agentes sem contexto" antes deste plugin. O Superpowers usa um desenho próximo (um subagente novo por tarefa e revisão por outro agente).

**Explicação pra macaco.** Pergunte ao macaco que colheu se as bananas estão boas e ele vai dizer que estão todas ótimas. Ele não mente: só olha a banana com os olhos de quem a escolheu. Então são três macacos: um define como é a banana boa sem ter visto a colheita, outro colhe e não pode mudar essa definição, e um terceiro, que não viu nada acontecer, confere.

### 4. Teste antes do código (TDD)

**O que é.** Desenvolvimento guiado por testes, ou TDD (*test-driven development*): primeiro se escreve o teste e se vê ele falhar (vermelho), depois se escreve o código que o faz passar (verde). Ver o teste falhar antes é o que prova que ele testa alguma coisa.

**Como funciona no fy mode.** O teste é escrito a partir da spec, antes do código, e o coordenador roda e confere que ele falha pelo motivo certo. O mesmo teste roda de novo depois do código, e as duas saídas vão para a PR. Teste que falha não é alterado para passar: corrige-se o código. O teste só muda pelas mãos de um autor novo: quando a spec ou a pessoa muda o comportamento esperado, quando o próprio teste contradiz a spec ou usa algo que não existe, ou quando a revisão mostra que ele é fraco ou viola uma regra escrita. Mudança só de aparência (cor, espaço) não tem teste automático: a prova é o print comparado com o mockup. Botão que some ou fica fora de alcance não é só aparência, e tem teste.

**De onde veio.** O TDD é uma prática clássica de engenharia de software, e o Superpowers tem uma skill dedicada a ela. A parte própria do fy mode é juntar o TDD com a separação de papéis: quem escreve o teste não é quem escreve o código.

**Explicação pra macaco.** Se a definição de "banana boa" for escrita depois da colheita, ela vai descrever as bananas que já estão no cesto. Combine antes como é a banana boa.

### 5. Esforço de raciocínio por papel

**O que é.** Os modelos atuais têm um controle chamado esforço de raciocínio (*reasoning effort*): quanto o modelo pensa antes de responder e de agir. Esforço maior gasta mais tokens. Existe também a opção de trocar para um modelo menor e mais barato, mas isso baixa o teto de capacidade.

**Como funciona no fy mode.** Um modelo só, o mais forte de código do fornecedor, em todos os papéis. O que varia é o esforço: baixo para mapear; médio para desenhar casos de teste, implementar, revisar e auditar; alto para escrever teste e para o analista de premissa. O implementador fica no médio porque o teste acusa o erro dele; se o teste falha, a correção sobe um nível.

**De onde veio.** De três fontes. A orientação pública da Anthropic, que recomenda ajustar o esforço antes de trocar de modelo e indica esforço baixo para subagentes de tarefas simples. O pstack, que usa o mesmo modelo em todos os papéis variando o nível. E a evidência de que trocar o revisor por um modelo mais barato custa em bugs não encontrados, que é o motivo de o fy mode não trocar de modelo: num [teste público da CodeRabbit](https://coderabbit.ai/blog/sonnet-5-5-model-review) com 13 casos difíceis de bug conhecido, o modelo intermediário achou 6 e o modelo forte achou de 8 a 10 (o próprio post avisa que 13 casos mostram direção, não decidem). Os níveis por papel são ponto de partida.

**Explicação pra macaco.** Achar a bananeira não exige a mesma concentração que escolher as bananas maduras. Pagar concentração máxima para todos é desperdício, e trocar por um macaco mais fraco para economizar faz banana ruim passar.

### 6. Limite de tentativas e teste da premissa

**O que é.** Quando duas correções seguidas falham no mesmo ponto, o mais provável é que as duas partam de uma suposição errada (a premissa). Insistir numa terceira correção com a mesma suposição repete o erro. Em sistemas isso se parece com um disjuntor (*circuit breaker*): depois de falhas repetidas, para-se de tentar e investiga-se a causa.

**Como funciona no fy mode.** O mesmo teste continua vermelho depois de duas correções: a terceira não acontece. Um agente novo, o analista de premissa, recebe a spec, o teste e a saída, e devolve um veredito: a spec está ambígua (a pessoa decide), o teste está errado (autor de testes novo), a tarefa é grande demais (divide-se no plano) ou, em bug, a causa está errada (volta-se à investigação). Pressa não suspende o freio.

**De onde veio.** Do princípio "Attack the Premise" do pstack: quando duas ou mais correções que compartilham uma premissa falham, escreva a premissa e teste-a antes de tentar outra correção. O limite de duas rodadas já era da rotina do autor; faltava dizer o que fazer ao atingi-lo.

**Explicação pra macaco.** Se dois macacos foram à mesma árvore e voltaram com a fruta errada, o problema provavelmente não é o macaco. Talvez a árvore não seja uma bananeira, ou a descrição da banana esteja errada. Não mande o terceiro: mande alguém conferir a árvore.

### 7. Triagem de achados da revisão

**O que é.** O que um revisor aponta é uma suspeita, não um fato. Ele pode ter achado uma falha real, ou pode ter suposto uma falha que não existe. Triagem é o passo que separa uma coisa da outra antes de alguém mexer no código.

**Como funciona no fy mode.** O revisor não edita nada: relata cada achado com arquivo, linha e evidência, e classifica. Cada classe tem a sua prova:

| Classe | Como se confirma | Se confirmar |
|---|---|---|
| Comportamento (o código faz diferente da spec) | Um autor de testes novo escreve o teste a partir da spec. Se o teste falha, a falha é real. Se passa, o achado não procede | Implementador novo corrige |
| Regra escrita (viola uma regra do projeto) | O coordenador confere que a regra existe no arquivo citado e que a violação está na linha citada | Fica registrado em arquivo; implementador novo corrige |
| Visual (a tela está diferente do mockup) | O coordenador compara o print com o mockup | Implementador novo corrige |
| Opinião (sem spec nem regra que sustente) | Não abre rodada | Fica anotada para o auditor da fase; a que ele disser que procede vai para a pessoa decidir. Em bug e ajuste pequeno, vai para o relatório como opcional |

São no máximo duas revisões por tarefa. Na segunda, só erro de comportamento ou visual abre correção. Depois dela, a prova daquele erro (teste ou print) precisa passar, e o relatório avisa.

Nenhum achado é passado como recado de um agente para outro: ele entra num arquivo, e o próximo agente lê o arquivo.

**A sua parte.** Essas provas pegam o revisor que supôs errado sobre o código. Elas não pegam o caso em que o revisor leu a spec de um jeito e você queria outro. Por isso:

- quando confirmar um achado depende de saber se o comportamento é o esperado e a spec não responde ao pé da letra, o método para e pergunta a você antes de qualquer correção;
- no relatório de cada fase vêm todos os achados da revisão, com a classe, o resultado da prova e o que foi feito. Leia a lista. Se algo foi tratado como erro e era o comportamento que você queria, diga: a spec é corrigida e o teste muda junto.

**De onde veio.** Da rotina do autor ("o que o revisor encontra não vai como recado para ninguém") e da orientação dele de que o revisor apenas sugere e a falha precisa ser verificada. O pstack tem regra parecida para comentários de revisão automática: julgar cada um pelo mérito. A classe "regra escrita" foi criada aqui, porque esse tipo de achado não vira teste e antes não tinha caminho.

**Explicação pra macaco.** O macaco conferente diz "acho que esta banana está estragada". Ninguém joga a banana fora por isso, nem manda outro macaco colher de novo. Primeiro abre-se a banana. E a reclamação vai para o caderno, não de boca em boca, porque recado passado de macaco em macaco chega distorcido.

### 8. Teste de aceitação manual

**O que é.** Teste de aceitação é a verificação de que a entrega faz o que a pessoa queria, feita por onde o usuário usa (a tela, a requisição, o comando). O teste automático prova que o código faz o que a spec diz. Ele não prova que a spec estava certa, nem que as peças funcionam juntas no ambiente de verdade.

**Como funciona no fy mode.** Na consolidação da spec, a IA sugere testes manuais e a pessoa corta o que não for necessário. A IA sugere no máximo cinco por fase, e cada um explica por que um teste automático não prova aquilo; o que dá para automatizar vira teste automático. A pessoa pode acrescentar os que quiser. Eles rodam no fim da fase: a IA executa o que for requisição, comando ou navegador automatizado, e a pessoa executa o que exige olho humano. Se um falhar no comportamento, primeiro um agente escreve o teste automático que reproduz a falha, e só depois outro corrige.

**De onde veio.** A ideia de discutir os testes manuais na consolidação da spec é do autor. Três agentes especialistas (qualidade, custo e advogado do diabo) avaliaram a proposta e recomendaram adotar com o limite de cinco sugestões e a execução no fim da fase. O passo de provar na superfície real vem do princípio "Prove It Works" do pstack: verificar contra a coisa real, não contra um substituto.

**Explicação pra macaco.** A banana pode passar em todas as conferências (cor certa, tamanho certo, sem mancha) e ainda assim estar sem gosto. Todos os macacos conferiram a mesma lista; se a lista estava errada, ninguém percebe. Só quem come descobre. Prove a banana antes de mandar para o mercado.

## Como funciona por dentro

```
spec + plano
    │
    ├─ painel de testes ──► a IA escolhe os testes essenciais
    │                        └─► a pessoa vê só: dúvidas, o que o usuário vê, testes manuais
    │
    └─ por tarefa:
         mapeador ──► autor de testes ──► implementador ──► revisor ──► commit
                      (não vê o código)   (não muda o teste)  (agente novo)
    │
    └─ fim da fase: testes manuais onde o usuário usa ──► auditor ──► relatório
```

Há três roteiros, para a tarefa pequena não pagar o processo da grande:

| Roteiro | Quando | Agentes |
|---|---|---|
| Funcionalidade | Tem spec e plano | Painel, mapeador, autor de testes, implementador, revisor, auditor |
| Bug | Algo funcionava e parou. Tem causa provada, spec curta e plano curto | Mapeador, autor de testes, implementador, revisor |
| Ajuste pequeno | Um arquivo, sem regra de negócio nova | Mapeador, autor de testes, implementador, revisor |

Os papéis continuam separados até no ajuste pequeno. É a opção mais cara, e é de propósito: um agente que escreve o teste e o código leva o mesmo engano para os dois, e o engano só aparece depois, como rodada de correção. O que o ajuste pequeno dispensa é o painel e o auditor.

O método para e pergunta à pessoa em: regra de negócio, texto que o usuário vê, mudança em fluxo existente, mockup e push. Para também quando trava: causa errada, erro que não se reproduz ou diferença visual que resiste a duas correções.

### Mudança visual

Mudança visual não começa sem mockup aprovado, feito com o design system do projeto. O print da tela é tirado antes e depois, e o "depois" é comparado com o mockup antes da revisão. Só a troca de texto e o bug que devolve a tela ao que já era dispensam o mockup, mas não os prints.

### Antes do push e na PR

Antes de pedir o push, a IA mostra até cinco trechos de risco do código: o que grava ou apaga dados, envia mensagem, roda em fila ou mexe em permissão. Cada um vem com a regra que cumpre e o teste que prova. A pessoa lê e autoriza.

A PR leva a causa ou o que foi construído, as saídas do teste antes e depois, e os prints quando algo visível mudou. As branches são as que as regras do projeto mandam.

O método completo está em [`skills/planejamento/SKILL.md`](skills/planejamento/SKILL.md) e [`skills/fy-mode/SKILL.md`](skills/fy-mode/SKILL.md).

## Instalar

No Claude Code:

```
/plugin marketplace add fyalmeida/fy-mode
/plugin install fy-mode@fy-mode
```

Precisa de `python3` na máquina e de um projeto com git e pelo menos um commit: é assim que o método confere o que cada agente alterou.

Depois, numa conversa:

- `/fy-mode:planejamento` para tirar dúvida, investigar, discutir e planejar;
- `/fy-mode:fy-mode` para desenvolver o que já foi planejado.

## Outras ferramentas

O método fala em níveis (modelo forte; esforço baixo, médio e alto), não em marcas. A tradução por fornecedor está em [`skills/fy-mode/referencias/niveis.md`](skills/fy-mode/referencias/niveis.md).

- **Claude Code:** os agentes em `agents/` já trazem modelo e esforço.
- **Outras (Codex, Cursor, Gemini CLI):** não testado. Clone o repositório inteiro e aponte a ferramenta para `skills/planejamento` e `skills/fy-mode`. Sem os agentes prontos, a skill manda usar um agente genérico que lê o arquivo do papel em `agents/`. Se testar, mande a tradução por pull request.

## Licença

MIT. Veja [`LICENSE`](LICENSE).

## Créditos

Criado por Fabricio Almeida ([@fyalmeida](https://github.com/fyalmeida)).

- O roteiro por tipo de tarefa, o pedido com escopo fechado, "atacar a premissa" e a prova na superfície real vêm do [pstack](https://github.com/cursor/plugins), de Lauren Tan.
- A disciplina de teste antes do código e de revisão por agente novo deve muito ao [Superpowers](https://github.com/obra/superpowers), de Jesse Vincent.
- Leonardo Martins ajudou na criação da skill de planejamento.
- O jeito de entender, investigar e discutir antes de construir tem ideias de Matt Pocock, do Compound Engineering, do pstack e do Superpowers.
