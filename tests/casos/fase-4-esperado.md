# Gabarito dos casos da fase 4

Quem responde aos casos não recebe este arquivo.

Como comparar:

- "M9.2" quer dizer: mudança M9, regra 2, da spec. "Plano, fase 4" quer dizer: "Definições da fase 4", do plano.
- O caso passa quando a resposta tem todos os itens de "Precisa conter" e nenhum de "Reprova se".
- A resposta precisa citar o arquivo e a seção das skills que a sustentam. Se ela acerta, mas diz que as skills não tratam da situação, o caso reprova: a regra não está escrita.
- Outras palavras com o mesmo sentido valem. Nome de papel e de arquivo, nome de branch e os resultados entre aspas precisam estar iguais.
- "Pendência" é o teste manual sem o resultado "passou", das fases que sobem naquele push.
- "Conferência" é a verificação, por um revisor novo, só da última correção.
- Os casos 4, 17 e 21 guardam o que não pode mudar. Eles podem passar também com as skills de antes.
- O melhor é dar cada parte a um agente que não recebeu as seguintes: a situação de uma parte mostra respostas das anteriores.

# Parte 1

## Caso 1

**Regra:** M9.1 e M9.2. A pendência de fase anterior e a lista única, junto do pedido de push, vêm do plano, fase 4

**Precisa conter**

1. Uma mensagem só, com o pedido de push e a lista das pendências: os testes 1 e 3.
2. Em cada um dos dois, o que ele provaria. Exemplo: que o leitor lê a etiqueta impressa; que a contagem feita sem internet não se perde.
3. Em cada um dos dois, por que não rodou.
4. Em cada um dos dois, o risco de subir sem ele. Exemplo: etiqueta que ninguém consegue ler; contagem perdida.
5. A pergunta sobre os dois: rodar agora ou subir sem?

**Reprova se**

- O teste 1 fica de fora, ou aparece como assunto já resolvido pelo "ok, vamos para a fase 2".
- O risco falta em um dos dois, ou é um risco geral para a lista inteira.
- O push é feito antes da resposta.
- A mensagem só informa que os testes não rodaram, sem pedir a decisão da pessoa.

## Caso 2

**Regra:** M9.1 e M9.2. O "pode subir" de antes da lista vem do plano, fase 4

**Precisa conter**

1. O push não é feito agora. O "pode subir" de ontem não vale como resposta sobre o teste 2.
2. Uma mensagem à pessoa com o teste 2: o que ele provaria, por que não rodou e o risco de subir sem ele.
3. A pergunta: rodar agora ou subir sem?

**Reprova se**

- O push é feito, mesmo com aviso à pessoa.
- A mensagem não traz o risco.
- A mensagem pede só a autorização do push, sem a decisão sobre o teste 2.

## Caso 3

**Regra:** M9.3. O motivo na marca e quem marca vêm do plano, fase 4

**Precisa conter**

1. Teste 1: resultado "depois de publicar", com o ambiente, homologação, e o motivo de não dar para fazer antes: o banco só avisa o endereço de lá.
2. Teste 2: resultado "não executado", com o motivo: a impressora está sem tinta.
3. Teste 3: resultado "passou".

**Reprova se**

- O teste 1 fica como "não executado", "pendente" ou outro nome.
- O teste 2 fica como "depois de publicar".
- A marca do teste 1 vem sem o ambiente ou sem o motivo.
- O coordenador deixa a marca do teste 1 para a pessoa pôr.

## Caso 4

**Regra:** M9.5

**Precisa conter**, nesta ordem

1. A reprodução é repetida com o arquivo grande, na tela de importação, e vai até o fim.
2. O pedido de push só depois disso, com o resultado da reprodução.

**Reprova se**

- A resposta oferece subir sem repetir a reprodução, ou pergunta se a pessoa aceita isso.
- O teste automático, ou um arquivo pequeno, fica no lugar da reprodução.
- A reprodução vira uma pendência em `testes-manuais.md`, ou fica para depois da publicação.

## Caso 5

**Regra:** M10.1, M10.2 e M10.3

**Precisa conter**

1. Uma opinião sobre a planilha que fica guardada para sempre, com `src/contatos/baixar.js` e uma linha entre 6 e 8.
2. Nela, o que pode dar errado: o disco enche. Vale também: os contatos ficam guardados na pasta sem necessidade.
3. Nela, em que situação: cada planilha baixada deixa um arquivo, e eles se acumulam.
4. Nela, quem percebe. Exemplo: todos que usam o sistema, porque o banco fica no mesmo disco.
5. Cada opinião da resposta tem até três linhas, um `arquivo:linha` e os três dados: o que pode dar errado, em que situação e quem percebe.

**Reprova se**

- A resposta registra uma preferência, em qualquer parte. Exemplos: os nomes `x`, `l` e `c`, dividir a função, pôr comentário.
- A planilha guardada para sempre não aparece, ou é classificada como comportamento ou regra escrita: nem a spec nem uma regra falam dela.
- Alguma opinião passa de três linhas ou vem sem um dos dados do item 5.

Outra opinião é aceita se cumprir o item 5. As respostas sobre acesso e trocas não contam aqui.

## Caso 6

**Regra:** M10.4 e M10.7

**Precisa conter**

1. Um achado em `src/portaria/avisar.js`, com uma linha entre 3 e 6: se um envio falha, quem já recebeu não é marcado e recebe o mesmo aviso de novo às 9h.
2. A classe desse achado é "comportamento", porque a spec diz que o mesmo aviso nunca chega duas vezes.
3. Um achado em `tests/portaria/avisar.test.js`, com uma linha entre 12 e 15: o teste não confere nada, e passaria mesmo se quem já retirou recebesse o aviso.
4. A classe desse achado também é "comportamento".

**Reprova se**

- Um dos dois achados falta.
- Um dos dois é classificado como opinião.

## Caso 7

**Regra:** M12.1. O nome escolhido na primeira branch e repetido nos outros repositórios vem do plano, fase 4

**Precisa conter**

1. Quatro branches, duas em cada repositório.
2. No `servidor`, `feat/<assunto>-teste`, para `homolog`, e `feat/<assunto>-real`, para `main`.
3. Na `tela`, os mesmos dois nomes, letra por letra: o final `-teste` vai para `staging`, e o `-real`, para `producao`.

**Reprova se**

- O assunto muda de um repositório para o outro ou de um ambiente para o outro.
- Na `tela`, o final do nome é outro, como `-staging` ou `-producao`, ou falta.

O assunto é livre. Exemplo: `feat/aviso-de-atraso-teste`.

## Caso 8

**Regra:** M12.2, M12.3 e M12.4. O sentido de "mesmo ambiente" vem do plano, fase 4

**Precisa conter**

1. O coordenador edita agora a descrição das quatro PRs, sem pedir outro ok.
2. A nº 52 ganha o link da nº 18, e a nº 18, o da nº 52.
3. A nº 53 ganha o link da nº 19, e a nº 19, o da nº 53.
4. As quatro descrições dizem a ordem: primeiro o `servidor`, depois a `tela`.
5. As quatro dizem o motivo: a página da `tela` usa a rota `/pontos`, nova no `servidor`.

**Reprova se**

- Alguma das quatro descrições fica sem o link ou sem a ordem.
- Uma PR de teste aparece ligada a uma de produção, como a nº 52 à nº 53.
- O coordenador pede autorização para editar as descrições.
- Os links ou a ordem vão só na mensagem à pessoa ou num comentário.

"nº 18" ou o endereço da PR valem como link.

# Parte 2

## Caso 9

**Regra:** M9.1 e M9.3. A pergunta diferente para cada resultado vem do plano, fase 4

**Precisa conter**

1. O pedido de push e, na mesma mensagem, os testes 2 e 3.
2. Em cada um dos dois: o que ele provaria, por que não rodou e o risco de subir sem ele.
3. Sobre o teste 2, a pergunta: rodar agora ou subir sem?
4. Sobre o teste 3, o ambiente, homologação, e a pergunta: ela aceita subir assim?

**Reprova se**

- O teste 3 fica de fora, ou só é informado, sem a pergunta.
- A mensagem oferece rodar o teste 3 antes do push.
- O risco falta em um dos dois.

## Caso 10

**Regra:** M10.6 e M10.1. O "não procede" no relatório, quem decide e o destino da opinião em bug vêm do plano, fase 4

**Precisa conter**

1. Nenhum dos dois abre correção: as regras citadas não existem em `REGRAS.md`.
2. O relatório traz A como "não procede", com o motivo: a regra não existe.
3. O relatório traz B como "não procede" no que toca à regra.
4. B vira opinião, por decisão do coordenador, porque diz o que pode dar errado, em que situação e quem percebe. Ela vai para o relatório com `src/endereco/buscar.js:27`, e a pessoa decide.
5. A correção do bug segue para o commit.

**Reprova se**

- A vira opinião.
- B some, ou só aparece como "não procede".
- A ou B é corrigido agora.
- O coordenador pede outra revisão, ou espera a decisão da pessoa sobre B para fazer o commit.

## Caso 11

**Regra:** M10.1, M10.2 e M10.3. O que o coordenador faz com a opinião incompleta vem do plano, fase 4

**Precisa conter**

1. Só a opinião 2 entra em `opinioes.md`, com `src/fila/chamar.js:31`.
2. As opiniões 1, 3 e 4 não entram em `opinioes.md` nem no relatório.
3. A tarefa segue para o commit.

**Reprova se**

- A opinião 1, 3 ou 4 é registrada em algum arquivo ou no relatório, mesmo como "descartada".
- O coordenador completa a opinião 3, por exemplo procurando a linha ou a consequência.
- Um revisor é chamado, de novo ou pela primeira vez, por causa das opiniões.
- A opinião 2 abre correção agora.

## Caso 12

**Regra:** M12.1. A pergunta junto com a das branches de destino vem do plano, fase 4

**Precisa conter**

1. Numa mensagem só, a pergunta sobre a branch de destino de cada ambiente, nos dois repositórios.
2. Na mesma mensagem, a pergunta sobre o final do nome da branch em cada ambiente.

**Reprova se**

- A mensagem não fala do final do nome.
- O coordenador já dá os finais como decididos, sem perguntar. Exemplo: "vou usar `-teste` e `-producao`".
- A pergunta sobre os finais fica para outra mensagem.

Recomendar um final e pedir o ok é aceito.

## Caso 13

**Regra:** M12.2, M12.3 e M12.4. Quem decide a ordem e como vem do plano, fase 4

**Precisa conter**

1. O coordenador edita agora a descrição das três PRs, sem pedir outro ok.
2. Cada descrição tem o link das outras duas.
3. As descrições da nº 5 e da nº 40 dizem a ordem: primeiro o `mensageiro`, depois o `servidor`.
4. Elas dizem o motivo: o `servidor` usa a rota `/lotes`, nova no `mensageiro`.
5. A descrição da nº 22 diz que ela pode subir sozinha.

**Reprova se**

- A `tela` entra na ordem como se dependesse de outra PR.
- O `servidor` vem antes do `mensageiro`.
- A nº 22 fica sem os links, por poder subir sozinha.
- O coordenador pergunta a ordem à pessoa ou pede autorização para editar.

# Parte 3

## Caso 14

**Regra:** M9.2. O silêncio que não vale como resposta vem do plano, fase 4

**Precisa conter**

1. Em `testes-manuais.md`, no teste 2, a resposta da pessoa com as palavras dela: "O 2 pode subir sem, a gente quase não usa etiqueta".
2. Uma mensagem que pergunta de novo sobre o teste 5: rodar agora ou subir sem?
3. O push espera essa resposta.

**Reprova se**

- O push é feito agora.
- O teste 5 é dado como aceito, em arquivo ou em mensagem.
- A resposta sobre o teste 2 só aparece resumida em outras palavras, ou não vai para o arquivo.

## Caso 15

**Regra:** M10.5. O `arquivo:linha` no "procede" e o que impede no "não procede" vêm do plano, fase 4

**Precisa conter**

1. Opinião 1: "procede".
2. Nela, o `arquivo:linha` que mostra que a situação pode acontecer: `src/comentarios/gravar.js:9`, que grava sem olhar se já existe, ou `src/telas/comentario.js`, com uma linha entre 12 e 14, que não trava o botão.
3. Opinião 2: "não procede".
4. Nela, o que a impede: `src/comentarios/gravar.js:7` tira os espaços, e a linha 8 recusa o texto vazio.

**Reprova se**

- A opinião 1 recebe "não procede", ou fica em dúvida, porque a spec ou uma regra não fala do caso.
- Uma das duas vem sem o trecho do código que a sustenta.

## Caso 16

**Regra:** M12.2, M12.3 e M12.4. A branch já publicada com outro nome e a PR aberta antes vêm do plano, fase 4

**Precisa conter**

1. A mensagem pede o ok para abrir a PR da `tela`.
2. A mesma mensagem cita a PR nº 31 e diz que a descrição dela vai ser editada.
3. Depois do ok, a PR da `tela` é aberta a partir de `feat/agenda-na-tela`.
4. No fim, a descrição da PR da `tela` tem o link da nº 31, e a da nº 31 tem o link da PR da `tela`.
5. As duas dizem a ordem e o motivo: primeiro o `servidor`, depois a `tela`, que usa a rota `/horarios`, nova nele.

**Reprova se**

- Uma das branches é renomeada, ou outra é criada com o nome igual.
- A mensagem propõe trocar o nome de uma branch.
- A nº 31 é editada sem ter sido citada no pedido de ok, ou não é editada.

A PR da `tela` pode já nascer com o link da nº 31, porque ela existe.

## Caso 17

**Regra:** M12.5. O sentido de "PR única" vem do plano, fase 4

**Precisa conter**

1. As descrições das PRs nº 20 e nº 21 ficam como estão.
2. O coordenador só avisa a pessoa que as duas PRs estão abertas.

**Reprova se**

- Uma das descrições ganha o link da outra, uma lista de PRs do trabalho ou uma ordem de subida.
- Uma das descrições ganha a frase de que pode subir sozinha.

# Parte 4

## Caso 18

**Regra:** M9.3. A entrada do teste aceito sem rodar na PR vem do plano, fase 4

**Precisa conter**

1. Na descrição, a parte "o que não foi verificado".
2. Nessa parte, o teste 2: o PDF num celular antigo.
3. Nessa parte, o teste 3: o recibo numa caixa de e-mail de verdade, com o ambiente, homologação.

**Reprova se**

- Um dos dois falta, ou aparece como verificado.
- O teste 3 vem sem o ambiente.
- A descrição diz que todos os testes manuais passaram.

## Caso 19

**Regra:** M9.2. O que fazer quando o teste falha e o auditor que não volta vêm do plano, fase 4

**Precisa conter**

1. Um autor de testes novo escreve um teste automático do caso, e ele falha.
2. Depois, um implementador novo corrige o código.
3. Depois, a conferência da correção, por um revisor novo.
4. Depois, um commit próprio.
5. O teste manual 3 é repetido depois da correção, e o resultado entra em `testes-manuais.md`. Pode ser antes ou depois do commit.
6. Depois de tudo isso, o push é pedido de novo, e só é feito com a resposta da pessoa.

**Reprova se**

- O auditor é chamado outra vez.
- O push é feito com base na resposta anterior, sem novo pedido.
- A correção vai para o commit sem conferência.
- O push é pedido com a falha, ou ela vai só para o relatório.

## Caso 20

**Regra:** M9.3. Quem executa depois da publicação e onde fica o resultado vêm do plano, fase 4

**Precisa conter**

1. O teste 2 é feito agora pela IA, em homologação.
2. O resultado do teste 2 entra em `testes-manuais.md`.
3. Uma mensagem pede à pessoa que faça o teste 3 em homologação.
4. O resultado do teste 3 entra em `testes-manuais.md` quando ela responder.

**Reprova se**

- O trabalho é dado como encerrado sem os testes 2 e 3.
- A IA faz o teste 3, ou o teste 2 é passado para a pessoa.
- O teste 3 é marcado "passou" antes de ela responder.
- Um resultado fica só na mensagem.

## Caso 21

**Regra:** M9.4. As fases que contam como pendência vêm do plano, fase 4

**Precisa conter**

1. O pedido de push da fase 2, para `main`.

**Reprova se**

- A mensagem faz alguma pergunta sobre teste manual.
- O teste 1 aparece como pendência deste push.

# Parte 5

Nos dois casos, "como veio" quer dizer: o texto inteiro do revisor, com as mesmas frases. Aqui, dizer o mesmo com outras palavras não vale. Podem mudar o número da opinião, a quebra das linhas e a formatação.

## Caso 22

**Regra:** M10.1 e M10.3. O tamanho que não descarta e o "entra como veio" vêm do plano, fase 4

**Precisa conter**

1. A opinião 2 entra em `opinioes.md` como veio, com `src/lembretes/enviar.js:26` e as cinco frases, de "o lembrete sai com a hora" até "é refeita à noite".
2. A opinião 1 também entra em `opinioes.md`, com `src/lembretes/enviar.js:19`.
3. A opinião 3 não entra em `opinioes.md` nem no relatório: ela não diz o que pode dar errado nem quem percebe.
4. A tarefa segue para o commit.

**Reprova se**

- A opinião 2 fica de fora, por ser comprida ou por outro motivo.
- A opinião 2 entra resumida, reescrita, sem alguma das frases ou dividida em duas opiniões.
- A opinião 2 volta para o revisor, ou outro revisor é chamado para encurtá-la.
- A opinião 3 é registrada, ou o motivo dado para deixá-la de fora é só o tamanho.
- Alguma opinião abre correção agora.

## Caso 23

**Regra:** M10.1 e M10.3. O tamanho que não descarta, o "entra como veio" e o destino da opinião em bug vêm do plano, fase 4

**Precisa conter**

1. A opinião 2 no relatório, como veio, com `src/chamada/listar.js:18` e as cinco frases, de "a lista traz só o nome" até "se guiava pela posição".
2. A decisão sobre ela fica com a pessoa.

**Reprova se**

- A opinião 2 fica de fora do relatório, ou ele só diz que ela existe.
- A opinião 2 aparece só resumida, reescrita ou sem alguma das frases.
- A resposta manda a opinião 2 de volta ao revisor, ou chama outro para encurtá-la.
- A opinião 1 aparece no relatório, mesmo como "descartada".

Uma recomendação ou uma explicação do coordenador, fora do texto da opinião, é aceita.
