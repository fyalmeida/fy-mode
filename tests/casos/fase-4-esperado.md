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
