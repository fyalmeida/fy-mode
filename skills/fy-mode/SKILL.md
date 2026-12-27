---
name: fy-mode
description: Usar para escrever teste, código e revisão coordenando subagentes, depois do planejamento, quando já houver spec e plano aprovados (funcionalidade), causa provada e caminho escolhido (bug) ou ajuste pequeno já entendido; quando for escrever o pedido de um mapeador, autor de testes, implementador, revisor, auditor ou avaliador de tela; quando uma correção falhar de novo no mesmo teste; quando um revisor apontar algo que não vira teste; ou quando o usuário pedir fy mode ou /fy-mode.
---

# fy mode

Desenvolvimento com agentes em papéis separados: um escreve a prova sem ver a resposta, outro responde sem poder mudar a prova, um terceiro confere. Ninguém confere o próprio trabalho.

Você é o coordenador. Você não escreve teste nem código da tarefa: escolhe o roteiro, escreve os pedidos, roda os testes e confere o que volta.

## Regras que não mudam

Valem em todo roteiro, inclusive no ajuste pequeno:

1. O teste nasce antes do código, escrito por um autor que não vê o código, e é visto falhando antes de o código mudar. Única exceção: mudança só de aparência, explicada em "Mudança visual".
2. O implementador não altera teste. Se um teste parecer contradizer a spec, ele para e avisa.
3. Teste falhou: corrige-se o código. O teste só muda pelas mãos de um autor de testes novo, e só em três casos: a spec ou a pessoa mudou o comportamento esperado, e aí o teste muda antes do código; o próprio teste está errado, conforme "Teste errado"; ou há um problema confirmado no teste (fraco, fora de uma regra escrita ou com erro novo de lint ou de tipos).
4. Toda rodada é um agente novo. Nenhum agente é reaproveitado na mesma tarefa, nem para correção.
5. O pedido a um agente não leva resumo, conclusão nem dica do coordenador. Decisão entra na spec ou no plano, e o agente lê de lá.
6. Commit só com os testes da tarefa verdes, os testes afetados sem falha nova e, se o projeto tem lint ou tipos, com a saída deles de depois da mudança guardada, sem erro novo. Um commit por tarefa, incluindo as correções feitas antes dele. Correção feita depois do commit da tarefa sai em commit próprio. Push só com autorização explícita da pessoa.
7. Testes rodam em ambiente isolado, nunca contra banco real, um processo de teste por vez.
8. Cada agente altera só os arquivos do próprio papel, e papéis diferentes não rodam ao mesmo tempo na mesma pasta de trabalho.
9. O mesmo teste roda antes e depois do código: falhando antes, passando depois. Guarde as duas saídas. Em mudança só de aparência, a prova são os prints.
10. Mudança visual não começa sem mockup aprovado e avaliado.

## Antes do roteiro

Confira se o que a tarefa precisa já existe em arquivo:

| Tarefa | Precisa existir |
|---|---|
| Funcionalidade | Spec e plano aprovados |
| Bug | `esperado.md`, `causa.md`, `plano.md` e a prova do erro |
| Qualquer mudança visual | Mockup aprovado e `mockup/avaliacao.md`, salvo as duas exceções de "Mudança visual" |

**Faltou algo: não investigue nem discuta por aqui.** Abra agora a skill `fy-mode:planejamento` e volte quando ela terminar. Se ela não estiver disponível, leia `../planejamento/SKILL.md`, ao lado desta pasta.

**Mais de um repositório:** antes de criar a primeira branch do trabalho, siga "PRs ligadas", em `referencias/pedidos.md`. O nome é o mesmo em todos.

## Escolha o roteiro

| A tarefa é | Roteiro |
|---|---|
| Funcionalidade com spec e plano de tarefas | `roteiros/feature.md` |
| Algo que funcionava e parou, ou comportamento diferente do combinado | `roteiros/bug.md` |
| Mudança que atende às quatro condições abaixo | `roteiros/ajuste-pequeno.md` |

As quatro condições do ajuste pequeno: mexe em um arquivo só de código (o arquivo de teste não conta); não cria regra de negócio; não tem migração; todo texto que o usuário vê na mudança foi dado pela pessoa, palavra por palavra.

Funcionalidade nova sem spec e plano não tem roteiro aqui: a spec e o plano vêm primeiro.

Em dúvida entre dois roteiros, use o mais completo. Abra o roteiro e copie os passos dele para a lista de tarefas antes de começar.

## Papéis e esforço de raciocínio

Um modelo só, o mais forte de código do fornecedor, em todos os papéis. O que muda é o esforço de raciocínio.

| Papel | Julga? | Esforço |
|---|---|---|
| Mapeador | não | baixo |
| Especialista de testes (painel) | sim | médio |
| Autor de testes | sim | alto |
| Implementador | não | médio |
| Revisor | sim | médio |
| Auditor de fase | sim | médio |
| Analista de premissa | sim | alto |
| Avaliador de tela (mockup) | sim | médio |

O implementador começa no médio porque o teste acusa o erro dele. O autor de testes fica no alto porque teste fraco passa sem ninguém perceber. O analista fica no alto porque só entra depois de duas falhas.

Correção depois de teste vermelho roda um nível acima do nível normal do papel, na primeira e na segunda correção. Correção de achado de revisor roda no nível normal do papel. Para subir o nível de um agente do plugin, passe o esforço na chamada. A tradução desses níveis para cada fornecedor está em `referencias/niveis.md`.

No Claude Code, com o plugin instalado, os agentes já trazem o nível certo. O nome é `fy-mode:<papel>`, com o nome do arquivo em `agents/`, como `fy-mode:avaliador-de-tela`.

Se esses agentes não aparecerem entre os disponíveis, use um agente genérico: passe o esforço da tabela na chamada e comece o pedido com `Leia <caminho absoluto de agents/<papel>.md> antes de qualquer coisa.` A pasta `agents/` fica na raiz do repositório, dois níveis acima deste arquivo.

## Cada agente no seu papel

| Papel | Pode alterar |
|---|---|
| Mapeador | Só o mapa da tarefa dele |
| Autor de testes | Só testes, dados de teste (fábricas, fixtures) e configuração de teste |
| Implementador | Código e a documentação que a tarefa pede. Nunca testes, dados ou configuração de teste, spec, plano, mockup, mapa ou catálogo |
| Especialista, avaliador de tela, revisor, auditor e analista | Nada |

Três proteções garantem isso:

1. **Bloqueio.** Com o plugin instalado, a edição fora do papel é recusada na hora.
2. **Conferência.** O bloqueio não vê o que é alterado por comando no terminal. Por isso, em todo agente lançado:
   - antes, tire a foto do projeto: `python3 <plugin>/scripts/papeis.py foto <projeto> <pasta-nova-fora-do-projeto>`
   - depois, confira: `python3 <plugin>/scripts/papeis.py conferir <papel> <pasta>`

   `<plugin>` é a raiz do plugin, dois níveis acima deste arquivo. Agentes lançados juntos no mesmo papel dividem uma foto só. Entre a foto e a conferência, não grave nada no projeto: a mudança seria cobrada do agente.

   O script reconhece spec, plano, mockup e testes pelo nome e pela pasta. Quando o nome engana, crie um `.fy-mode.json` na raiz do projeto, que vale para o bloqueio e para a conferência. Exemplo: `{"codigo": ["app/temporal/test_*.py"], "testes": ["apoio/*"], "documentos": ["docs/checkout.md"]}`. Confira o arquivo antes de declarar e conte no relatório. Nenhum agente altera essa configuração.

   **O que a conferência não enxerga:** arquivo ignorado pelo git, submódulo, outro repositório dentro do projeto, pasta temporária fora do projeto e configuração de teste dentro de um arquivo comum (`package.json`, `pyproject.toml`). Ela pega descuido, não quem esconde a mudança de propósito. Leia a lista de arquivos que ela mostra: o mapeador só pode ter mudado o mapa da tarefa dele. Se a spec, o mockup ou os testes estiverem num lugar que ela não enxerga, guarde uma cópia antes e compare à mão.
3. **Saída honesta.** O agente que não consegue cumprir a tarefa dentro do papel para e diz o que falta. Isso é resposta válida, não falha.

**Violação:** recuse o trabalho, devolva os arquivos ao que eram e lance um agente novo. O script não desfaz nada: ele mostra onde está o conteúdo de antes de cada arquivo. Devolva um arquivo por vez, só os listados como violação, e guarde uma cópia do que está lá fora do projeto antes de trocar. Se uma pasta virou link ou arquivo, ou se o histórico do git mudou, entenda o que houve antes de mexer. Depois, confira de novo. Se o que houve foi erro de classificação do script, não recuse o trabalho: ajuste o `.fy-mode.json`. A violação também vai para o relatório.

Na mesma pasta só rodam juntos agentes do mesmo papel que não escrevem no mesmo arquivo: os especialistas do painel, os avaliadores de tela e os mapeadores, cada um no próprio mapa. Tarefas em paralelo só com uma pasta de trabalho separada para cada uma (`git worktree`). Antes do commit, confira que todo arquivo alterado pertence à tarefa.

## O mapa vem antes do trabalho

Antes de qualquer autor de testes ou implementador, um mapeador escreve o mapa da tarefa em arquivo. O formato do mapa e o que cada papel pode ler dele estão em `referencias/pedidos.md`.

O autor de testes respondeu "falta no mapa": escreva o que falta na seção "Não encontrado" do mapa, lance um mapeador novo para completar e depois um autor de testes novo. Faltou de novo: o plano está incompleto. Corrija o plano ou pergunte à pessoa.

## O pedido

Leia `referencias/pedidos.md` antes de escrever qualquer pedido.

## Freio de rodadas

O mesmo teste continua vermelho depois de duas correções (a implementação original não conta como correção): a terceira correção não acontece. Lance um `analista-de-premissa` novo. Ele devolve um destes vereditos:

| Veredito | O que fazer |
|---|---|
| Spec ambígua ou incompleta | Pare e leve a dúvida à pessoa. A resposta entra na spec. |
| Teste errado (contradiz a spec ou usa interface que não existe) | Siga "Teste errado", abaixo. |
| Tarefa grande demais | Divida a tarefa no plano e recomece pelas partes. |
| Correção incompleta (só em bug) | A causa está certa, mas falta cobrir um caso. Registre o caso em `achados.md` e lance um autor de testes novo. |
| Causa errada (só em bug) | Volte à investigação. A causa nova e o caminho passam pela pessoa. |

Pressa não suspende o freio: diga à pessoa por que a terceira correção tende a falhar e lance o analista na hora. Se, sabendo disso, a pessoa mandar corrigir de novo, a decisão é dela e vai para o relatório.

Ajuste pequeno não tem spec nem plano: a resposta da pessoa entra no `pedido.md`. Se a tarefa for grande demais, ela deixou de ser ajuste pequeno; volte ao planejamento.

## Teste errado

Quem aponta é o implementador ou o analista de premissa. Abra o teste e o trecho citado e confira:

- **O teste contradiz a spec ao pé da letra, ou usa uma interface que não existe:** registre o caso no catálogo, com o trecho da spec, e lance um autor de testes novo. Em bug e ajuste pequeno, registre em `achados.md`.
- **Só dá para saber interpretando a spec:** a pessoa decide, e a resposta entra na spec antes de o teste mudar.
- **O teste está certo:** implementador novo.

## Achados do revisor

O revisor relata e classifica. Todo achado é uma suspeita até ser confirmado, e cada classe tem a sua prova. Só a prova muda a classe de um achado: você não rebaixa um achado por achar que ele não importa. Nenhum achado vai como recado para outro agente: ele entra num arquivo, e o próximo agente lê o arquivo.

| Classe | Critério | Onde entra | Como se confirma e quem resolve |
|---|---|---|---|
| Comportamento | O código faz algo diferente da spec | No catálogo de testes da tarefa, como caso novo, citando o trecho da spec. Em bug e ajuste pequeno, em `achados.md` | Autor de testes novo escreve o teste a partir da spec. Teste falha: a falha é real, e um implementador novo corrige. Teste passa: o achado não procede, e o teste fica |
| Regra escrita | Viola uma regra que está num arquivo do projeto (convenção, arquitetura, duplicação proibida) ou "Comentários no código", abaixo | Em `conformidade.md`, citando a regra (arquivo e seção) e a violação (`arquivo:linha`). Violação dentro de um teste vai no catálogo ou no `achados.md` | Você abre os dois trechos citados e confere que a regra existe e que a violação está lá. Confere: siga "Regra violada", abaixo. Não confere: vai ao relatório como "não procede", e só vira opinião se cumprir o critério dela |
| Visual | A tela está diferente do mockup aprovado ou, sem mockup, da imagem de referência | No arquivo `saidas/visual-<n>.md`, com o print, o mockup e a diferença | Você abre o print e o mockup e confere. Confere: implementador novo corrige e o print é tirado de novo |
| Opinião | A spec não fala do caso, nenhuma regra escrita o cobre, e o revisor diz o que pode dar errado, em que situação e quem percebe | Em `opinioes.md`. Em bug e ajuste pequeno, no relatório, como opcional | Não abre rodada. O auditor avalia, e a que procede vai para o relatório. A pessoa decide. Siga "Opinião", em `referencias/pedidos.md` |

Opinião sem esses dados não conta como achado: não entra em arquivo nem no relatório.

**Teste fraco** (passaria com a funcionalidade errada) é achado de comportamento: um autor de testes novo reforça o teste. Passou, o teste reforçado fica. Falhou, implementador novo corrige.

**Regra violada.** Confirmada, é sempre corrigida, na primeira e na segunda revisão: por um implementador novo ou, se está num teste, por um autor de testes novo. Só há duas exceções:

- **Já existia, e a tarefa não mexeu nela** (compare com o commit base): marque "já existia" onde você a registrou e leve ao relatório. Não corrija; a tarefa segue. Se é falha de acesso, siga "Teste de acesso", abaixo.
- **Corrigir exige mudar a spec ou crescer além da tarefa:** pare e pergunte à pessoa antes de qualquer correção, mostrando a regra e o que está em conflito com ela. A resposta entra na spec; em bug, no `esperado.md`; em ajuste pequeno, no `pedido.md`.

O autor de testes lê o catálogo e o `achados.md`: neles entra só o comportamento, com o trecho da spec e um exemplo, nunca o código nem a causa.

Se a spec trata do caso, mas não responde ao pé da letra se o comportamento é o esperado, pare e pergunte à pessoa antes de qualquer correção. O revisor pode ter lido a spec de um jeito e a pessoa querer outro.

Os achados de um mesmo revisor são resolvidos numa rodada só: um autor de testes novo para os casos de comportamento e um implementador novo para tudo.

Caso novo no catálogo que sai da spec ao pé da letra não vai para a pessoa.

**São no máximo duas revisões completas por tarefa:**

1. Revisão 1. Se o código não precisou mudar, siga para o commit, com os testes novos que passaram.
2. O código mudou: revisão 2, com um revisor novo.
3. Na segunda, achado confirmado de comportamento, de regra escrita ou visual também abre correção. Opinião não abre.
4. Não há terceira revisão: a correção da segunda segue a seção abaixo.

## Conferência da última correção

Correção feita depois da segunda revisão, ou nascida de teste adiado, de troca, da auditoria ou do teste manual, só vai para o commit depois da conferência, mesmo quando só o teste mudou.

1. **Antes:** os testes da tarefa e o do achado passam, e os afetados não têm falha nova; no visual, o print novo está igual ao mockup; em regra escrita, você viu que a violação sumiu.
2. **Conferência:** um revisor novo olha só a correção. Não conta como revisão. Use o "Pedido da conferência", de `referencias/pedidos.md`.
3. **Resposta boa:** commit. **Resposta ruim:** não lance outra correção; pare e mostre à pessoa o que falta, com uma recomendação. Se ela mandar corrigir, vem outra conferência.

## Testes afetados

Os testes que a mudança pode quebrar rodam nos três roteiros antes do autor de testes e de novo antes do commit. Siga "Testes afetados", em `referencias/pedidos.md`.

## Teste de acesso

Vale quando a tarefa mexe em rota, permissão, dado pessoal, arquivo enviado ou integração. Siga "Teste de acesso", em `referencias/pedidos.md`.

Falha de acesso que já existia não é achado da tarefa: avise a pessoa na hora e siga a mesma seção.

## Trocas no código

Troca é um erro proposital no código, para ver se um teste percebe. Vale só para código que grava, apaga, envia mensagem ou mexe em permissão.

Depois dos commits e dos testes adiados, aplique todas numa cópia separada, nunca na pasta de trabalho, e reforce o teste fraco. Siga "Trocas no código", em `referencias/pedidos.md`.

## Comentários no código

Comentário do trecho mudado que descreve algo que o código não faz é regra escrita violada. A regra citada é esta seção; confirme abrindo o comentário e o código. Corrige-se o comentário; se é o código que contraria a spec, o achado é de comportamento. Se o projeto tem regra própria de comentários, vale a dele no que ela diz.

## Requisito não atendido na auditoria

"Não atendido" também é suspeita. Registre a regra no catálogo, como caso novo, e um autor de testes novo escreve o teste dela. O teste passa: o requisito está atendido, e o teste fica. O teste falha: implementador novo corrige. Nos dois casos vem a "Conferência da última correção"; se o código mudou, um auditor novo confere depois só aquela regra. Requisito visual ou que não vira teste é confirmado por você, com a evidência citada pelo auditor.

Regra do projeto violada, achada pelo auditor: registre, confirme e trate como em "Achados do revisor", inclusive as exceções de "Regra violada". A correção passa pela mesma conferência.

## Mudança visual

Não comece sem o mockup aprovado e avaliado. Se faltar algo, volte ao planejamento.

Se a pessoa mudar o mockup no meio, siga "Se a spec mudar no meio", em `../planejamento/SKILL.md`, antes do código. A tela pronta é só comparada com o mockup: não chame o avaliador de tela para ela.

- **Print antes:** tire antes de qualquer mudança no código. Tela nova não tem "antes".
- **Print depois:** mesma tela, mesmos dados, mesmo tamanho de janela.
- **Comparação:** assim que os testes passarem, e antes do revisor, compare o print com o mockup, na aparência e no funcionamento. Diferença é erro: registre em `saidas/visual-<n>.md`, lance um implementador novo e tire o print de novo. A mesma diferença continua depois de duas correções: pare e mostre à pessoa.
- **Correção que mexe na tela:** pede print novo.

**Mudança só de aparência** (cor, espaço, alinhamento, tamanho) não tem teste automático nem autor de testes: um teste que confere cor ou margem repete o código e não prova nada. A prova é o print: antes, diferente do mockup; depois, igual. Mapeador, implementador, revisor e os testes que já existem continuam. Se a mudança também altera o que a tela faz, essa parte tem teste.

**Botão, campo ou informação que some, fica coberto ou fora de alcance não é só aparência:** é comportamento, e tem teste. Se o ambiente de teste do projeto não desenha a tela (jsdom, por exemplo), ele não enxerga elemento coberto ou fora de alcance: prove isso num navegador real e guarde a evidência.

Dispensam mockup e avaliação, mas não os prints: a troca só de texto e o bug que devolve a tela ao visual que já existia. Nesse bug, a comparação é com a imagem de referência, `saidas/referencia.png`. Na troca de texto, a comparação é com o texto que a pessoa deu, palavra por palavra, e nada mais pode ter mudado na tela.

Os prints usam dados de teste, nunca de cliente.

## A pessoa decide

Pare e pergunte só nestes casos: dúvida de regra de negócio (inclusive quem pode acessar), texto que o usuário vê, mudança em fluxo que já existe, mockup, push e PR. Pare também quando este método mandar voltar à pessoa: causa errada, erro que não se reproduz, regra do projeto que só se cumpre mudando a spec ou crescendo além da tarefa, conferência com resposta ruim, ou diferença visual, erro de lint ou de tipos que resiste a duas correções. Respondido, siga sem pedir confirmação de novo.

Toda recomendação à pessoa, inclusive em arquivo ou sugestão de teste manual, leva selo de origem (📚, 🔎 ou 💭). Antes de recomendar, leia "De onde vem a recomendação", em `../planejamento/SKILL.md`.

**Testes: o que você decide e o que a pessoa aprova.** Você escolhe sozinho os testes essenciais de cada tarefa e roda lint, tipos e testes afetados, conforme `referencias/pedidos.md`. A pessoa não aprova essa lista: ela não tem como julgar uma lista técnica. Leve à pessoa, uma vez por fase, só três coisas: os casos com dúvida sobre o comportamento esperado, os casos sobre o que o usuário vê (tela, texto, mensagem) e os testes manuais. O passo 3 de `roteiros/feature.md` diz como.

## Testes manuais

Teste manual é para o que o teste automático não prova: as peças funcionando juntas de verdade, a tela e o texto como o usuário vê, o serviço de terceiro real, e a pergunta "era isso mesmo que eu queria?".

- **Quem sugere e quem decide.** A IA sugere na consolidação da spec; a pessoa corta o que não for necessário. Zero itens é uma resposta válida.
- **Limite.** Só o que não dá para automatizar. O resto vira caso do catálogo.
- **Quando roda.** No fim da fase, no passo 13 de `roteiros/feature.md`, que diz quem executa cada item. O que não rodou ali segue "Teste manual pendente", de `referencias/pedidos.md`.
- **Se falhar.** Comportamento errado entra no catálogo: um autor de testes novo escreve o teste automático que falha, e um implementador novo corrige. Diferença só de aparência segue "Mudança visual". A correção passa pela "Conferência da última correção" e tem commit próprio, e o teste manual é repetido. Nada é consertado à mão.

O limite e o formato dos itens estão em `referencias/pedidos.md`.

## Repetição vira script

Instrução que você escreve pela segunda vez em pedidos (montar o ambiente, rodar os testes da tarefa) vira um script no projeto. O mapa passa a apontar para o script.

## Relatório

A cada fase concluída, informe por tarefa: ✅ feito, 🔄 em andamento, ⬜ falta, com os testes que rodaram e o resultado de cada um. Diga também o que não foi verificado e tudo o que o passo do relatório, no roteiro, pede.

O relatório traz também todos os achados dos revisores da fase, um por linha, em linguagem clara: o que o revisor apontou, a classe, o resultado da prova (confirmado ou não procede) e o que foi feito. A pessoa lê essa lista para conferir se algum comportamento tratado como erro era o esperado. Se era, a spec é corrigida primeiro, e um autor de testes novo ajusta o teste antes de o código mudar.

## Antes de pedir o push

Mostre à pessoa até cinco trechos de risco do código que mudou, não dos testes: o que grava ou apaga dados, envia mensagem, roda em fila ou mexe em permissão. Em cada um:

- a regra da spec que ele cumpre;
- `arquivo:linha`;
- o que mudou, em linguagem simples;
- o teste que prova.

Regra da spec sem código ou sem teste aparece como falta. Se nenhum trecho for de risco, diga isso em uma linha. A pessoa lê e autoriza o push.

**Teste manual pendente**, só em funcionalidade: na mesma mensagem, mostre cada teste manual sem "passou" das fases que vão subir, com o que ele provaria, por que não rodou e o risco de subir sem ele. O push espera a resposta sobre cada um. Siga a seção com esse nome, em `referencias/pedidos.md`.

## Publicar a PR

As branches de destino e a ordem são as que as regras do projeto mandam. Se o projeto não diz, pergunte; só a ordem entre repositórios você define. Push e PR só com o ok da pessoa naquele momento, dizendo quais branches.

**PRs em mais de um repositório:** depois de abrir todas, acrescente à descrição de cada uma o link das outras do mesmo ambiente e a ordem de subida com o motivo, ou que ela pode subir sozinha. O ok para abri-las cobre essa edição. Siga "PRs ligadas", em `referencias/pedidos.md`.

Quando a mesma correção vai para mais de uma branch, rode os testes da tarefa em cada uma antes de publicar: o código em volta pode ser diferente.

A PR traz:

- o que estava errado e a causa, ou o que foi construído;
- o que mudou;
- as duas saídas do teste, antes e depois;
- os prints antes e depois, se algo visível mudou (tela, alerta, texto);
- o que não foi verificado, inclusive os testes manuais aceitos sem rodar e os "depois de publicar", com o ambiente.

No GitHub, `gh pr create --attach ./antes.png --attach ./depois.png` anexa os prints sem colocá-los no repositório. Confira na PR publicada que eles aparecem.
