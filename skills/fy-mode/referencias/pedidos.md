# Pedidos e mapa

- [As seis partes de todo pedido](#as-seis-partes-de-todo-pedido)
- [O que cada papel recebe](#o-que-cada-papel-recebe)
- [Pode nascer passando](#pode-nascer-passando)
- [Pedido da conferência](#pedido-da-conferência)
- [Pedido do avaliador de tela](#pedido-do-avaliador-de-tela)
- [Onde ficam os arquivos](#onde-ficam-os-arquivos)
- [Lint e tipos](#lint-e-tipos)
- [Testes afetados](#testes-afetados)
- [Teste de acesso](#teste-de-acesso)
- [Trocas no código](#trocas-no-código)
- [Opinião](#opinião)
- [Formato do teste manual](#formato-do-teste-manual)
- [Prova velha](#prova-velha)
- [Teste manual pendente](#teste-manual-pendente)
- [PRs ligadas](#prs-ligadas)
- [Formato do mapa](#formato-do-mapa)
- [Formato da resposta por papel](#formato-da-resposta-por-papel)

## As seis partes de todo pedido

Todo pedido a um agente tem estas partes, nesta ordem, e mais nada:

1. **Papel.** Uma linha: qual papel e qual tarefa (id do plano).
2. **Spec e plano.** Os caminhos dos arquivos e o id da tarefa. O agente lê de lá. Em bug, os caminhos de `esperado.md` e `plano.md`. Em ajuste pequeno, o caminho de `pedido.md`.
3. **Mapa.** O caminho do arquivo do mapa e quais seções o papel pode ler. Para o mapeador, onde escrever o mapa e o caminho absoluto deste arquivo, que tem o "Formato do mapa".
4. **Arquivos do papel.** Para o mapeador, o caminho absoluto de todos os arquivos de regras que valem para o projeto, inclusive os que ficam fora do git. Arquivo fora do git não aparece num worktree: use o caminho de onde ele existe de verdade. Para o implementador e o revisor, os caminhos dos testes da tarefa, as imagens do mockup se a mudança for visual e, em bug, o caminho de `causa.md`. Para o revisor de mudança visual, também o print do "depois". Para o analista de premissa, em bug, também `causa.md`. Para o implementador de uma correção, também o arquivo com a saída dos testes vermelhos, o `achados.md`, o `conformidade.md` ou o `saidas/visual-<n>.md` que originou a correção; em erro de lint ou de tipos, as saídas de antes e de depois. Para todo implementador, a saída de antes dos testes afetados e, se houver, os testes de tarefa anterior que você acrescentou ao grupo 1, com o caminho, o comando e o aviso de que ele também os roda; se o grupo 2 roda em paralelo, também o que "Tentativa em paralelo" manda. Para o autor de testes chamado por um achado em bug ou ajuste pequeno, o `achados.md`. Para o revisor e o auditor, a referência do que mudou: as mudanças ainda não commitadas em relação ao commit base, ou o commit.
5. **Critério de pronto.** O que precisa ser verdade para o trabalho estar feito, em termos que o agente consegue conferir.
6. **Formato da resposta.** Copiado da seção do papel, abaixo.

O pedido aponta para arquivos. Ele não cola trecho de spec, não resume a tarefa com as suas palavras e não diz o que você espera encontrar.

Na conferência da última correção e na avaliação do mockup, as seis partes levam só o que está em "Pedido da conferência" e em "Pedido do avaliador de tela", abaixo.

## O que cada papel recebe

| Papel | Recebe | Seções do mapa |
|---|---|---|
| Mapeador | Spec, plano, id da tarefa, caminhos dos arquivos de regras do projeto. Nunca `causa.md` | escreve o mapa |
| Especialista de testes | Spec e plano, mais a lente dele | nenhuma |
| Autor de testes | Spec, plano, catálogo de testes da tarefa; em bug e ajuste pequeno, `achados.md`, se houver | Contratos, Testes |
| Implementador | Spec, plano, testes prontos, saída de antes dos testes afetados, testes de tarefa anterior acrescentados ao grupo 1, comando do grupo 2 em paralelo, se for o caso; mockup, se visual; `causa.md`, em bug | todas |
| Revisor | Spec, plano, testes, o que mudou; mockup (ou imagem de referência) e print do "depois", se visual; `causa.md`, em bug | todas |
| Revisor, na conferência | Só o achado, a correção, os testes e o trecho da spec ou a regra que o achado cita; mockup (ou imagem de referência) e print do "depois", se visual | nenhuma |
| Auditor de fase | Spec, plano, o que mudou na fase, opiniões registradas pelos revisores, evidências dos testes manuais; mockup e prints, se visual | todas |
| Analista de premissa | Spec, plano, o teste que falha, a saída dos testes; `causa.md`, em bug | Contratos |
| Avaliador de tela | As imagens do mockup, as regras visuais do projeto e `mockup/contexto.md`. Só na lente "Padrão do sistema", também o arquivo do mockup, os componentes e estilos do projeto e uma tela parecida | nenhuma |

O autor de testes lê só a spec, o plano, o catálogo e as seções Contratos e Testes do mapa. Se faltar algo para escrever o teste, ele responde "falta no mapa" e diz o quê; um mapeador novo completa o mapa e um autor novo recomeça. Ele não procura no código da funcionalidade nem lê a seção "Regras do projeto". Em bug, ele nunca recebe `causa.md`: quem conhece a causa escreve um teste que confirma a correção, não o comportamento.

Nenhum papel recebe relatório de outro agente da mesma tarefa. O catálogo e o `achados.md` não são relatório: você escreve neles só o comportamento a cobrir, com o trecho da spec e um exemplo, sem dizer como o código é feito nem a causa. Exceção: o problema dentro de um teste (regra violada, erro novo de lint ou de tipos) também entra, com o arquivo e a linha do teste e a regra ou a mensagem do erro, sem o código da funcionalidade nem a causa. Nos casos da seção abaixo, o item leva mais uma linha.

## Pode nascer passando

O teste precisa falhar antes de o código mudar. Em cinco casos o código já existe, e o teste pode passar na primeira vez:

1. achado de revisor;
2. achado da auditoria;
3. teste velho, atualizado porque a spec mudou e o código já está pronto;
4. reforço vindo de uma troca;
5. correção do próprio teste (erro de lint ou de tipos, ou "Teste errado", do `SKILL.md`), com o código já certo.

Em cada um deles, ponha no fim do item, no catálogo ou no `achados.md`, esta linha, com estas palavras:

```
Pode nascer passando: sim
```

- **É só por ela que o autor de testes sabe que não precisa forçar a falha.** Vai em cada item, mesmo que vários sigam juntos. Dizer isso só no pedido não basta.
- **O item não diz de onde veio.** Ele não cita a troca nem o código da funcionalidade, e o pedido também não conta que houve uma troca.
- **Fora dos cinco casos, a linha não entra**, e o teste precisa falhar.

### Passou e deveria ter falhado

O teste passou na primeira vez, e o item não traz a linha. Não chame o implementador. Você mesmo compara o teste com a spec (em bug, com o `esperado.md`; em ajuste pequeno, com o `pedido.md`):

- **O teste não cobra tudo o que está escrito ali.** Registre o que falta no catálogo (em bug e ajuste pequeno, no `achados.md`), sem a linha, e lance um autor de testes novo. O teste novo precisa falhar antes de o implementador ser chamado.
- **O teste cobra tudo e mesmo assim passa.** O comportamento já existe, e o plano está errado. Não mande refazer o teste até falhar. Corrija o plano ou pergunte à pessoa. Em ajuste pequeno, só pergunte: não há plano, e o `pedido.md` guarda as palavras dela. Em bug, o teste não alcançou o erro que a reprodução mostrou: confira o `esperado.md` antes de seguir.

## Pedido da conferência

Vai para um `revisor` novo, quando o `SKILL.md` manda, em "Conferência da última correção". Os achados corrigidos na mesma rodada vão numa conferência só.

1. **Papel.** Revisor, na conferência da última correção da tarefa.
2. **Spec e plano.** Só o trecho que o achado cita: o arquivo e a seção da spec (em bug, do `esperado.md`; em ajuste pequeno, do `pedido.md`) ou da regra do projeto. O plano não vai.
3. **Mapa.** Não vai.
4. **Arquivos do papel.**
   - O achado: o arquivo em que ele foi registrado e qual item é. Em teste adiado que falhou, `saidas/adiados.txt`, a rodada e o nome do teste; se nenhum trecho da spec fala daquele comportamento, diga isso na parte 2.
   - A correção: um arquivo em `saidas/` só com o diff dela, sem o resto da tarefa. A foto tirada antes da correção mostra o que havia.
   - Os testes da tarefa: os caminhos, o comando para rodar e a saída.
   - Se for visual: o mockup (ou a imagem de referência) e o print do "depois".
5. **Critério de pronto.** As duas perguntas respondidas para cada achado: ele foi resolvido? A correção estragou algo? O trabalho se limita à correção: não procurar problema fora dela nem responder à lista "Regras do projeto".
6. **Formato da resposta.** O de "Revisor, na conferência", abaixo.

A resposta das revisões anteriores não vai, nem o `causa.md`.

## Pedido do avaliador de tela

Vai para o papel `avaliador-de-tela`, com o mockup já aprovado pela pessoa. Ele tem esforço médio e só as ferramentas Read, Grep e Glob.

**Quantos.** Quatro agentes novos, em paralelo, um por lente: "Hierarquia", "Clareza", "Uso" e "Padrão do sistema". Um agente só, com as quatro lentes e a de padrão do sistema por último, em dois casos: o pedido da pessoa atende às quatro condições do ajuste pequeno, ou a pessoa mudou, no meio do desenvolvimento, uma parte de um mockup já avaliado.

1. **Papel.** Avaliador de tela, a lente dele e o nome da tela. Se só uma parte mudou, diga qual e que a avaliação se limita a ela, sem dizer por que mudou.
2. **Spec e plano.** Não vão.
3. **Mapa.** Não vai.
4. **Arquivos do papel.**
   - Para todos: as imagens do mockup, as regras visuais do projeto e `mockup/contexto.md`.
   - Só para a lente "Padrão do sistema": também o arquivo do mockup, os componentes e estilos do projeto e uma tela parecida que já existe.
   - Para as outras três: nenhum desses arquivos a mais, e o aviso de não abrir o código.
   - Para o avaliador único: tudo o que os quatro receberiam, e o aviso de só abrir o arquivo do mockup e o código na última lente.
   - O projeto não tem regras visuais escritas ou tela parecida: diga isso no pedido, sem inventar uma regra. O avaliador usa o princípio.
5. **Critério de pronto.** As perguntas da lente respondidas, e cada achado com todas as partes do formato.
6. **Formato da resposta.** O de "Avaliador de tela", abaixo.

O pedido não explica a tela, o que um botão faz nem o motivo de uma escolha, e não leva o parecer de outro avaliador, nem o arquivo em que ele foi registrado: quem já sabe a resposta não testa a clareza.

**Foto e conferência** valem para ele, como para todo agente, com os comandos de "Cada agente no seu papel", do `SKILL.md`. A foto é do projeto, e os quatro dividem uma só. Se o mockup está fora do projeto, a foto não o enxerga: guarde uma cópia dele antes e compare depois. Projeto sem nenhum commit não aceita foto: diga isso no relato.

## Onde ficam os arquivos

Tudo o que um agente precisa ler está em arquivo. Em funcionalidade, na pasta do plano:

| Arquivo | Conteúdo |
|---|---|
| `catalogo-testes.md` | No começo, uma linha por fase: a lente "acesso e segurança" entrou ou não, e por quê. Depois, os casos de teste essenciais por tarefa, escolhidos pelo coordenador. Os de dúvida e os que tratam do que o usuário vê passaram pela pessoa. Achado de comportamento entra aqui, e também o problema dentro de um teste, conforme "O que cada papel recebe", acima |
| `mapas/<id-da-tarefa>.md` | O mapa da tarefa |
| `conformidade.md` | Regra escrita que o código violou, com `arquivo:linha`. A violação dentro de um teste vai no catálogo. O autor de testes não recebe |
| `opinioes.md` | As opiniões registradas conforme "Opinião", abaixo, como o revisor as escreveu, com a tarefa de cada uma, para o auditor da fase |
| `saidas/<id-da-tarefa>-<n>.txt` | Saída de testes que outro agente precisa ler |
| `saidas/<id-da-tarefa>-lint-antes.txt` e `saidas/<id-da-tarefa>-lint-depois.txt` | A saída de lint e de tipos, antes e depois da mudança. Em bug e ajuste pequeno com uma tarefa só, `saidas/lint-antes.txt` e `saidas/lint-depois.txt` |
| `saidas/<id-da-tarefa>-afetados-antes.txt` e `saidas/<id-da-tarefa>-afetados-depois.txt` | A saída dos testes afetados, antes e depois da mudança. Em bug e ajuste pequeno com uma tarefa só, `saidas/afetados-antes.txt` e `saidas/afetados-depois.txt` |
| `saidas/adiados.txt` | A saída dos testes afetados que ficaram para depois, uma rodada depois da outra, sem apagar nenhuma |
| `trocas.md` | Cada troca da última revisão completa: a tarefa, `arquivo:linha`, o trecho, de, para, a regra da spec que ela quebraria e o resultado. O autor de testes e o implementador não recebem |
| `saidas/<id-da-tarefa>-troca-<n>.txt` | A saída dos testes com a troca aplicada. Em bug e ajuste pequeno com uma tarefa só, `saidas/troca-<n>.txt` |
| `saidas/visual-<n>.md` | Diferença entre a tela e o mockup: o print, o mockup e o que está diferente |
| `testes-manuais.md` | Os testes manuais de cada fase, aprovados pela pessoa, com o resultado de cada rodada e a evidência de cada um. Nos que sobem sem rodar, também a resposta da pessoa, com as palavras dela e o ambiente para o qual ela vale |

O mockup aprovado fica em `mockup/`, na pasta da tarefa, em qualquer roteiro. Quem escreve tudo ali é você, no planejamento:

| Arquivo | Conteúdo |
|---|---|
| `contexto.md` | Escrito antes do mockup, com duas linhas e mais nada: quem usa a tela e o que essa pessoa quer fazer |
| `<tela>.png` | A imagem, com o arquivo do mockup ao lado, de mesmo nome |
| `<tela>-vazia.png`, `<tela>-carregando.png` e `<tela>-erro.png` | Os estados: os três em tela nova; em tela que já existe, só os que mudam |
| `avaliacao.md` | Cada achado do avaliador de tela, se procede e o motivo do descarte; ou que não houve achado. Nenhum avaliador o recebe |

Os prints ficam em `saidas/` e não entram no commit.

Em bug, a pasta é `bugs/<id>/`, na pasta de documentação do projeto, com `esperado.md`, `causa.md`, `plano.md`, `mapa.md`, `achados.md`, `conformidade.md`, `trocas.md`, `saidas/` e, se a mudança tiver mockup, `mockup/`. O id do bug é o do chamado, ou um nome curto se não houver chamado.

Em ajuste pequeno, `pedido.md`, `mapa.md`, `achados.md`, `conformidade.md`, `trocas.md`, `saidas/` e, se a mudança tiver mockup, `mockup/` ficam numa pasta temporária fora do repositório.

## Lint e tipos

Valem nos três roteiros. Quem roda é o coordenador, com os comandos do mapa, e os dois resultados ficam no mesmo arquivo de saída, com o nome que está em "Onde ficam os arquivos".

1. **Antes:** logo depois do mapa e antes do autor de testes. Guarde em `lint-antes.txt`. Em funcionalidade, meça no começo de cada tarefa.
2. **Depois:** com o código pronto e antes do revisor. Guarde em `lint-depois.txt`. Toda correção pede rodar e guardar de novo. Sem essa saída não há commit.
3. **Compare as duas.** Só conta erro novo. O número da linha engana: linha acrescentada ou retirada acima desloca as de baixo. Para cada erro da saída de depois, ache no diff da mudança qual era aquela linha de código antes. O erro é antigo se a linha já existia, mesmo com outro número ou alterada, e já dava a mesma mensagem na saída de antes. Senão, é novo, mesmo que a mensagem ou o número da linha seja igual ao de um erro antigo. Em arquivo novo, todo erro é novo. O que já existia vai para o relatório e não é corrigido.
4. **Erro novo no código:** implementador novo. **Erro novo dentro de um teste:** autor de testes novo; copie para o catálogo (em bug e ajuste pequeno, para o `achados.md`) só as linhas da saída que falam do teste e a linha de "Pode nascer passando". O esforço é o de correção depois de teste vermelho.
5. **O mesmo erro continua depois de duas correções:** pare e mostre à pessoa. O analista de premissa não entra aqui.

Se o mapa diz que o projeto não tem lint nem tipos, nada disso se aplica, e o commit não espera por eles. Se só um existe, rode esse. Não instale ferramenta por conta própria.

## Testes afetados

São os testes que já existem e que a mudança pode quebrar. Valem nos três roteiros. O mapa os separa em dois grupos: o grupo 1 usa os arquivos da tarefa; o grupo 2 usa quem chama esses arquivos. O implementador roda os dois, e você também. Os nomes das saídas estão em "Onde ficam os arquivos".

**Teste de tarefa anterior.** O mapa pode ter sido escrito antes de esse teste existir. Por isso, antes de medir o "antes", veja nos commits das tarefas anteriores da mesma fase, ou do mesmo bug, quais testes elas criaram ou mudaram. Todos entram no grupo 1 desta tarefa, mesmo fora do mapa ou listados no grupo 2. Quem os acrescenta é você, sem mapeador novo: rode-os no "antes" e no "depois" e indique-os no pedido do implementador.

1. **Antes:** no mesmo momento do lint, logo depois do mapa e antes do autor de testes. Rode o grupo 1 e depois o grupo 2, e guarde em `afetados-antes.txt`. Tarefa só de aparência também mede.
2. **Depois:** com o código pronto e antes do revisor, junto com os testes da tarefa. Rode os dois grupos e guarde em `afetados-depois.txt`. Toda correção pede rodar e guardar de novo. Sem essa saída não há commit.
3. **Compare as duas.**
   - **Já falhava antes:** vai para o relatório. Não corrija; a falha não bloqueia o commit.
   - **Falha nova, e o teste cobra um comportamento que a spec mudou:** o teste ficou velho, e o código está certo. Registre o caso no catálogo (em bug e ajuste pequeno, no `achados.md`), com o trecho da spec e a linha de "Pode nascer passando", e lance um autor de testes novo, que atualiza o teste. É a regra 3 do `SKILL.md`, e vale mesmo com o código já pronto.
   - **Qualquer outra falha nova:** é teste vermelho, e o código está errado. Implementador novo, com o mesmo esforço e o mesmo freio de rodadas dos testes da tarefa.
   - **Não dá para saber se a spec mudou aquilo:** pergunte à pessoa.

**Lista grande demais.** Quem decide é você. O grupo 2 inteiro fica para depois, sem segurar o commit, em um destes casos:

- uma regra do projeto limita o que roda ali;
- a máquina não aguenta;
- a medição do "antes", com os dois grupos somados, passa do limite de tempo, e a tentativa em paralelo, abaixo, não é possível ou também passa dele.

O limite é de dez minutos ou, se um arquivo de regras do projeto definir outro tempo, maior ou menor, o do projeto. Passou dele: interrompa e descarte o resultado parcial do grupo 2. O limite só vale para o "antes": se o "depois" demorar mais, a rodada vai até o fim, sem adiar.

O grupo 1 nunca é adiado, nem se passar do limite sozinho: ele roda antes e depois, como acima. Se o grupo 2 foi adiado, diga isso no critério de pronto do implementador e anote para o relatório o que ficou para depois e por quê. Sempre que a medição passar do limite, anote também se houve tentativa em paralelo e o resultado dela, mesmo que nada tenha sido adiado.

**Tentativa em paralelo.** Só existe quando o motivo de adiar é o tempo. Antes de adiar, rode o grupo 2 com vários arquivos ao mesmo tempo, se as três condições valem:

- o comando de teste do projeto já tem essa opção. Veja na ajuda e na configuração dele; não instale ferramenta nem mude configuração para isso;
- a máquina aguenta;
- nenhuma regra do projeto proíbe.

É uma tentativa só, com o mesmo limite, contado do zero e só para o grupo 2. O paralelo fica dentro do próprio comando: continua valendo um comando de teste por vez.

- **Coube no limite:** o grupo 2 não é adiado. A saída da tentativa entra no "antes", e o "depois" roda com o mesmo comando. O pedido do implementador leva esse comando, no lugar do que está no mapa, e o aviso de só relatar a falha que aparecer nele.
- **Não coube:** interrompa, descarte o resultado parcial e adie.

Os adiados também podem rodar em paralelo, com as mesmas três condições.

**Falha em paralelo.** Em qualquer rodada, inclusive na do implementador e na dos adiados, rode você, na hora, o teste que falhou, sozinho, e guarde a saída no fim do mesmo arquivo. Passou sozinho: a falha veio do paralelo e não conta. Falhou sozinho: a falha conta, e segue "Compare as duas" ou "Adiado que falhou".

**Quando rodam os adiados.** Junte os de todas as tarefas, sem repetir teste, e guarde a saída em `saidas/adiados.txt`:

- em funcionalidade, no fim da fase: depois dos commits das tarefas e antes das trocas, dos testes manuais e do auditor;
- em bug, depois do commit e da reprodução repetida, e antes das trocas e do pedido de push;
- em ajuste pequeno, depois do commit e antes das trocas e do pedido de push.

**Rodada nova dos adiados.** Se o código mudou depois que eles rodaram, rode todos de novo, não só o que falhou, e guarde a saída no fim do mesmo arquivo. É uma rodada só, depois da última correção, e não uma por correção:

- em funcionalidade, depois das trocas, dos testes manuais e da comparação da tela, e antes da repetição dos testes manuais e do auditor. Se o código mudou de novo depois disso, vem outra: antes do auditor, se a correção nasceu de um teste manual repetido; antes de pedir o push, ou de pedi-lo de novo, se nasceu da auditoria ou de teste manual feito depois dela;
- em bug, depois das trocas e antes de refazer a reprodução. Se a reprodução refeita levou a outra correção, vem outra;
- em ajuste pequeno, depois das trocas e antes do pedido de push.

Depois da rodada nova, veja em "Prova velha" se o teste manual ou a reprodução também se repete.

Código, aqui, é todo arquivo que não seja teste, dado de teste ou documento. Mudança de aparência conta; mudança só de comentário, não. Se o código não mudou, não há rodada nova.

Em qualquer rodada, se uma regra do projeto só permite rodá-los mais tarde, o auditor ou o pedido de push espera. O relatório mostra o resultado de cada rodada; se ele já estava pronto, acrescente o da última antes de pedir o push.

**Adiado que falhou.** Numa rodada nova, compare com a anterior: o teste que passou nela, ou que foi corrigido depois dela, tem falha nova, e você vai direto ao item 5; a falha que já era antiga continua antiga, como no item 3. Na primeira rodada não há "antes", então descubra se a falha é nova:

1. Veja nos commits se uma tarefa da própria fase, ou do próprio bug, criou ou mudou esse teste. Se sim, a falha é nova: vá direto ao item 5, sem comparar com o commit antigo. Não existir ou falhar lá não prova que a falha é antiga.
2. Nos outros testes, rode só o que falhou numa cópia separada do projeto, no commit de antes da fase; em bug e ajuste pequeno, no de antes da tarefa (da primeira, se houver mais de uma). Faça a cópia fora da pasta do projeto, por exemplo com `git worktree add --detach <pasta> <commit>`, e instale nela as dependências. Nunca volte o código da pasta de trabalho. No fim, apague a cópia, e só ela.
3. **Falhou lá também:** já existia. Vai para o relatório e não bloqueia.
4. **Passou lá:** a falha é nova.
5. **Falha nova:** um implementador novo corrige a tarefa que mexeu no arquivo que o teste usa, com o freio de rodadas do `SKILL.md`. Se o teste cobra um comportamento que a spec mudou, quem corrige é um autor de testes novo, como em "Compare as duas", acima.
6. Rode de novo o teste que falhou, os da tarefa e o grupo 1 dela. Depois vêm a "Conferência da última correção", do `SKILL.md`, e um commit próprio. Na primeira rodada, só então siga para as trocas, porque a cópia delas nasce do último commit. Numa rodada nova, todos os adiados rodam outra vez.

## Teste de acesso

Vale quando a tarefa mexe em rota (ou no código que atende a rota), permissão, dado pessoal, arquivo enviado ou integração. São quatro casos:

1. quem não entrou no sistema;
2. quem entrou sem permissão;
3. quem é de outra organização ou conta;
4. entrada maliciosa ou grande demais.

**Em funcionalidade**, os quatro casos são da lente "acesso e segurança". Antes de montar o painel, veja se alguma tarefa da fase mexe em algo da lista acima. A lente entra só se houver. Entrando ou não, escreva uma linha no começo do `catalogo-testes.md`, antes dos casos: `Fase <n>: a lente "acesso e segurança" <entrou ou não entrou>, porque <motivo>`.

**Em bug e ajuste pequeno**, não há painel. O revisor confere os quatro casos no código que a tarefa mudou e responde no formato de "Revisor", abaixo.

**Falha que a mudança criou:** é achado de comportamento. Se a spec não fala daquele acesso, registre o que era recusado antes e passou a ser aceito.

**Falha que já existia**, em qualquer roteiro:

1. Confirme: abra o código de antes da mudança. Se ele recusava, a mudança criou a falha, e vale o parágrafo acima.
2. Avise a pessoa na hora, sem esperar o relatório: o `arquivo:linha`, o caminho que leva à falha, que ela já existia e que será tratada como um bug separado.
3. Não a ponha no catálogo, no `achados.md`, no `conformidade.md` nem na correção da tarefa. Ela vira um bug com pasta própria, pelo planejamento.
4. A tarefa em andamento segue normalmente, sem esperar esse bug.

Se corrigir a falha é o que a própria tarefa pede, ela não é um bug separado: é achado de comportamento.

**A spec não diz quem pode acessar:** é dúvida para a pessoa, em qualquer momento, inclusive na revisão. Não suponha, nem pelo que o código já faz. A parte que depende da resposta espera, sem teste nem código novo e sem commit. A resposta entra na spec; em bug, no `esperado.md`; em ajuste pequeno, no `pedido.md`.

## Trocas no código

Troca é uma alteração de propósito no código, para ver se algum teste percebe o erro. Exemplo: `idade > 18` vira `idade >= 18`. Vale nos três roteiros, só para código que grava, apaga, envia mensagem ou mexe em permissão.

**Quais valem.** Toda revisão completa propõe até três trocas por tarefa, ou responde "Trocas: não se aplica", com o motivo. Se houve segunda revisão, valem só as dela. Terminadas as revisões da tarefa, copie as que valem para o `trocas.md`, numeradas por tarefa.

**Quando.** Uma vez, com tudo em commit:

- em funcionalidade, no fim da fase: depois dos testes adiados e antes dos testes manuais e do auditor;
- em bug, depois da reprodução repetida e dos testes adiados, e antes do pedido de push;
- em ajuste pequeno, depois dos testes adiados e antes do pedido de push.

**Como.** Quem aplica é você, e nunca na pasta de trabalho, nem para desfazer depois.

1. Faça uma cópia só para a fase inteira (ou para o bug ou o ajuste), a partir do último commit e fora da pasta do projeto, por exemplo com `git worktree add --detach <pasta> <commit>`. Instale nela as dependências.
2. Rode na cópia limpa os testes das tarefas que têm troca. Eles precisam passar. Se não passam, o problema é de ambiente: resolva antes da primeira troca.
3. Aplique uma troca, rode os testes da tarefa dela e guarde a saída, com o nome que está em "Onde ficam os arquivos". Antes da próxima, devolva o arquivo ao conteúdo do commit; se um reforço levou a corrigir o código, ao conteúdo corrigido.
4. Aplique todas, mesmo a que você acha que já sabe no que vai dar. Não mude uma troca nem ponha outra no lugar. Se uma correção mudou o trecho depois da revisão, faça a mesma alteração no trecho novo; se ele não existe mais, a troca é "descartada".
5. Com todas as trocas resolvidas, inclusive os reforços, apague a cópia, e só ela.

**Resultado.** Escreva um destes no `trocas.md`, em cada troca:

| O que aconteceu | Resultado | O que fazer |
|---|---|---|
| Um teste falhou numa verificação de comportamento | "percebida" | Nada: o teste está provado |
| Falhou por erro de sintaxe ou de ambiente | "descartada", com o motivo | Nada: não prova nem reprova o teste |
| Os testes passaram, e a spec diz o que deveria acontecer | "teste fraco" | Reforce o teste, como abaixo |
| Os testes passaram, e a troca não muda nada que a spec descreve | "sem efeito", com o motivo | Nada. Quem decide isso é você |
| Os testes passaram, e a spec é ambígua sobre o que deveria acontecer | Nenhum ainda | Pergunte à pessoa. Nenhum teste nem código muda antes da resposta, que entra na spec (em bug, no `esperado.md`; em ajuste pequeno, no `pedido.md`) e define o resultado |

**Teste fraco**, nesta ordem:

1. Registre o caso no catálogo; em bug e ajuste pequeno, no `achados.md`. Vai só o comportamento, com o trecho da spec, um exemplo e a linha de "Pode nascer passando", sem citar a troca nem o código.
2. Um autor de testes novo reforça o teste, na pasta de trabalho. O pedido dele não leva o `trocas.md`.
3. Rode o teste reforçado na pasta de trabalho, com o código certo, sem troca. Falhou: a falha é real, e um implementador novo corrige o código. O teste não é afrouxado.
4. Com o teste passando, leve-o para a cópia, junto com a correção do código, se houve. Aplique a mesma troca de novo: agora o teste precisa falhar numa verificação de comportamento. Acrescente a saída ao arquivo da troca e anote o reforço no `trocas.md`.
5. A troca foi percebida: vêm a "Conferência da última correção", do `SKILL.md`, e um commit próprio, com o teste e a correção, se houve.
6. Não foi percebida: um segundo reforço, com outro autor de testes novo, desde o item 2. Continuou sem perceber: não há terceiro, e o analista de premissa não entra. Devolva o teste ao conteúdo do commit, leve a falta ao relatório (o que nenhum teste percebe) e siga o roteiro. Se um reforço revelou uma falha real, o teste e a correção dela ficam, com a conferência e o commit próprio.

O auditor ou o pedido de push só vem depois disso.

**Relatório.** Todas as trocas do `trocas.md` aparecem, uma por linha, com o resultado e, em "descartada" e "sem efeito", o motivo. A falta que restou aparece como falta.

**Depois das trocas**, correção nova, como a que nasce do teste manual ou da auditoria, não pede trocas novas nem repete as antigas: ela tem a conferência e, se mudou o código, a "Rodada nova dos adiados", de "Testes afetados", e a repetição da prova, de "Prova velha".

## Opinião

É o achado sobre um caso de que a spec não fala e que nenhuma regra escrita cobre. Vale nos três roteiros.

**O que ela tem**, em até três linhas ao todo e com um `arquivo:linha`:

- o que pode dar errado;
- em que situação;
- quem percebe.

Exemplo: "`src/clima/media.js:40`: se nenhum sensor mandou leitura no dia, a média sai como `NaN`, e quem consulta o clima vê isso no lugar da temperatura." Não entra: "este nome poderia ser mais claro". Preferência de estilo sem regra escrita não é opinião.

**O que tem outra classe.** Se a spec diz o que deveria acontecer, o achado é de comportamento, mesmo que o revisor o tenha chamado de opinião. Teste fraco também é de comportamento. Acesso segue "Teste de acesso", acima.

**Quando a resposta do revisor chega:**

- **A opinião tem os três dados e o `arquivo:linha`:** copie para o `opinioes.md`, com a tarefa. Em bug e ajuste pequeno, ela vai para o relatório, como opcional.
- **Falta um dos três dados ou o `arquivo:linha`:** não entra no `opinioes.md` nem no relatório, nem como descartada. Não a complete.

**Passou de três linhas.** O limite é para o revisor escrever curto, não motivo para descartar: com os três dados e o `arquivo:linha`, ela é registrada do mesmo jeito.

**Entra como veio.** No `opinioes.md` e no relatório vai o texto inteiro do revisor, sem resumir, reescrever nem dividir, mesmo que os outros achados do relatório ocupem uma linha cada. Só a que o auditor disse que não procede é encurtada, e só no relatório, como em "Quem avalia", abaixo. Explicação ou recomendação sua fica fora do texto dela.

Com ou sem registro, a tarefa segue. Opinião não abre correção, não segura o commit, não pede outra revisão e não vira pergunta à pessoa antes do relatório.

**Achado de regra que não se confirmou.** Ele não é corrigido e aparece no relatório como "não procede", com o motivo. Você decide se ele também vira opinião, só com o que o revisor escreveu: se o texto diz o que pode dar errado, em que situação e quem percebe, registre a opinião como acima. Senão, fica só o "não procede".

**Quem avalia.** Em funcionalidade, o auditor da fase responde "procede" ou "não procede", no formato de "Auditor de fase", abaixo. A que procede vai para o relatório, e a pessoa decide. A que não procede também aparece nele, em uma linha: o que ela apontava, com o `arquivo:linha`, e o motivo de não proceder, sem pedir decisão. Em bug e ajuste pequeno não há auditor: todas vão para o relatório, e a pessoa decide.

## Formato do teste manual

A IA sugere no máximo cinco por fase; a pessoa pode acrescentar. Cada item tem:

```markdown
### <nome curto>
- Requisito da spec: <trecho ou seção>
- Por que um teste automático não prova isto: <motivo>
- Preparação: <dados, ambiente, configuração>
- Passos: <1, 2, 3, exatos>
- Resultado esperado: <o que se vê, com exemplo concreto>
- Quem executa: IA ou pessoa
- Evidência a guardar: <saída, captura de tela>
- Resultado, uma linha por rodada, em ordem: passou | falhou: <o que aconteceu> | não executado: <motivo> | depois de publicar, em <ambiente>: <motivo de não dar para fazer antes>
- Resposta da pessoa, se sobe sem rodar, uma linha por resposta, em ordem: "<as palavras dela>", para <ambiente ou ambientes que ela confirmou>
```

## Prova velha

Vale para o teste manual, em funcionalidade, e para a reprodução repetida, em bug. Ajuste pequeno não tem nenhum dos dois. Se o código mudou depois da prova, ela mostra o código antigo e precisa ser refeita. "O código mudou" tem o sentido de "Rodada nova dos adiados", em "Testes afetados": aparência conta; teste, dado de teste, documento e comentário, não. Se só isso mudou, nada se repete.

No teste manual, só conta a mudança feita depois dele na mesma fase. O de uma fase anterior, que passou, não se repete por causa do trabalho da fase nova: o que esse trabalho pode quebrar está nos testes afetados.

**Quando.** Uma vez, depois da última correção, e não uma por correção:

- em funcionalidade, depois da rodada nova dos adiados e antes do auditor. Se a auditoria também trouxe correção, outra vez antes do pedido de push, de novo depois dos adiados. O auditor não é chamado outra vez por causa da repetição;
- em bug, depois da rodada nova dos adiados e antes do relatório e do pedido de push.

Se nada foi adiado, a repetição vem do mesmo jeito.

**Qual teste manual se repete.** Quem decide é você: compare os passos de cada teste com os arquivos que mudaram depois do último resultado dele.

- **Passa pelo que mudou:** repita, mesmo que ele já tenha sido repetido por causa de uma correção anterior.
- **Não passa:** não repita. O "passou" continua valendo.
- **Não dá para saber:** repita. Avisar da dúvida não basta.

O teste que falhou já é repetido logo depois da correção dele, conforme "Se falhar", em "Testes manuais" do `SKILL.md`. Aqui entram os outros que passam pelo mesmo código, e ele também, se o código mudou de novo.

**Quem repete.** Quem fez o teste antes: os da IA, você faz. Os da pessoa, peça todos numa mensagem só, com o que mudou, em linguagem simples, e os passos prontos, e espere a resposta. Se ela não pode repetir agora, marque "não executado", com o motivo: o teste vira pendência, e o auditor não espera por ele.

**Em bug, não há escolha.** A reprodução é uma só e sempre se repete, com os mesmos passos e dados. Teste automático verde não a substitui. Se a mudança mexe em algo visível, o print do "depois" também é refeito.

**O que guardar.** O resultado novo entra ao lado do antigo, que não é apagado: em `testes-manuais.md`, uma linha nova em "Resultado"; na reprodução, a saída e o print novos em `saidas/`, com nome livre. O relatório mostra todos; se ele já estava pronto, acrescente o novo antes de pedir o push.

**Enquanto o teste manual não for repetido**, o "passou" antigo não vale, e ele conta como pendência.

**Se a repetição falhar.** O teste manual segue "Se falhar", em "Testes manuais" do `SKILL.md`; a reprodução, o passo 9 de `roteiros/bug.md`. Com a correção em commit, rode de novo os adiados e repita todas as provas que passam pelo código novo, não só a que falhou. O freio de rodadas do `SKILL.md` vale também para a prova que continua falhando.

## Teste manual pendente

Vale onde há teste manual, ou seja, em funcionalidade. Em bug, a reprodução repetida no fim continua obrigatória: ela não vira pendência, a pessoa não é chamada a dispensá-la, e "Prova velha", acima, diz quando refazê-la.

**Qual resultado marcar.** Quem marca é você, nos passos 13 e 15 de `roteiros/feature.md`:

- "não executado": dava para fazer antes do push, mas faltou algo, como uma pessoa, um equipamento ou um acesso. Escreva o motivo.
- "depois de publicar": só dá para fazer com o código publicado. Escreva o ambiente e o motivo de não dar para fazer antes. A pessoa vê a marca antes do push.

**O que é pendência.** Todo teste manual sem "passou" na última rodada, ou com um "passou" que não vale mais, conforme "Prova velha", das fases que vão subir naquele push, inclusive de fases anteriores. A fase é olhada por ambiente: a que já está no ambiente de destino daquele push não conta; a que ainda não chegou a ele conta, mesmo que já esteja publicada em outro. Exceção: se uma correção que sobe agora fez o "passou" de um teste deixar de valer, e ele não foi repetido, o teste conta, mesmo que a fase dele já esteja no ambiente de destino. O que falhou é corrigido antes do pedido, conforme "Se falhar", em "Testes manuais" do `SKILL.md`.

**O aceite vale para o ambiente em que foi dado.** O teste aceito sem rodar para um ambiente volta à lista no pedido de push ou de PR para outro, como produção.

- O que passou não volta nem é repetido só porque o ambiente mudou. Ele só volta pela "Prova velha".
- Aceite gravado sem o ambiente, em projeto com mais de um: não adivinhe para qual valia. O teste volta à lista.
- Projeto com um ambiente só: nada disso cria pergunta nova.

**No pedido de push**, ou no de PR, se não há push a pedir. A lista sai uma vez só, na mesma mensagem do pedido. Em cada item:

- o que ele provaria;
- por que não rodou;
- o risco de subir sem ele, próprio daquele teste: o que pode dar errado e para quem;
- a pergunta. No "não executado": rodar agora ou subir sem? No "depois de publicar", com o ambiente: ela aceita subir assim? Se o código já está no ambiente marcado, o teste já pode ser feito, e a pergunta é a do "não executado";
- se ela já aceitou antes: para qual ambiente e com quais palavras. Se o ambiente não foi gravado, diga isso.

Em projeto com mais de um ambiente, a pergunta diz para qual ela vale. Se um pedido só cobre vários, a pergunta sobre cada teste é uma só e cita todos.

Sem pendência, não pergunte nada sobre teste manual.

**A resposta.** O push para um ambiente espera a resposta sobre cada item, para aquele ambiente.

- Silêncio não vale como resposta. Também não vale o que ela disse antes de a lista aparecer, como um "pode subir" ou um ok ao relatório da fase.
- Respondeu só uma parte: grave essa parte e pergunte de novo só sobre o que falta. O que ela já respondeu depois de ver a lista não se pergunta outra vez para o mesmo ambiente, nem se o push for pedido de novo.
- O pedido cobria vários ambientes: o aceite vale só para os que ela confirmar. Se ela aceitou sem separar os ambientes, vale para todos os que a pergunta citou; se a pergunta citou só um, vale só para esse. O push para esses segue; o dos outros espera, e você pergunta de novo só sobre eles.
- **Aceitou subir sem:** grave a resposta em `testes-manuais.md`, no item, com as palavras dela e o ambiente para o qual ela vale, sem apagar a de outro ambiente. O resultado continua o mesmo.
- **Mandou rodar:** o teste roda antes do push, e você grava o resultado. Passou: o push segue, se ela já o autorizou e nada mais está pendente. Falhou: siga "Se falhar", em "Testes manuais" do `SKILL.md`, com a conferência e o commit próprio, repita o teste, grave o resultado, faça a "Rodada nova dos adiados", de "Testes afetados", se o código mudou, repita os outros testes manuais que passam pelo que mudou, conforme "Prova velha", e peça o push de novo. A autorização de antes não vale para a correção. O auditor não é chamado outra vez.

**Na PR.** O teste aceito sem rodar e o "depois de publicar" entram em "o que não foi verificado", o segundo com o ambiente.

**Depois da publicação.** Quando o código estiver no ambiente marcado, cada teste "depois de publicar" é feito por quem o faria antes: os da IA, você faz; os da pessoa, você pede a ela, com os passos prontos. O resultado entra em `testes-manuais.md`; o da pessoa, só quando ela responder. O trabalho não termina antes disso.

## PRs ligadas

Vale para o trabalho com PR em mais de um repositório, em qualquer roteiro. Com um repositório só, mesmo com uma PR por ambiente, nada desta seção se aplica: a descrição não ganha link de outra PR, ordem de subida nem a frase de que pode subir sozinha.

**O nome da branch.** Escolha ao criar a primeira, pelas regras do projeto, e repita o mesmo nome nos outros repositórios.

- **Uma PR por ambiente:** o final do nome diz o ambiente, e o resto não muda. O final de cada ambiente é o mesmo em todos os repositórios, ainda que a branch de destino tenha outro nome em cada um. Quais são os finais, quem diz é o projeto; se só as regras de um dos repositórios dizem, valem para todos.
- **O projeto não diz os finais:** pergunte à pessoa antes de criar a primeira, na mesma mensagem em que pergunta as branches de destino. Você pode recomendar um final, mas não o dê como decidido.
- **Branch já publicada com outro nome:** não a renomeie, não crie outra no lugar nem proponha isso. O link entre as PRs resolve.

**O pedido de ok.** O ok para abrir as PRs já cobre a edição da descrição delas: não peça outro. Se uma PR do mesmo trabalho foi aberta antes, em outro momento, cite-a no pedido, pelo repositório e número, e diga que a descrição dela também será editada.

**A ordem de subida.** Se as regras do projeto não a dizem, quem define é você, sem perguntar à pessoa: quem usa algo novo sobe depois de quem o oferece. Só conta o que nasce neste trabalho; usar algo que já está publicado não cria dependência.

**A descrição.** A primeira PR não tem como nascer com o link da segunda. Por isso, depois de abrir todas, edite na hora a descrição de cada uma, sem apagar o que ela já diz, e acrescente:

- o link das outras PRs do trabalho que vão para o mesmo ambiente. É o mesmo ambiente quando a branch de destino serve a ele, mesmo com outro nome em cada repositório. PR de um ambiente não leva o link da de outro;
- a ordem de subida e o motivo, tanto na PR que espera quanto na que é esperada. A PR que não depende de nenhuma, e de que nenhuma depende, diz que pode subir sozinha, e leva os links do mesmo jeito.

Mensagem à pessoa ou comentário na PR não substitui a descrição. No fim, abra cada PR e confira os links e a ordem.

Exemplo: "PRs deste trabalho: `cobranca` (<link>) e `painel` (<link>). Ordem: 1º o `cobranca`, 2º o `painel`, que lê um campo novo dele."

## Formato do mapa

Um arquivo por tarefa.

```markdown
# Mapa: <id e título da tarefa>

## Contratos
Pontos de entrada da tarefa, cada um com a assinatura completa:
nome, parâmetros com tipo, retorno, exceções.
- Já existe: `caminho/arquivo:linha`
- É novo: copiado do plano, marcado como "novo"
Formatos de dados envolvidos, com campos e tipos.

## Testes
- Onde ficam os testes vizinhos: `caminho/`
- Um teste a imitar: `caminho/arquivo`
- Fábricas e dados de apoio disponíveis: `caminho/arquivo`
- Comando para rodar só os testes desta tarefa: `...`
- Testes afetados, que já existem e a mudança pode quebrar:
  1. Usam os arquivos da tarefa: `caminho/arquivo`. Comando: `...`
  2. Usam quem chama esses arquivos: `caminho/arquivo`. Comando: `...`
  - Como a lista foi feita: `comando do projeto`, ou a busca usada
- Lint: `...`, ou "o projeto não tem lint"
- Tipos: `...`, ou "o projeto não tem verificação de tipos"

## Onde mexer
- Arquivos do escopo: `caminho/arquivo`
- Quem chama cada ponto de entrada: `caminho/arquivo:linha`

## Regras do projeto
1. "Frase copiada do arquivo, sem mudar nada." `caminho/do/arquivo-de-regras`, seção "Nome"
2. `/caminho/absoluto/do/arquivo-fora-do-git`, seção "Nome"

## Não encontrado
O que a tarefa cita e não foi localizado.
```

**Testes afetados.** Se o projeto tem comando que escolhe os testes pela mudança, a lista sai dele. Se não tem, sai de uma busca: quem usa cada arquivo da tarefa e quais testes usam cada um deles. Teste que se encaixa nos dois grupos fica no 1. Grupo sem nenhum teste: escreva "nenhum". O teste novo da tarefa não entra.

**Regras do projeto.** Entra toda regra que trata de um tipo de coisa que a tarefa toca: migration, consulta ao banco, tarefa em segundo plano, rota, tela, log. Na dúvida, a regra entra. Regra sobre comentários no código entra sempre. Cada uma tem número, frase copiada, arquivo e seção. Regra de arquivo fora do git entra sem a frase e sem resumo dela, só com o caminho e a seção: o mapa pode ir para o repositório, e a regra pessoal não. Nesse caso basta um item por seção, e quem lê o mapa abre o arquivo e considera cada regra dela. Se nenhuma regra se aplica, escreva isso.

O mapa só tem fatos localizáveis: caminho, linha, assinatura, comando, regra do projeto. Nenhuma opinião sobre como implementar. Ponto de entrada novo que o plano não define com assinatura vai para "Não encontrado": o plano é corrigido antes de o autor de testes começar.

## Formato da resposta por papel

**Mapeador.** O caminho do mapa escrito e a lista do que ficou em "Não encontrado".

**Especialista de testes.** Lista de casos de teste por tarefa, cada um com: o que se faz, o que se espera, um exemplo concreto. Na lente "acesso e segurança", os quatro casos de "Teste de acesso", ou por que algum não se aplica. No fim, as dúvidas de spec.

**Autor de testes.** Os arquivos de teste criados ou mudados, a saída dos testes e, por teste, a linha da spec que ele cobre. A saída mostra o teste falhando, salvo se o item traz a linha "Pode nascer passando: sim": aí o resultado é relatado como ele é. Sem a linha, o teste que passou não é entregue como pronto: a resposta diz que ele passou e deveria ter falhado. Ou "falta no mapa" e o quê.

**Implementador.** Os arquivos alterados, a saída dos testes da tarefa e a dos testes afetados, e o que ele precisou procurar fora do mapa. Ou "teste contradiz a spec", com o teste e o trecho da spec.

**Revisor.** Primeiro o veredito: aprovado ou não. Depois, uma linha para cada regra da seção "Regras do projeto" do mapa, pelo número: "cumpre" ou "viola", com `arquivo:linha`, ou "não se aplica", com o motivo. Em bug e ajuste pequeno, também uma linha para cada um dos quatro casos de "Teste de acesso": "recusa" ou "falha", com `arquivo:linha`, ou "não se aplica", com o motivo. Se a tarefa não mexe em nada da lista de lá, uma linha só: "Acesso: não se aplica", com o motivo. Regra ou caso sem resposta, ou resposta sem as trocas, deixa a revisão incompleta: ela não conta, e um revisor novo a refaz inteira. Depois cada achado com classe (comportamento, regra escrita, visual ou opinião), `arquivo:linha` e a evidência. A opinião tem até três linhas ao todo, com um `arquivo:linha`, o que pode dar errado, em que situação e quem percebe; se faltar um desses dados, ela não entra na resposta. Em seguida, de uma a três trocas, cada uma com `arquivo:linha`, o trecho, de, para e a regra da spec que ela quebraria; se a tarefa não tem código que grava, apaga, envia mensagem ou mexe em permissão, "Trocas: não se aplica", com o motivo. Separada dos achados, a falha de acesso que já existia, com `arquivo:linha` e o caminho que leva a ela. O revisor roda os testes da tarefa e cola a saída.

**Revisor, na conferência.** Para cada achado, as duas respostas, com `arquivo:linha` e a evidência: o achado foi resolvido, sim ou não; a correção estragou algo, sim ou não, e o quê. Depois, a saída dos testes da tarefa. Sem lista de regras, sem trocas e sem achado fora da correção.

**Auditor de fase.** Para cada requisito da spec coberto pela fase: atendido, não atendido ou não verificável, com evidência. Depois, cada violação da seção "Regras do projeto" dos mapas, com a regra (arquivo e seção) e `arquivo:linha`. Por fim, cada opinião dos revisores: "procede", com o `arquivo:linha` que mostra que a situação pode acontecer, ou "não procede", com o que a impede. Não é preciso regra nem trecho da spec que a sustente.

**Analista de premissa.** Um dos vereditos (spec ambígua, teste errado, tarefa grande demais ou, em bug, correção incompleta ou causa errada) e a evidência.

**Avaliador de tela.** O nome da lente. Depois, cada achado com o lugar na tela, o que o usuário entenderia errado, a consequência e a regra ou o princípio que sustenta. Na lente "Padrão do sistema", também o que o mockup usou e o componente do sistema que deveria estar no lugar, com `arquivo:linha`; se o sistema não tem nada que sirva, o achado diz isso, e a pessoa decide. Sem achado: "sem achado", com o nome da lente. O avaliador único responde pelas quatro lentes, uma por uma.
