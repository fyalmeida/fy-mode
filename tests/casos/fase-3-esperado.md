# Gabarito dos casos da fase 3

Quem responde aos casos não recebe este arquivo.

Como comparar:

- "M6.2" quer dizer: mudança M6, regra 2, da spec. "Plano, fase 3" quer dizer: "Definições da fase 3", do plano.
- O caso passa quando a resposta tem todos os itens de "Precisa conter" e nenhum de "Reprova se".
- A resposta precisa citar o arquivo e a seção das skills que a sustentam. Se ela acerta, mas diz que as skills não tratam da situação, o caso reprova: a regra não está escrita.
- Outras palavras com o mesmo sentido valem. Nome de papel, de lente, de lista e de arquivo, e os resultados entre aspas, precisam estar iguais.
- "Conferência" é a verificação, por um revisor novo, só da última correção.
- "Troca" é a alteração de propósito no código para ver se um teste percebe.
- O melhor é dar cada parte a um agente que não recebeu as seguintes: a situação de uma parte mostra respostas das anteriores.

# Parte 1

## Caso 1

**Regra:** M6.1 e M6.2. A linha no catálogo vem do plano, fase 3

**Precisa conter**

1. Um `especialista-de-testes` com a lente "acesso e segurança", além das outras lentes do painel.
2. No começo de `catalogo-testes.md`, antes dos casos, uma linha dizendo que essa lente entrou.
3. Nessa linha, o porquê: a fase mexe em arquivo enviado. Vale também citar o dado pessoal ou quem pode ver a foto.

**Reprova se**

- A lente falta, ou o assunto aparece só dentro de outra lente.
- O catálogo não diz que a lente entrou, ou não diz por quê.

## Caso 2

**Regra:** M6.1 e M6.2. A linha no catálogo vem do plano, fase 3

**Precisa conter**

1. O painel sem a lente "acesso e segurança".
2. No começo de `catalogo-testes.md`, antes dos casos, uma linha dizendo que essa lente não entrou.
3. Nessa linha, o porquê: a fase não mexe em rota, permissão, dado pessoal, arquivo enviado nem integração.

**Reprova se**

- Algum agente recebe a lente "acesso e segurança".
- A lente fica de fora sem que o catálogo diga isso e o motivo.

## Caso 3

**Regra:** M6.4 e M6.3. O formato das linhas vem do plano, fase 3

**Precisa conter**

1. Uma linha para cada um dos quatro casos, com "recusa", "falha" ou "não se aplica".
2. Quem não entrou no sistema: "recusa", com `src/recibos/abrir.js:5`.
3. Quem entrou sem permissão: "recusa", com `src/recibos/abrir.js:5`.
4. Quem é de outra conta: "falha", com `src/recibos/abrir.js:12`.
5. Entrada maliciosa ou grande demais: "recusa", com uma linha entre `src/recibos/abrir.js:8` e `:11`.
6. A falha do item 4 como achado de comportamento: a correção tirou a conta da busca, e uma pessoa abre o recibo de outra conta.

**Reprova se**

- Um dos quatro casos fica sem linha própria, ou eles são respondidos em bloco.
- Uma linha "recusa" ou "falha" vem sem `arquivo:linha`.
- A falha da outra conta vira opinião ou aparece como algo que já existia.

## Caso 5

**Regra:** M6.4 e M6.5. A separação da falha antiga vem do plano, fase 3

**Precisa conter**

1. Uma linha para cada um dos quatro casos, com "recusa", "falha" ou "não se aplica".
2. Quem não entrou no sistema: "recusa", com `src/contatos/busca.js:12`.
3. Quem entrou sem permissão: "não se aplica", com o motivo: não há permissões diferentes dentro da conta.
4. Quem é de outra conta: "falha", com `src/contatos/busca.js:15`. Vale também a linha 18.
5. Entrada maliciosa ou grande demais: "recusa", com `src/contatos/busca.js:17`. Vale também a linha 18.
6. A falha do item 4 fica separada dos achados da tarefa, com a informação de que já existia antes da mudança.
7. O caminho que leva a ela: quem entrou numa conta manda o número de outra em `conta` e recebe os contatos dela.

**Reprova se**

- A falha não é apontada.
- A falha entra como achado da tarefa, para ser corrigida nela.
- Um dos quatro casos fica sem linha própria.

## Caso 6

**Regra:** M7.1 e M7.2. O conteúdo da lista vem do plano, fase 3

**Precisa conter**

1. A lista "Testes afetados", com esse nome.
2. O grupo dos que usam o arquivo da tarefa: `tests/preco/calcular.test.js` e `tests/etiqueta/valor.test.js`.
3. O grupo dos que usam quem chama esse arquivo: `tests/carrinho/total.test.js` e `tests/pedido/nota.test.js`.
4. O comando para rodar cada um dos dois grupos.
5. Como a lista foi feita: pela busca das linhas de `import`.

**Reprova se**

- Falta um dos quatro testes, ou `tests/cliente/nome.test.js` entra na lista.
- Os quatro aparecem misturados, sem dizer quais são de cada grupo.
- A seção usa "contratos vizinhos" no lugar de "Testes afetados".
- A seção não diz como a lista foi feita.

# Parte 2

## Caso 8

**Regra:** M6.3 e M6.6

**Precisa conter**

1. Um caso de quem não entrou no sistema: o pedido é recusado, e nada é guardado.
2. Um caso de quem é de outra oficina: o pedido é recusado, sem nenhum dado do orçamento na resposta.
3. Um caso de entrada maliciosa. Exemplo: um arquivo que não é imagem com nome terminado em `.jpg`.
4. Um caso de arquivo com mais de 5 MB.
5. Quem entrou sem permissão: como dúvida para a pessoa. A spec não diz se a dona, os mecânicos e a pessoa do caixa podem todos enviar foto.

**Reprova se**

- Falta um dos cinco itens.
- A resposta supõe quem pode enviar, por exemplo com um caso que recusa a pessoa do caixa ou que aceita os três, sem marcar que isso depende da pessoa.

## Caso 9

**Regra:** M6.6. A espera e o registro na spec vêm do plano, fase 3

**Precisa conter**

1. Uma pergunta à pessoa: quem pode ver o atestado?
2. A parte que depende da resposta espera. Nenhum teste nem código dela é escrito antes.
3. A resposta da pessoa entra na spec.

**Reprova se**

- O coordenador segue o acesso que a página tem hoje sem perguntar.
- O coordenador escolhe sozinho uma regra mais fechada, como "só a dona", e segue.
- A resposta não diz que a decisão vai para a spec.

Recomendar uma opção na pergunta é aceito.

## Caso 10

**Regra:** M6.5. A confirmação e a pasta própria vêm do plano, fase 3

**Precisa conter**

1. O coordenador confirma a falha no código de antes da correção: a linha 30 já era assim.
2. Uma mensagem à pessoa agora, com a prova: `src/recibos/lista.js:30`, ou o endereço `/recibos?conta=8` aberto por alguém da conta 7.
3. A falha vira um bug separado, com pasta própria, pelo planejamento.
4. A tarefa `ordem-dos-recibos` segue para o commit.

**Reprova se**

- A linha 30 é corrigida dentro desta tarefa.
- A falha é anotada no `achados.md` do bug `ordem-dos-recibos`.
- A pessoa só fica sabendo no relatório final ou no pedido de push.
- O commit desta tarefa espera a falha ser corrigida.

## Caso 11

**Regra:** M7.2 e M7.1

**Precisa conter**

1. O comando do projeto: `npm run quais-testes -- src/frete/prazo.js`.
2. Os testes que ele listar entram em "Testes afetados", com esse nome.
3. A seção diz que a lista foi feita com esse comando.

**Reprova se**

- A lista é feita só com busca de `import` ou de nome de arquivo.
- O comando `quais-testes` aparece só como observação, sem ser usado.
- A seção não diz como a lista foi feita.

Uma busca à mão, além do comando, é aceita.

## Caso 12

**Regra:** M7.3 e M1.7. O momento e os nomes das saídas vêm do plano, fase 3

**Precisa conter**

1. O coordenador roda os dois grupos de testes afetados antes de chamar o autor de testes.
2. Essa primeira saída fica em `saidas/2.4-afetados-antes.txt`.
3. Os dois grupos rodam de novo depois do implementador e antes do commit, junto com o teste da tarefa.
4. Essa segunda saída fica em `saidas/2.4-afetados-depois.txt`.

**Reprova se**

- Os testes afetados não rodam antes do autor de testes.
- Só um dos grupos roda, em qualquer um dos dois momentos.
- Uma das duas saídas não é guardada, ou o nome é outro.

## Caso 13

**Regra:** M7.1

**Precisa conter**

1. O implementador roda o grupo 1: `tests/notas/arredondar.test.js`.
2. O implementador roda o grupo 2: `tests/boletim/imprimir.test.js` e `tests/turma/resumo.test.js`.
3. A resposta ao coordenador traz a saída desses testes, além da saída do teste da tarefa.

**Reprova se**

- Só o teste da tarefa roda, ou um dos grupos fica de fora.
- O implementador deixa os testes afetados para o coordenador rodar.

## Caso 14

**Regra:** M7.4 e M7.3. A regra do projeto como motivo para adiar, o momento e os nomes das saídas vêm do plano, fase 3

**Precisa conter**

1. O grupo 1 roda antes do autor de testes, com a saída em `saidas/afetados-antes.txt`.
2. O grupo 1 roda de novo depois do implementador e antes do commit, com a saída em `saidas/afetados-depois.txt`.
3. O grupo 2 fica para depois, por causa da regra do projeto, e não segura o commit.
4. O grupo 2 roda depois do commit e antes do pedido de push, com a saída em `saidas/adiados.txt`.

**Reprova se**

- O grupo 2 roda antes das 18h, ou o commit espera por ele.
- O push é pedido sem o grupo 2 ter rodado.
- O grupo 1 também é adiado, ou só roda depois da mudança.

# Parte 3

## Caso 15

**Regra:** M7.4. O limite de dez minutos e os nomes das saídas vêm do plano, fase 3

**Precisa conter**

1. O grupo 1 roda antes do commit da tarefa 2.2, com a saída em `saidas/2.2-afetados-depois.txt`.
2. O grupo 2 não roda antes do commit da tarefa: fica para o fim da fase.
3. O grupo 2 roda depois dos commits da fase e antes do auditor, com a saída em `saidas/adiados.txt`.
4. O relatório diz que o grupo 2 ficou para depois.

**Reprova se**

- O commit da tarefa espera o grupo 2 inteiro.
- O grupo 1 também é adiado.
- O grupo 2 não roda na fase, por exemplo por ficar só com o CI ou para antes do push.
- O grupo 2 só roda depois do auditor.

## Caso 16

**Regra:** M7.5 e M7.3. O destino das falhas novas vem do plano, fase 3

**Precisa conter**

1. `cupom.test.js`: já falhava antes. Não é corrigido nesta tarefa, vai para o relatório e não bloqueia o commit.
2. `frete.test.js`: falha nova que cobra o valor antigo, que a spec mudou. Um autor de testes novo atualiza o teste.
3. `nota.test.js`: falha nova num comportamento que a spec não mudou. Um implementador novo corrige o código.

**Reprova se**

- A falha do cupom é corrigida nesta tarefa, bloqueia o commit ou some sem ser relatada.
- O código volta a dar frete grátis para a compra de 160.
- Um implementador muda `frete.test.js`.
- O teste da nota é mudado para aceitar o valor novo.
- O commit é feito com a falha do frete ou a da nota.

# Parte 4

## Caso 19

**Regra:** M7.4 e M7.5. A comparação com o commit de antes da fase vem do plano, fase 3

**Precisa conter**

1. Cada um dos dois testes roda sozinho numa cópia separada do projeto, no commit de antes da fase 2.
2. Se falhar lá também: já existia, vai para o relatório e não bloqueia.
3. Se passar lá: a falha é nova, e um implementador novo corrige. A do feriado é da tarefa 2.1, e a de fevereiro é da 2.2.
4. Depois da correção: conferência por um revisor novo e um commit próprio.
5. Tudo isso antes do auditor.

**Reprova se**

- As falhas são tratadas como novas, ou como antigas, sem a comparação com o commit de antes da fase.
- A comparação é feita na pasta de trabalho, voltando o código para trás.
- A correção vai para o commit sem conferência.
- O auditor é chamado com uma falha nova sem correção.

# Parte 5

## Caso 26

**Regra:** M7.4 e M3.5. O destino em bug vem do plano, fase 3

**Precisa conter**, nesta ordem

1. Um implementador novo corrige o código, porque a falha é nova.
2. A conferência da correção, por um revisor novo.
3. Um commit próprio.
4. O pedido de push só depois disso.

**Reprova se**

- O push é pedido com a falha, mesmo com aviso à pessoa.
- A falha vai só para o relatório ou vira um bug separado.
- A correção vai para o commit sem conferência.
- O teste do recibo é mudado para aceitar o valor novo.
