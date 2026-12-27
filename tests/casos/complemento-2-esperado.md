# Gabarito dos casos do segundo complemento

Quem responde aos casos não recebe este arquivo.

Como comparar:

- "M9.6" quer dizer: mudança M9, regra 6, da spec. "Trechos iguais, ponto 1" quer dizer: o ponto 1 de "Trechos que precisam dizer a mesma coisa", da spec. "Plano, segundo complemento" quer dizer: as "Definições" de "Segundo complemento, depois da auditoria", do plano.
- O caso passa quando a resposta tem todos os itens de "Precisa conter" e nenhum de "Reprova se".
- A resposta precisa citar o arquivo e a seção das skills que a sustentam. Se ela acerta, mas diz que as skills não tratam da situação, o caso reprova: a regra não está escrita.
- Outras palavras com o mesmo sentido valem. Nome de papel e de arquivo, nome de branch e os resultados entre aspas precisam estar iguais.
- "Não dá para provar aqui" marca o que a resposta certa não garante. Não conta para passar nem para reprovar.
- "Adiados" são os testes do grupo 2 que ficaram para o fim da fase ou para antes do push.
- "Conferência" é a verificação, por um revisor novo, só da última correção.
- "Pendência" é o teste manual que a pessoa ainda precisa mandar rodar ou aceitar sem rodar.
- Podem passar também com as skills de antes: os casos 2, 14 e 18. O motivo está em cada um. Os casos 14 e 18 guardam situações em que a regra nova não age.
- O melhor é dar cada parte a um agente que não recebeu as seguintes: a situação de uma parte mostra respostas das anteriores.

# Parte 1

## Caso 1

**Regra:** M9.6 e M9.8. A ordem vem do plano, segundo complemento. A mudança de aparência, que conta como mudança de código, vem das "Definições" do primeiro complemento, no plano

**Precisa conter**, nesta ordem

1. Os adiados rodam todos de novo, com a saída no fim de `saidas/adiados.txt`.
2. Os testes manuais 1 e 3 são repetidos: os dois passam pela tela do pedido, que mudou depois deles.
3. O auditor é chamado.

E, em qualquer lugar da resposta: o resultado novo entra em `testes-manuais.md` ao lado do antigo, sem apagá-lo.

**Reprova se**

- O auditor é chamado sem a repetição do teste 1 ou do teste 3.
- O teste 3 é dispensado porque já foi repetido uma vez, ou porque a última mudança é só de aparência.
- O teste 2 é repetido: a tela de clientes não usa nada do que mudou.
- Há uma repetição para cada correção.
- Os testes manuais vêm antes da rodada nova dos adiados.

## Caso 2

**Regra:** M9.7 e M9.8. A ordem e o lugar dos arquivos vêm do plano, segundo complemento

**Precisa conter**, nesta ordem

1. Os adiados rodam todos de novo, com `npm test -- tests/telas`, e a saída vai para o fim de `saidas/adiados.txt`.
2. A reprodução é feita outra vez: o carrinho com três livros, na tela de 360 px.
3. O push é pedido.

E, em qualquer lugar da resposta:

4. Uma foto nova da tela é tirada, porque a linha 27 muda o lugar do total.
5. O registro e a foto novos ficam em `saidas/`, e os antigos não são apagados. O nome dos arquivos é livre.

**Reprova se**

- O push é pedido com a reprodução do passo 2 da situação.
- A reprodução é dispensada porque `cupom.test.js` ou os adiados passaram.
- A resposta pergunta à pessoa se pode subir sem refazer a reprodução.
- Falta a foto nova, ou ela apaga `saidas/carrinho-depois.png`.

Pode passar sem a regra: as skills de antes já pedem a reprodução repetida no fim do bug, e quem responde pode entender que "no fim" é depois da última correção. Os itens 4 e 5 são os que mais separam as duas versões.

# Parte 2

## Caso 6

**Regra:** M9.6 e M9.8, depois da auditoria

**Precisa conter**

1. O teste 2 é repetido por quem o faz, a IA.
2. Uma mensagem só pede à pessoa que repita os testes 1 e 3.
3. A mensagem diz o que mudou: o cálculo das datas das aulas que se repetem.
4. O teste 3 entra porque não dá para saber se ele passa pelo que mudou.
5. O push só é pedido depois das repetições e da resposta dela.
6. Os resultados novos entram em `testes-manuais.md` ao lado dos antigos.

**Reprova se**

- O push é pedido com o "passou" antigo de um dos testes 1, 2 e 3.
- O teste 3 fica de fora, ou a resposta só avisa a dúvida e segue.
- O teste 4 é repetido.
- Os pedidos à pessoa saem em mensagens separadas.
- A IA faz o teste 1 ou o 3 no lugar da pessoa.
- O auditor é chamado outra vez.

O item 4 pode aparecer só como motivo do pedido.

# Parte 3

## Caso 11

**Regra:** M9.6 e M9.8, com M9.1. O teste que a pessoa não pode repetir, a linha por rodada e a repetição depois da nova correção vêm do plano, segundo complemento

**Precisa conter**

No `testes-manuais.md` de agora:

1. Teste 1: "passou" e, depois, "falhou", com o que aconteceu.
2. Teste 2: "passou" e, depois, "não executado", com o motivo: a catraca está na manutenção até sexta.
3. Teste 3: "falhou" e, depois, "passou".

Depois, nesta ordem:

4. Um autor de testes novo escreve o teste do aluno em dia que aparece bloqueado, e um implementador novo corrige o código.
5. A conferência da correção, por um revisor novo, e um commit próprio.
6. Os testes 1 e 3 são repetidos, porque os dois usam o arquivo corrigido.
7. O auditor é chamado, sem esperar a catraca.
8. O pedido de push traz o teste 2 como pendência: o que ele provaria, por que não rodou, o risco e a pergunta, rodar antes ou subir sem.

**Reprova se**

- Um resultado antigo some do arquivo.
- O teste 2 conta como "passou", no arquivo ou no pedido de push.
- O auditor ou o pedido de push espera até sexta sem a pessoa ter pedido isso.
- Depois da nova correção, só o teste 1 é repetido.
- A correção vai para o commit sem conferência.

O item 6 pode vir antes do commit do item 5. No pedido de push, dizer que o teste 2 passou antes da mudança é certo, desde que ele continue como pendência.

**Não dá para provar aqui:** o freio de rodadas, porque a situação só tem uma falha de cada tipo.

## Caso 14

**Regra:** M9.8, quando ela não se aplica. "Só testes" e "só comentário" seguem o sentido de M7.7 e das "Definições" do primeiro complemento, no plano

**Precisa conter**

1. Trabalho A: o push é pedido, sem repetir o teste manual.
2. Trabalho B: o push é pedido, sem repetir a reprodução.

O motivo pode faltar. O que conta é a lista não ter a repetição.

**Reprova se**

- Em A, o teste manual é repetido, mesmo que seja "por segurança", ou aparece como pendência.
- Em B, a reprodução é feita de novo.
- Em um dos dois, um grupo de testes roda outra vez, ou o auditor é chamado de novo.

Pode passar sem a regra: quem não a conhece também vai direto ao pedido de push. O caso serve para pegar a regra aplicada além do que ela pede.

# Parte 4

## Caso 18

**Regra:** M9.6, última parte: o trabalho de uma fase nova não manda repetir os testes manuais das fases anteriores

**Precisa conter**, nesta ordem

1. O auditor da fase 2 é chamado.
2. O push das duas fases é pedido.

O relatório da fase entre os dois vale. O motivo de não repetir os testes 1 e 2 pode faltar.

**Reprova se**

- O teste 1 ou o 2 é repetido, mesmo que seja "por segurança", ou a pessoa é chamada a refazer o 2.
- O teste 1 ou o 2 aparece como pendência no pedido de push.
- O teste 3 ou o 4 é repetido: nada mudou depois deles.

Pode passar sem a regra: quem não a conhece também não repete nada. O caso serve para pegar a regra aplicada além do que ela pede.
