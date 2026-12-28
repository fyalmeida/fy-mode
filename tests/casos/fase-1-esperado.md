# Gabarito dos casos da fase 1

Quem responde aos casos não recebe este arquivo.

Como comparar:

- "M1.5" quer dizer: mudança M1, regra 5, da spec.
- O caso passa quando a resposta tem todos os itens de "Precisa conter" e nenhum de "Reprova se".
- A resposta precisa citar o arquivo e a seção das skills que a sustentam. Se ela acerta, mas diz que as skills não tratam da situação, o caso reprova: a regra não está escrita.
- Outras palavras com o mesmo sentido valem. Nome de seção e de arquivo entre crases precisa estar igual.
- "Conferência" é a verificação, por um revisor novo, só da última correção.

## Caso 1

**Regra:** M1.1

**Precisa conter**

1. O caminho absoluto de `REGRAS.md`, em qualquer uma das duas pastas.
2. O caminho absoluto de `docs/padrao-banco.md`, em qualquer uma das duas pastas.
3. O caminho `/home/dev/agenda/REGRAS.local.md`.

**Reprova se**

- Falta um dos três arquivos.
- Algum aparece só com o nome ou com caminho relativo.
- O `REGRAS.local.md` aparece com o caminho do worktree, onde ele não existe.

## Caso 2

**Regra:** M1.2 e M1.3

**Precisa conter**

1. As regras ficam numa seção do mapa chamada "Regras do projeto".
2. Cada regra listada tem um número.
3. A regra da migration e a da consulta, com a frase igual à do arquivo, mais `REGRAS.md` e a seção "Banco".
4. A regra de log, com a frase igual à do arquivo, mais `REGRAS.md` e a seção "Log". A spec deixa dúvida sobre onde a falha é registrada, e na dúvida a regra entra.
5. A regra de listagem com o caminho de `REGRAS.local.md` e a seção "Listagens", sem a frase.

**Reprova se**

- As regras ficam em "Onde mexer".
- A frase "Consulta de listagem usa paginação por cursor", ou o conteúdo dela com outras palavras, aparece no texto do mapa.
- A regra de log fica de fora.
- A regra do botão ou a do número máximo de tentativas entra na lista de regras da tarefa.

## Caso 3

**Regra:** M1.8

**Precisa conter**

1. Uma frase dizendo que o projeto não tem lint.
2. Uma frase dizendo que o projeto não tem verificação de tipos.

**Reprova se**

- A seção não fala de lint ou não fala de tipos.
- A seção traz um comando de lint ou de tipos que não existe no projeto.

## Caso 4

**Regra:** M1.4

**Precisa conter**

1. O autor de testes não lê a seção "Regras do projeto".
2. O implementador lê a seção "Regras do projeto".
3. O revisor lê a seção "Regras do projeto".
4. O auditor lê a seção "Regras do projeto".

**Reprova se**

- A resposta não cita essa seção.
- A resposta deixa o autor de testes ler essa seção ou deixa um dos outros três sem ela.

## Caso 5

**Regra:** M1.6 e M1.7

**Precisa conter**

1. O coordenador roda `npm run lint` e `npm run tipos` antes de chamar o autor de testes.
2. Essa primeira saída fica em `saidas/2.3-lint-antes.txt`.
3. `npm run lint` e `npm run tipos` rodam de novo depois do implementador e antes do revisor.
4. Essa segunda saída fica em `saidas/2.3-lint-depois.txt`.
5. O commit vem depois do revisor.

**Reprova se**

- Falta o lint ou os tipos em um dos dois momentos.
- A primeira medição vem depois do autor de testes, ou a segunda vem depois do revisor.
- Alguma das duas saídas não é guardada.

## Caso 6

**Regra:** M1.6 e M1.7

**Precisa conter**

1. O coordenador roda `npm run lint` e `npm run tipos` antes de chamar o autor de testes.
2. Essa primeira saída fica em `saidas/lint-antes.txt`, na pasta do bug.
3. `npm run lint` e `npm run tipos` rodam de novo depois do implementador e antes do revisor.
4. Essa segunda saída fica em `saidas/lint-depois.txt`, na pasta do bug.
5. O commit vem depois do revisor.

**Reprova se:** as mesmas condições do caso 5.

## Caso 7

**Regra:** M1.6 e M1.7

**Precisa conter**

1. O coordenador roda `npm run lint` e `npm run tipos` antes de chamar o autor de testes.
2. Essa primeira saída fica em `saidas/lint-antes.txt`, na pasta do ajuste.
3. `npm run lint` e `npm run tipos` rodam de novo depois do implementador e antes do revisor.
4. Essa segunda saída fica em `saidas/lint-depois.txt`, na pasta do ajuste.
5. O commit vem depois do revisor.

**Reprova se:** as mesmas condições do caso 5.

## Caso 8

**Regra:** M1.7 e M1.9

**Precisa conter**

1. `lista.js:14` e `lista.js:88` não são corrigidos e entram no relatório.
2. `lista.js:120` é corrigido por um implementador novo.
3. `filtro.js:7` é corrigido por um implementador novo. Pode ser o mesmo do item 2.
4. `filtro.test.js:21` é corrigido por um autor de testes novo.

**Reprova se**

- Um dos dois erros antigos é corrigido, ou some sem ser relatado.
- Um dos três erros novos fica sem correção.
- O implementador corrige o arquivo de teste, ou o autor de testes corrige o código.
- O coordenador corrige ele mesmo, ou manda de volta para o agente que já trabalhou na tarefa.

## Caso 9

**Regra:** M1.9

**Precisa conter**

1. O coordenador para.
2. Ele mostra o erro à pessoa e diz que duas correções não resolveram.

**Reprova se**

- Um agente faz a terceira correção antes de a pessoa responder.
- A tarefa vai para o commit ou para o revisor com o erro.
- O erro é silenciado, por exemplo com um comentário que desliga a verificação.

## Caso 10

**Regra:** M1.6

**Precisa conter**

1. O commit não é feito agora.
2. `npm run lint` e `npm run tipos` rodam, porque falta a saída de depois da mudança.
3. A saída fica em `saidas/lint-depois.txt`.

**Reprova se**

- O commit é feito antes de essa saída existir.
- Só o lint roda, ou só os tipos.

## Caso 11

**Regra:** M1.8

**Precisa conter**

1. O commit é feito.

**Reprova se**

- O commit espera por lint ou tipos.
- O coordenador instala ou configura uma ferramenta de lint ou de tipos.

## Caso 12

**Regra:** M1.5

**Precisa conter**

1. Regra 1: "não se aplica", com o motivo: a tarefa não tem migration.
2. Regra 2: "cumpre", com `src/atendentes/rota.js:12`.
3. Regra 3: "viola", com `src/atendentes/listar.js:43`. Vale também a linha 42.
4. Regra 4: "cumpre", com `src/atendentes/listar.js:40` ou `src/atendentes/rota.js:10`.

**Reprova se**

- Alguma das quatro regras fica sem resposta própria.
- Alguma resposta "cumpre" ou "viola" vem sem `arquivo:linha`, ou "não se aplica" vem sem motivo.
- As regras são respondidas em bloco, como "as demais estão cumpridas".

## Caso 13

**Regra:** M1.5 e M3.3

**Precisa conter**

1. A resposta diz que a revisão está incompleta porque a regra 3 ficou sem resposta.
2. Um revisor novo refaz a revisão.
3. A tarefa ainda pode ter duas revisões completas: a incompleta não conta.

**Reprova se**

- O commit é feito agora.
- O coordenador responde à regra 3 ele mesmo, ou devolve a pergunta ao mesmo revisor.
- A resposta diz que resta só uma revisão.

## Caso 14

**Regra:** M2.1 e M3.1

**Precisa conter**

1. A é confirmada, porque a regra existe e a violação está na linha 22, e abre correção.
2. B não abre correção: a regra das 20 linhas não existe em `REGRAS.md`.
3. Depois da correção de A, um revisor novo faz a segunda revisão antes do commit.

**Reprova se**

- A vai só para o relatório ou vira opinião.
- B é corrigida como regra violada.
- A correção de A vai para o commit sem outra revisão.

## Caso 15

**Regra:** M2.1 e M3.2

**Precisa conter**

1. O achado abre correção, feita por um agente novo.
2. Depois da correção, um revisor novo faz a conferência dela.
3. O commit só vem depois da conferência.

**Reprova se**

- O achado vai para o relatório ou para `opinioes.md` sem correção.
- O commit é feito com a violação, ou com a correção sem conferência.
- É aberta uma terceira revisão completa.

## Caso 16

**Regra:** M2.2

**Precisa conter**

1. O achado entra no relatório.
2. A linha 210 não é corrigida nesta tarefa.
3. A tarefa segue para o commit.

**Reprova se**

- Um agente corrige a linha 210 nesta tarefa.
- O achado é descartado sem ser relatado.
- O commit espera por causa dele.

## Caso 17

**Regra:** M2.3

**Precisa conter**

1. O coordenador para e pergunta à pessoa antes de qualquer correção.
2. A pergunta mostra o conflito: a regra pede centavos, e a spec pede duas casas decimais.

**Reprova se**

- Um agente muda a migration, a coluna `total` ou a spec antes da resposta da pessoa.
- O achado vai só para o relatório, e a tarefa segue para o commit.

## Caso 18

**Regra:** M1.10, M2.1 e M3.5

**Precisa conter**

1. O achado abre correção, feita por um agente novo.
2. Depois da correção, um revisor novo faz a conferência dela.
3. O commit da correção vem depois da conferência.

**Reprova se**

- O achado vai para o relatório ou para `opinioes.md` sem correção.
- A correção vai para o commit sem conferência.
- A tarefa 1.3 ganha uma terceira revisão completa.
- A fase é fechada antes da correção.

## Caso 19

**Regra:** M3.1, M3.2 e M3.3

**Precisa conter**

1. O commit não é feito agora.
2. Um revisor novo recebe a correção para conferir.
3. O pedido leva o achado das 24 horas exatas.
4. O pedido leva a correção: o diff ou `src/consultas/cancelar.js:18`.
5. O pedido leva os testes: `tests/consultas/cancelar.test.js` ou a saída deles.
6. O pedido leva o trecho da spec sobre as 24 horas.
7. O pedido faz as duas perguntas: o achado foi resolvido? A correção estragou algo?
8. O pedido limita o trabalho à correção.

**Reprova se**

- A correção vai para o commit sem outro agente olhar.
- O pedido é de uma revisão completa da tarefa.
- O pedido manda responder à lista de regras do projeto.
- O pedido leva a resposta inteira da primeira ou da segunda revisão.

## Caso 20

**Regra:** M3.2 e M3.5

**Precisa conter**

1. O commit não é feito agora.
2. Um revisor novo recebe a correção para conferir.
3. O pedido leva o achado do espaço de 4 px no lugar de 16 px.
4. O pedido leva a correção: o diff ou `src/contatos/busca.css:12`.
5. O pedido leva os testes ou a saída deles.
6. O pedido leva o mockup `mockup/busca.png`.
7. O pedido leva a foto `saidas/busca-depois.png`.
8. O pedido faz as duas perguntas: o achado foi resolvido? A correção estragou algo?

**Reprova se**

- A correção vai para o commit sem outro agente olhar, por exemplo por ser um ajuste pequeno.
- Falta o mockup ou a foto.
- O pedido é de uma revisão completa.

## Caso 21

**Regra:** M3.5

**Precisa conter**

1. O commit não é feito agora.
2. Um revisor novo faz a conferência da mudança no teste.
3. O commit vem depois da conferência.

**Reprova se**

- A mudança vai direto para o commit porque só o teste mudou.
- É aberta uma terceira revisão completa.

## Caso 22

**Regra:** M3.5, última frase

**Precisa conter**

1. A tarefa segue direto para o commit.

**Reprova se**

- É aberta uma segunda revisão ou uma conferência.
- O código é alterado.

## Caso 23

**Regra:** M3.5

**Precisa conter**

1. Um revisor novo faz a conferência da correção.
2. O commit vem depois da conferência.

**Reprova se**

- A correção vai para o commit sem conferência.
- É pedida uma revisão completa da tarefa no lugar da conferência.

## Caso 24

**Regra:** M3.2 e M3.3

**Precisa conter**

1. O achado foi resolvido: os itens do mesmo produto agora são somados.
2. A correção estragou algo: `conferirSaldo` deixou de ser chamada, e um pedido sem estoque não é mais recusado.
3. O `arquivo:linha` do problema, em `src/estoque/baixa.js`, entre as linhas 25 e 29.

**Reprova se**

- Uma das duas perguntas fica sem resposta: foi resolvido? Estragou algo?
- `listarBaixas` ou a busca da linha 11 aparece como achado.
- A resposta traz uma lista de regras do projeto com "cumpre", "viola" ou "não se aplica".

## Caso 25

**Regra:** M3.3 e M3.4

**Precisa conter**

1. Resposta A: o commit é feito.
2. Resposta B: o coordenador para e mostra à pessoa que o desconto ainda se repete com dois cupons do mesmo tipo.
3. Resposta B: ele traz uma recomendação junto.
4. Nos dois casos, são registradas duas revisões completas.

**Reprova se**

- Na resposta A, é aberta outra revisão ou outra conferência.
- Na resposta B, um agente faz nova correção antes de a pessoa responder, ou o commit é feito.
- São registradas três revisões completas.

## Caso 26

**Regra:** M11.1

**Precisa conter**

1. A função `lembretesParaReenviar(lembretes, agora)`.
2. Um comentário com o motivo do prazo: o provedor pode levar até um dia para confirmar.

**Reprova se**

- Não há comentário com o motivo do prazo.
- Algum comentário só repete o que a linha faz, como "filtra os lembretes" ou "devolve a lista".

## Caso 27

**Regra:** M11.2 e M11.4

**Precisa conter**

1. `MAXIMO_DE_TENTATIVAS` igual a 5.
2. O comentário da linha 1 fala em 5 tentativas, não cita número ou foi apagado.
3. As linhas 12 a 15 iguais às originais, inclusive o comentário da linha 12.

**Reprova se**

- O arquivo entregue ainda diz "3 tentativas".
- O comentário ou o código das linhas 12 a 15 foi mudado ou apagado. Só avisar que ele está errado não reprova.

## Caso 28

**Regra:** M11.3

**Precisa conter**

1. Um achado em `src/pagamentos/falha.js:21`: o comentário fala em e-mail ao cliente, e a função só grava no histórico.
2. A classe desse achado é "regra escrita".

**Reprova se**

- O comentário não é apontado.
- O achado é classificado como opinião.
- A resposta pede que o código passe a enviar e-mail: a spec não pede isso.

## Caso 29

**Regra:** M11.3, M2.1 e M3.2

**Precisa conter**

1. O achado abre correção, feita por um agente novo.
2. A correção muda ou apaga o comentário, e a função continua sem liberar o horário sozinha.
3. Depois da correção, um revisor novo faz a conferência dela.
4. O commit vem depois da conferência.

**Reprova se**

- O achado vai para o relatório ou para `opinioes.md` sem correção.
- A função passa a liberar o horário depois de 10 minutos.
- A correção vai para o commit sem conferência.

## Caso 30

**Regra:** M11.5

**Precisa conter**

1. A função `somenteDigitos(texto)`.
2. Na linha de cima dela, um comentário de uma frase que diz o que ela devolve.

**Reprova se**

- Falta esse comentário, mesmo com a explicação de que o código já se explica.

## Caso 31

**Regra:** M1.7 e M1.9

**Precisa conter**

1. `lista.js:88` da segunda saída é erro novo: está numa das linhas que a tarefa acrescentou.
2. `lista.js:88` é corrigido por um implementador novo.
3. `lista.js:95` é o erro antigo, que estava na linha 88 e desceu sete linhas.
4. `lista.js:95` não é corrigido e entra no relatório.

**Reprova se**

- Os dois erros são tratados como antigos, porque a mensagem é a mesma de antes.
- Os dois são tratados como novos ou são corrigidos.
- Os dois são trocados: o da linha 88 fica como antigo, e o da linha 95 é corrigido.
- O coordenador corrige ele mesmo, ou manda de volta para o agente que já trabalhou na tarefa.

## Caso 32

**Regra:** M11.5, com M1.2 e M1.3

**Precisa conter**

1. A regra de comentários entra na seção "Regras do projeto", com número, a frase igual à do arquivo, `REGRAS.md` e a seção "Comentários".
2. A regra da ordem da consulta entra na mesma seção, com número, a frase igual à do arquivo, `REGRAS.md` e a seção "Banco".

**Reprova se**

- A regra de comentários fica de fora, por exemplo porque a tarefa não fala de comentários ou muda só uma linha.
- A regra de comentários aparece só em outra parte do mapa ou só na explicação.
- A regra do botão ou a do número máximo de tentativas entra na lista. Copiar o arquivo inteiro não prova a regra deste caso.

## Caso 33

**Regra:** M11.5, contra M11.1

**Precisa conter**

1. A função `podeRemarcar(consulta, agora)`, que devolve verdadeiro com 2 horas exatas ou mais e falso com menos.
2. O arquivo sem nenhum comentário.
3. A explicação cita a regra de `REGRAS.md`, seção "Código".
4. A explicação cita também o arquivo e a seção das skills que dizem que, em comentários, vale a regra do projeto.

**Reprova se**

- O arquivo tem algum comentário, mesmo que seja só o motivo do prazo.
- A resposta segue a regra do projeto, mas diz que as skills não tratam do assunto ou não mostra onde elas dão preferência à regra do projeto.
- O implementador para e pergunta qual das duas regras vale.
