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
