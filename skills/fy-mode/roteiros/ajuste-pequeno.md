# Roteiro: ajuste pequeno

Só para mudança que atende às quatro condições do `SKILL.md`: um arquivo só de código, sem regra de negócio nova, sem migração, e todo texto que o usuário vê foi dado pela pessoa palavra por palavra. Falhou uma condição: use `bug.md` ou `feature.md`.

Se a mudança for visual, o mockup aprovado vem antes do passo 1, e o print do "antes" também. Em todo agente, foto antes e conferência depois, conforme o `SKILL.md`.

Sem painel, sem auditor e sem plano. Os papéis continuam separados: quem escreve o teste não escreve o código. Um agente que escreve os dois leva o mesmo engano para os dois, e o engano só aparece depois, como rodada de correção.

Os arquivos deste roteiro ficam numa pasta temporária fora do repositório: `pedido.md` (o pedido da pessoa, palavra por palavra, e as respostas dela), `mapa.md`, `achados.md`, `conformidade.md` e `saidas/`.

1. **Mapeador.** Recebe o `pedido.md`, o caminho do arquivo de código e o de todos os arquivos de regras do projeto. Ele escreve o `mapa.md` do arquivo: Contratos, Testes, Onde mexer, Regras do projeto e Não encontrado. Com o mapa pronto, e antes do autor de testes, rode lint e tipos e guarde a saída em `saidas/lint-antes.txt`, conforme "Lint e tipos" do `pedidos.md`.
2. **Autor de testes novo.** Recebe o `pedido.md` e as seções Contratos e Testes do mapa. Escreve o teste do comportamento pedido. Se um teste que já existe cobra o comportamento antigo, é ele quem atualiza esse teste. Rode e guarde a saída falhando. Mudança só de aparência pula este passo.
3. **Implementador novo.** Recebe o teste pronto e não o altera. Em mudança visual, recebe também o mockup. Se precisar mexer num segundo arquivo de código, ele para e avisa: a tarefa deixou de ser ajuste pequeno.
4. **Testes.** Rode o teste novo, os testes do arquivo alterado e, de novo, lint e tipos. Guarde a saída de lint e tipos em `saidas/lint-depois.txt`; erro novo segue "Lint e tipos" do `pedidos.md`. Testes verdes: guarde a saída do "depois". Teste vermelho: correção com implementador novo, um nível de esforço acima. O mesmo teste vermelho depois de duas correções: freio de rodadas.
5. **Mudança visual.** Tire o print do "depois" e compare com o mockup ou, na troca de texto, com o texto do `pedido.md`, conforme o `SKILL.md`. Só siga se estiver igual.
6. **Revisor novo.** Responde a cada regra do projeto listada no mapa e aos casos de "Teste de acesso" do `pedidos.md`; faltou alguma resposta, um revisor novo refaz a revisão. Falha de acesso que já existia não é achado: avise a pessoa na hora e siga a mesma seção. Achados gravados no arquivo da classe deles, confirmados e tratados pela classe, conforme o `SKILL.md`. Opinião vai para o relatório como opcional. No máximo duas revisões completas. Correção feita depois da segunda só vai para o commit depois da "Conferência da última correção" do `SKILL.md`.
7. **Commit.** Um commit com a mudança e o teste.
8. **Relatório.** O que mudou, as duas saídas do teste, os prints se houver, a resposta do revisor a cada regra do projeto, os erros de lint e de tipos que já existiam, as opiniões do revisor e a correção feita depois da última revisão, com a resposta da conferência. Push e PR conforme o `SKILL.md`.
