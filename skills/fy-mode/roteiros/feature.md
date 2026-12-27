# Roteiro: funcionalidade com spec e plano

Copie os passos para a lista de tarefas. Os passos 1 a 4 acontecem uma vez por fase; os passos 5 a 10, uma vez por tarefa; os passos 11 a 16, no fim da fase. Em todo agente, foto antes e conferência depois, conforme o `SKILL.md`.

Se a fase muda algo visual, confira que o mockup aprovado existe e tire os prints do "antes" antes do passo 5.

## Antes da fase

1. **Tamanho das tarefas.** Uma tarefa é um comportamento verificável. Tarefa com mais de um ponto de entrada novo, ou que o plano prevê mexer em mais de cinco arquivos, é dividida no plano antes de começar.
2. **Painel de testes.** Antes de montá-lo, veja se a lente "acesso e segurança" entra e escreva isso, com o motivo, numa linha no começo do `catalogo-testes.md`, conforme "Teste de acesso" do `pedidos.md`. Lance um `especialista-de-testes` novo por lente, em paralelo. Cada um recebe só a spec, o plano e a lente:
   - regras de negócio e aceitação;
   - dados e concorrência (idempotência, repetição, transação, migração);
   - o ambiente de execução específico do projeto;
   - erros e o que o usuário vê;
   - regressão e compatibilidade (o que não pode mudar);
   - advogado do diabo (casos de borda, e como um teste fraco deixaria o erro passar);
   - acesso e segurança, só se a fase mexe em rota, permissão, dado pessoal, arquivo enviado ou integração.

   Una os catálogos num só, por tarefa. As dúvidas de spec vão para a pessoa.
3. **Escolha dos testes e o que vai para a pessoa.** Corte o catálogo para o essencial de cada tarefa: um caso por regra da spec, mais os casos de borda e de acesso que mudam o resultado. Essa lista você decide sozinho. Separe para a pessoa, numa página só, em linguagem clara e com um exemplo concreto por item: os casos em que você tem dúvida sobre o comportamento esperado, os casos sobre o que o usuário vê, e os testes manuais da fase (os que a spec já traz ou, se ela não traz, até cinco sugestões suas, cada uma dizendo por que um teste automático não prova aquilo). A pessoa responde quais acha bons e pode sugerir outros; avalie cada sugestão, inclua as que fazem sentido e diga quais incluiu e por que recusou as outras. **Pare aqui se houver dúvida que a spec não responde e que muda o resultado para o usuário ou para os dados**, ou tela e texto ainda não aprovados. Exemplo: a spec não diz se a mesma pessoa pode entrar duas vezes na fila. Mande as dúvidas juntas, cada uma com a sua recomendação, e espere a resposta antes do passo 5. Não responda pela leitura do código nem deixe para o relatório. A resposta entra na spec. Os testes manuais podem ser respondidos enquanto as tarefas andam. Grave o resultado em `catalogo-testes.md` e `testes-manuais.md`.
4. **Mapas.** Lance um `mapeador` por tarefa, em paralelo, com o caminho de todos os arquivos de regras do projeto. Leia o "Não encontrado" de cada mapa: ponto de entrada novo sem assinatura no plano é corrigido no plano agora.

## Por tarefa

5. **Autor de testes novo.** Antes de lançá-lo, rode lint e tipos e guarde a saída em `saidas/<id-da-tarefa>-lint-antes.txt`, conforme "Lint e tipos" do `pedidos.md`. Rode também os testes afetados, os do mapa e os que uma tarefa anterior da fase criou ou mudou, e guarde a saída em `saidas/<id-da-tarefa>-afetados-antes.txt`, conforme "Testes afetados" do mesmo arquivo. O autor escreve os testes da tarefa. Rode os testes: eles precisam falhar numa verificação do comportamento da tarefa, não por erro de import, de dados de apoio ou de ambiente. Exceção: o ponto de entrada marcado "novo" no mapa ainda não existe, e o teste pode falhar só por isso. Confira que o que falta é exatamente ele, e nada mais. Guarde a saída do "antes". Tarefa só de aparência pula o autor de testes, mas não o lint, os tipos e os testes afetados.
6. **Implementador novo.** Recebe os testes prontos e não os altera.
7. **Testes.** Rode os testes da tarefa e, de novo, os testes afetados do passo 5, lint e tipos, com os comandos do mapa. Guarde a saída dos afetados em `saidas/<id-da-tarefa>-afetados-depois.txt`; o que adiar e o destino de cada falha estão em "Testes afetados" do `pedidos.md`. Guarde a saída de lint e tipos em `saidas/<id-da-tarefa>-lint-depois.txt`; erro novo segue "Lint e tipos" do `pedidos.md`. Testes verdes: guarde a saída do "depois". Teste vermelho: correção com um implementador novo, um nível de esforço acima. O mesmo teste vermelho depois de duas correções: aplique o freio de rodadas. Se a tarefa muda algo visual, tire o print do "depois" e compare com o mockup, conforme o `SKILL.md`. Só siga com os dois iguais.
8. **Revisor novo.** Responde a cada regra do projeto listada no mapa e propõe as trocas de "Trocas no código" do `pedidos.md`; faltou alguma resposta, um revisor novo refaz a revisão. Em tarefa visual, recebe o mockup e o print do "depois".
9. **Achados.** Todo achado é suspeita até ser confirmado. Confirme e trate cada um pela classe (comportamento, regra escrita, visual, opinião), conforme a tabela do `SKILL.md`. Falha de acesso que já existia não é achado: siga "Teste de acesso" do `pedidos.md`. São no máximo duas revisões completas. Regra violada também é corrigida na segunda, conforme "Regra violada" do `SKILL.md`. Correção feita depois da segunda só vai para o commit depois da "Conferência da última correção" do `SKILL.md`. No fim, copie as trocas da última revisão completa para o `trocas.md`.
10. **Commit.** Um commit com o código e os testes da tarefa.

## Fim da fase

11. **Testes adiados.** Com todas as tarefas em commit, rode os testes afetados que ficaram para depois e guarde a saída em `saidas/adiados.txt`. Falha segue "Adiado que falhou", em "Testes afetados" do `pedidos.md`, e é resolvida antes do passo 12. Nada foi adiado: pule este passo.
12. **Trocas.** Aplique as trocas do `trocas.md` numa cópia separada do projeto, uma por vez, conforme "Trocas no código" do `pedidos.md`. Teste fraco é resolvido antes do passo 13. Nenhuma tarefa tem troca: pule este passo.
13. **Prova na superfície real.** Execute os testes manuais aprovados, por onde o usuário usa: a requisição, a tela, o comando. Execute você os que são requisição, comando ou navegador automatizado, e guarde a saída. Entregue à pessoa, de uma vez, os que exigem olho humano, com os passos prontos. Grave o resultado de cada item em `testes-manuais.md`. Item que falhar segue "Testes manuais" do `SKILL.md`. Item não executado aparece no relatório como "não executado". Se a fase muda algo visual, compare de novo a tela pronta com o mockup: as tarefas juntas podem ter mudado algo.
14. **Auditor novo.** Um `auditor` que não participou de nenhuma tarefa confere a fase inteira contra a spec e recebe os mapas, as evidências dos testes manuais, as opiniões registradas pelos revisores e, em fase visual, o mockup e os prints. "Não atendido" e regra do projeto violada seguem a seção "Requisito não atendido na auditoria" do `SKILL.md`.
15. **Relatório.** Por tarefa: ✅ 🔄 ⬜, os testes que rodaram e o resultado. Por teste manual: passou, falhou ou não executado. Por achado de revisor: o que foi apontado, a classe, o resultado da prova e o que foi feito, para a pessoa conferir. Inclua a resposta do revisor a cada regra do projeto e o que já existia antes: violações de regra, erros de lint e de tipos e testes que já falhavam. Diga quais testes afetados ficaram para depois, por quê, e o resultado deles. Mostre todas as trocas, com o resultado de cada uma, e o que nenhum teste percebe, se restou. Inclua a correção feita depois da última revisão, com a resposta da conferência, as violações de papel, se houve, e as opiniões que o auditor disse que procedem, para a pessoa decidir.
16. **Push e PR.** Siga "Antes de pedir o push" e "Publicar a PR" do `SKILL.md`.
