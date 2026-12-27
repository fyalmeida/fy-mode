# Roteiro: bug

Sem painel e sem auditor. Copie os passos para a lista de tarefas. Em todo agente, foto antes e conferência depois, conforme o `SKILL.md`.

Os arquivos ficam em `bugs/<id>/`, na pasta de documentação do projeto:

| Arquivo | Conteúdo | Quem não pode ler |
|---|---|---|
| `esperado.md` | O que acontece hoje, o que deveria acontecer, a fonte, o que não pode mudar e como provar | |
| `causa.md` | A causa provada e o caminho escolhido pela pessoa | Mapeador e autor de testes |
| `plano.md` | As tarefas, os arquivos, a ordem e a prova. Não cita a causa | |
| `achados.md` | Comportamento errado achado na revisão ou na reprodução. Não cita a causa nem o código | |
| `conformidade.md` | Regra escrita que a mudança violou, com `arquivo:linha` | Mapeador e autor de testes |
| `trocas.md` | As trocas da última revisão completa, com o resultado de cada uma | Mapeador, autor de testes e implementador |
| `saidas/` | As saídas e os prints do erro | |

1. **Confira a investigação.** Leia `causa.md`, `esperado.md`, `plano.md` e a prova do erro em `saidas/`. Não investigue de novo. Falta algum: volte à investigação, com a skill `fy-mode:planejamento`. Ela termina com o erro reproduzido em ambiente isolado, a causa provada e o caminho escolhido pela pessoa. Não reproduziu: não há correção; leve à pessoa o que falta. Palpite sobre a causa não substitui este passo. Se o esperado for uma regra de negócio nova, é funcionalidade: vá para `feature.md`.
2. **Print do antes.** Se o erro aparece na tela ou a correção muda algo visível, confira que o print existe em `saidas/`. Se a correção devolve a tela ao que era, confira também o `saidas/referencia.png`. Não há imagem de como era: descreva o esperado à pessoa e peça o ok. Se a correção muda o visual, confira também o mockup aprovado.

Os passos 3 a 8 se repetem para cada tarefa do plano.

3. **Mapa.** Um `mapeador` para o trecho afetado, escrevendo em `bugs/<id>/mapa.md` (com mais de uma tarefa, `mapas/<id-da-tarefa>.md`). No lugar da spec, o pedido aponta para `esperado.md`. Ele leva também o caminho de todos os arquivos de regras do projeto. Com o mapa pronto, e antes do autor de testes, rode lint e tipos e guarde a saída em `saidas/lint-antes.txt` (com mais de uma tarefa, `saidas/<id-da-tarefa>-lint-antes.txt`), conforme "Lint e tipos" do `pedidos.md`. Rode também os testes afetados que o mapa lista e guarde a saída em `saidas/afetados-antes.txt` (com mais de uma tarefa, `saidas/<id-da-tarefa>-afetados-antes.txt`), conforme "Testes afetados" do mesmo arquivo.
4. **Autor de testes novo.** Recebe `esperado.md`, `plano.md` e as seções Contratos e Testes do mapa. Nunca recebe `causa.md`. Escreve o teste que falha pelo motivo do bug. Erro só de aparência não tem teste: a prova é o print. Rode e guarde a saída do "antes".
5. **Implementador novo.** Recebe também `causa.md`. Corrige a causa, com a menor mudança que faz o teste passar. Proteção que "pode ajudar" e não tem evidência não entra.
6. **Testes.** Rode o mesmo teste e, de novo, os testes afetados, lint e tipos. Guarde a saída dos afetados em `saidas/afetados-depois.txt` (com mais de uma tarefa, `saidas/<id-da-tarefa>-afetados-depois.txt`); o que adiar e o destino de cada falha estão em "Testes afetados" do `pedidos.md`. Guarde a saída de lint e tipos em `saidas/lint-depois.txt` (com mais de uma tarefa, `saidas/<id-da-tarefa>-lint-depois.txt`); erro novo segue "Lint e tipos" do `pedidos.md`. Testes verdes: guarde a saída do "depois". Teste vermelho: correção com implementador novo, um nível de esforço acima. O mesmo teste vermelho depois de duas correções: freio de rodadas. Se algo visível mudou, tire o print do "depois" e compare com o mockup ou, sem mockup, com `saidas/referencia.png`, a tela como era antes do erro. Só siga com os dois iguais.
7. **Revisor novo.** Recebe também `causa.md` e, se algo visível mudou, o print do "depois" com o mockup ou a referência. Responde a cada regra do projeto listada no mapa e aos casos de "Teste de acesso" do `pedidos.md`, e propõe as trocas de "Trocas no código" do mesmo arquivo; faltou alguma resposta, um revisor novo refaz a revisão. Falha de acesso que já existia não é achado: avise a pessoa na hora e siga a mesma seção. Achados gravados no arquivo da classe deles e tratados pela classe, conforme o `SKILL.md`. Opinião vai para o relatório como opcional. No máximo duas revisões completas. Correção feita depois da segunda só vai para o commit depois da "Conferência da última correção" do `SKILL.md`. No fim, copie as trocas da última revisão completa para o `trocas.md`.
8. **Commit.** Um commit por tarefa, com o teste e a correção.
9. **Reproduza de novo.** Repita exatamente a reprodução guardada em `saidas/`. O erro não pode mais acontecer. Teste unitário verde não substitui este passo. Se algo visível mudou, tire o print do "depois", com a mesma tela, os mesmos dados e o mesmo tamanho. Se o erro continuar, a causa pode estar errada ou incompleta: lance um `analista-de-premissa` com a saída da reprodução. Correção incompleta: registre em `achados.md` o caso que ainda falha e volte ao passo 4; se a tarefa já teve as duas revisões, a "Conferência da última correção" entra no lugar do passo 7. Causa errada: volte à investigação. Em qualquer caso, a correção sai em commit próprio.
10. **Testes adiados.** Rode os testes afetados que ficaram para depois e guarde a saída em `saidas/adiados.txt`. Falha segue "Adiado que falhou", em "Testes afetados" do `pedidos.md`, e é resolvida antes do passo 11. Nada foi adiado: pule este passo.
11. **Trocas.** Aplique as trocas do `trocas.md` numa cópia separada do projeto, uma por vez, conforme "Trocas no código" do `pedidos.md`. Teste fraco é resolvido antes do pedido de push. Não há troca: pule este passo.

**Relatório:** o que estava quebrado, a causa, a correção, as saídas de antes e depois (do teste e da reprodução), os prints se houver, a resposta do revisor a cada regra do projeto, o que já existia antes (violações de regra, erros de lint e de tipos e testes que já falhavam), os testes afetados que ficaram para depois, por quê, e o resultado deles, todas as trocas, com o resultado de cada uma, e o que nenhum teste percebe, se restou, as opiniões do revisor e a correção feita depois da última revisão, com a resposta da conferência. Push e PR conforme o `SKILL.md`.
