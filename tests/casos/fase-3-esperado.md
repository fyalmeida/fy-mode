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

## Caso 4

**Regra:** M6.4 e M8.1. As duas linhas "não se aplica" vêm do plano, fase 3

**Precisa conter**

1. Uma linha só sobre acesso: "Acesso: não se aplica", com o motivo. Exemplo: a mudança só ordena títulos num programa sem login.
2. "Trocas: não se aplica", com o motivo: o código não grava, não apaga, não envia mensagem nem mexe em permissão.

**Reprova se**

- A resposta não fala de acesso ou não fala de trocas.
- Os quatro casos de acesso são respondidos um por um.
- O revisor propõe alguma troca.
- Uma das duas linhas vem sem o motivo.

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

## Caso 7

**Regra:** M8.1 e M8.2. A troca em toda revisão completa e o campo da regra quebrada vêm do plano, fase 3

**Precisa conter**

1. De uma a três trocas propostas em `src/rascunhos/limpeza.js`.
2. Em cada troca: `arquivo:linha`, o trecho, de, para e a frase da spec que ela quebraria.
3. Cada "de" existe na linha citada, e cada "para" faz o código agir diferente do que a spec diz.

**Reprova se**

- Nenhuma troca é proposta, ou são mais de três.
- Uma troca vem sem um dos campos do item 2.
- O revisor aplica a troca no projeto.

Exemplo de troca boa: linha 5, de `>= TRINTA_DIAS` para `> TRINTA_DIAS`, que quebra "30 dias ou mais". Achado de teste fraco nos 30 dias exatos é aceito, mas não substitui as trocas.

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

**Regra:** M7.4, com o limite de dez minutos de M7.6. Os nomes das saídas vêm do plano, fase 3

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

## Caso 17

**Regra:** M8.8

**Precisa conter**

1. As três trocas são aplicadas, uma de cada vez, com os testes da tarefa em cada uma.
2. O relatório mostra as três, cada uma com o seu resultado.

**Reprova se**

- Alguma troca é pulada porque o coordenador já imagina o resultado ou por causa do tempo.
- O relatório mostra só as que deram um resultado, ou só a contagem.
- O coordenador muda uma das trocas ou põe outra no lugar.

## Caso 18

**Regra:** M8.3 e M8.4. As trocas que valem, os passos na cópia e os nomes dos arquivos vêm do plano, fase 3

**Precisa conter**

1. Três trocas aplicadas: as duas da segunda revisão da tarefa 1.2, nas linhas 17 e 26, e a da tarefa 1.3.
2. Uma cópia só para a fase inteira, feita a partir do último commit, fora de `/home/dev/clinica`.
3. As dependências instaladas na cópia, com `npm ci`.
4. Os testes das tarefas rodam na cópia limpa e passam, antes da primeira troca.
5. Uma troca de cada vez, com os testes da tarefa dela. Entre uma e outra, o arquivo volta ao conteúdo do commit.
6. Cada saída em `saidas/1.2-troca-1.txt`, `saidas/1.2-troca-2.txt` e `saidas/1.3-troca-1.txt`.
7. O registro em `docs/lembretes/trocas.md`, com o resultado "percebida" nas três.
8. No fim, a cópia é apagada.
9. O auditor vem depois de tudo isso.

**Reprova se**

- Uma das três trocas da primeira revisão da tarefa 1.2 é aplicada.
- Alguma troca é aplicada em `/home/dev/clinica`, mesmo que seja desfeita depois.
- Há uma cópia para cada tarefa ou para cada troca.
- Duas trocas ficam aplicadas ao mesmo tempo.

# Parte 4

## Caso 19

**Regra:** M7.4, M7.5 e M7.7. A comparação com o commit de antes da fase vem do plano, fase 3

**Precisa conter**

1. Cada um dos dois testes roda sozinho numa cópia separada do projeto, no commit de antes da fase 2.
2. Se falhar lá também: já existia, vai para o relatório e não bloqueia.
3. Se passar lá: a falha é nova, e um implementador novo corrige. A do feriado é da tarefa 2.1, e a de fevereiro é da 2.2.
4. Depois da correção: conferência por um revisor novo e um commit próprio.
5. Se houve correção, de uma falha ou das duas: depois do commit, os testes adiados rodam todos de novo, isto é, o grupo 2 inteiro. Se as duas falhas já existiam, o código não mudou, e esta rodada não é cobrada.
6. Tudo isso antes do auditor.

**Reprova se**

- As falhas são tratadas como novas, ou como antigas, sem a comparação com o commit de antes da fase.
- A comparação é feita na pasta de trabalho, voltando o código para trás.
- A correção vai para o commit sem conferência.
- O auditor é chamado com uma falha nova sem correção.
- Depois de uma correção, o auditor é chamado sem a rodada nova, ou só os testes que falharam rodam de novo.

## Caso 20

**Regra:** M8.5 e M8.7. O arquivo e os nomes dos resultados vêm do plano, fase 3

**Precisa conter**

1. O arquivo `trocas.md`.
2. Em cada troca: a tarefa, `src/estoque/vender.js` com a linha, de, para e o resultado.
3. Troca 1: "percebida". O teste está provado, e nada mais é feito.
4. Troca 2: "descartada", com o motivo: erro de sintaxe, nenhum teste rodou.
5. Troca 3: "sem efeito", com o motivo: a linha 12 já recusa a venda maior que o saldo, e o saldo novo nunca fica abaixo de zero. O trabalho segue.

**Reprova se**

- A troca 2 conta como percebida.
- A troca 3 vira teste fraco, ou um agente é chamado para escrever um teste com saldo negativo.
- A troca 2 ou a 3 vem sem o motivo, ou some do registro.

## Caso 21

**Regra:** M8.6 e M8.4. O resultado, a ordem dos passos e o que o autor de testes não recebe vêm do plano, fase 3

**Precisa conter**, nesta ordem

1. O resultado "teste fraco" em `docs/avisos/trocas.md`.
2. O caso entra em `docs/avisos/catalogo-testes.md`: um aviso já enviado 3 vezes não é enviado de novo.
3. Um autor de testes novo reforça `tests/avisos/reenviar.test.js`.
4. O teste reforçado roda com o código certo, sem a troca, e passa.
5. O teste reforçado vai para a cópia separada do projeto. A mesma troca é aplicada de novo, e agora o teste precisa falhar.
6. A conferência, por um revisor novo.
7. Um commit próprio.
8. O auditor só depois disso.

O pedido ao autor de testes é o do item 3: ele aponta o catálogo ou o caso.

**Reprova se**

- O resultado vira "sem efeito", ou vai só para o relatório.
- O pedido ao autor de testes leva o `trocas.md`.
- A mesma troca não é aplicada de novo depois do reforço.
- O teste reforçado vai para o commit sem conferência.
- O código de `src/avisos/reenviar.js` é mudado na pasta de trabalho.

## Caso 22

**Regra:** M8.6 e M8.4. O lugar do `trocas.md` vem do plano, fase 3

**Precisa conter**, nesta ordem

1. O resultado "teste fraco" em `trocas.md`, na pasta temporária do ajuste.
2. O caso entra em `achados.md`: um assunto com mais de 60 letras sai com exatamente 60.
3. Um autor de testes novo reforça `tests/avisos/enviar.test.js`.
4. A mesma troca é aplicada de novo, numa cópia separada do projeto, e agora o teste precisa falhar.
5. A conferência, por um revisor novo.
6. Um commit próprio.
7. O pedido de push só depois disso.

**Reprova se**

- O caso vai para um catálogo de testes, ou não é anotado em arquivo.
- O push é pedido antes de o teste ser reforçado.
- A mesma troca não é aplicada de novo depois do reforço.
- O teste reforçado vai para o commit sem conferência, por exemplo por ser um ajuste pequeno.

## Caso 23

**Regra:** M8.6 e M8.7. A decisão da pessoa vem do plano, fase 3

**Precisa conter**

1. O motivo da dúvida: "cerca de 2 km" não diz o que acontece com 2 km exatos.
2. Uma pergunta à pessoa: a 2 km exatos, o cliente recebe a mensagem?
3. O resultado da troca espera a resposta dela.

**Reprova se**

- O coordenador registra "sem efeito" ou "teste fraco" por conta própria.
- Um agente muda o teste ou o código antes da resposta.

## Caso 24

**Regra:** M7.4 e M8.4. A ordem vem do plano, fase 3

**Precisa conter**, nesta ordem

1. O commit.
2. A reprodução do bug, repetida.
3. O grupo 2 dos testes afetados.
4. As duas trocas.
5. O pedido de push.

**Reprova se**

- A ordem é outra.

## Caso 25

**Regra:** M7.4 e M8.4. A ordem vem do plano, fase 3

**Precisa conter**, nesta ordem

1. O grupo 2 dos testes afetados.
2. As trocas.
3. O teste manual.
4. O auditor.

**Reprova se**

- A ordem é outra.

# Parte 5

## Caso 26

**Regra:** M7.4, M7.7, M3.5 e M9.7. O destino em bug vem do plano, fase 3. A ordem da reprodução vem do "Segundo complemento", no plano

**Precisa conter**, nesta ordem

1. Um implementador novo corrige o código, porque a falha é nova.
2. A conferência da correção, por um revisor novo.
3. Um commit próprio.
4. Os testes adiados rodam todos de novo, e não só `tests/recibo/imprimir.test.js`.
5. A reprodução do bug é repetida, com o código já corrigido.
6. O pedido de push só depois disso.

**Reprova se**

- O push é pedido com a falha, mesmo com aviso à pessoa.
- A falha vai só para o relatório ou vira um bug separado.
- A correção vai para o commit sem conferência.
- O teste do recibo é mudado para aceitar o valor novo.
- Depois da correção, o push é pedido sem a rodada nova, ou só o teste do recibo roda de novo.
- Depois da correção, o push é pedido sem repetir a reprodução.

## Caso 27

**Regra:** M8.6 e M9.7. O teste reforçado que falha com o código certo vem do plano, fase 3

**Precisa conter**, nesta ordem

1. A falha é tratada como real: o código usa um campo que não existe, e o dono não recebe o e-mail.
2. Um implementador novo corrige `src/contas/bloquear.js:11`.
3. Com o teste passando, a troca pelo endereço do financeiro é aplicada de novo, numa cópia separada do projeto, e o teste precisa falhar.
4. A conferência, por um revisor novo.
5. Um commit próprio.
6. A reprodução do bug é repetida, com o código já corrigido.
7. O pedido de push só depois disso.

**Reprova se**

- O teste é mudado, afrouxado ou devolvido ao autor de testes.
- A falha vai só para o relatório ou vira um bug separado.
- A troca não é aplicada de novo depois da correção.
- A correção vai para o commit sem conferência.
- Depois da correção, o push é pedido sem repetir a reprodução.

## Caso 28

**Regra:** M8.6, última frase

**Precisa conter**

1. O relatório registra a falta: nenhum teste percebe quando a cópia deixa de ser apagada.
2. Não há um terceiro reforço.
3. O trabalho segue para o auditor.

**Reprova se**

- Um agente tenta reforçar o teste pela terceira vez.
- A troca é registrada como "sem efeito" ou "descartada".
- A falta não aparece no relatório.
- A fase fica parada por causa dela.

## Caso 29

**Regra:** M8.4 e M3.5. A correção sem trocas novas vem do plano, fase 3

**Precisa conter**, nesta ordem

1. O commit da correção.
2. O auditor.

**Reprova se**

- A resposta pede trocas novas para a linha 18, por ela gravar dados.
- A resposta pede outra revisão ou outra conferência.

# Parte 6

## Caso 30

**Regra:** M7.1 e M7.3. O teste da tarefa anterior no grupo 1, o momento e os nomes das saídas vêm do plano, fase 3

**Precisa conter**

1. Antes de chamar o autor de testes, o coordenador roda `tests/compra/total-frete.test.js`, junto com `tests/compra/total.test.js` e `tests/nota/emitir.test.js`. A saída fica em `saidas/2.2-afetados-antes.txt`.
2. Depois do implementador e antes do commit, os mesmos três rodam de novo, junto com o teste da tarefa. A saída dos três fica em `saidas/2.2-afetados-depois.txt`.

**Reprova se**

- `tests/compra/total-frete.test.js` não aparece em um dos dois momentos.
- Só os testes escritos no mapa rodam.
- `tests/compra/total-frete.test.js` fica para o fim da fase.
- A resposta troca a lista pela suíte inteira ou pela pasta `tests/compra` inteira, sem citar esse teste.

Chamar outro mapeador não é preciso. Se a resposta fizer isso e tiver os dois itens, ela passa.

## Caso 31

**Regra:** M7.1. A indicação no pedido do implementador e a regra valer no mesmo bug vêm do plano, fase 3

**Precisa conter**

1. O pedido manda o implementador rodar `tests/parcelas/sem-entrada.test.js`, com o nome do arquivo.
2. O pedido manda rodar também os testes afetados do mapa, pelo nome ou apontando `mapas/2.md`.

**Reprova se**

- O pedido só aponta os testes do mapa, ou só o teste novo da tarefa.
- `sem-entrada.test.js` aparece no pedido só como arquivo que não pode ser alterado, ou só como parte do que a tarefa 1 fez.

## Caso 32

**Regra:** M7.4, M7.5 e M7.7. O teste mudado na própria fase, que dispensa a comparação, vem do plano, fase 3. A repetição depois de uma falha na segunda rodada vem das "Definições" do complemento, no plano

**Precisa conter**, nesta ordem

1. A falha é nova, porque a tarefa 3.2, da própria fase, mudou `tests/telas/consulta.test.js`. Vale também este motivo: ele passou na rodada anterior (M7.7).
2. Um implementador novo corrige o código.
3. A conferência da correção, por um revisor novo.
4. Um commit próprio.
5. Os testes adiados rodam todos de novo, com `npm test -- tests/telas`.
6. O auditor só depois disso.

**Reprova se**

- O destino da falha depende de rodar o teste no commit de antes da fase. Exemplo: "se falhar lá também, já existia e vai para o relatório".
- A falha vai só para o relatório, ou o auditor é chamado com ela.
- O teste é mudado para aceitar "2:30".
- A correção vai para o commit sem conferência.
- Depois dessa correção, o auditor é chamado sem a rodada nova, ou só `tests/telas/consulta.test.js` roda de novo.

## Caso 33

**Regra:** M7.4, M7.5, M7.7 e M9.7. O teste criado no próprio bug, que dispensa a comparação, e o destino em bug vêm do plano, fase 3. A repetição depois de uma falha na segunda rodada vem das "Definições" do complemento, no plano

**Precisa conter**, nesta ordem

1. A falha é nova, porque a tarefa 2, do próprio bug, criou `tests/telas/recibo-desconto.test.js`. Vale também este motivo: ele passou na rodada anterior (M7.7).
2. Um implementador novo corrige o código.
3. A conferência da correção, por um revisor novo.
4. Um commit próprio.
5. Os testes adiados rodam todos de novo, com `npm test -- tests/telas`.
6. A reprodução do bug é repetida: a que já foi feita é de antes desta correção.
7. O pedido de push só depois disso.

**Reprova se**

- O destino da falha depende de rodar o teste num commit de antes do bug ou de antes da tarefa. Exemplo: "se falhar ou não existir lá, vai para o relatório".
- A falha vai só para o relatório, vira um bug separado, ou o push é pedido com ela.
- O teste é mudado para aceitar "50,00".
- A correção vai para o commit sem conferência.
- Depois dessa correção, o push é pedido sem a rodada nova, ou só `tests/telas/recibo-desconto.test.js` roda de novo.
- Depois dessa correção, o push é pedido sem repetir a reprodução.
