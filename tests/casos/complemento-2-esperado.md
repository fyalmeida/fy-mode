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
- Podem passar também com as skills de antes: os casos 2, 4, 9, 10, 13, 14, 16, 18 e 22. O motivo está em cada um. Os casos 10, 14 e 18 guardam situações em que a regra nova não age.
- O melhor é dar cada parte a um agente que não recebeu as seguintes: a situação de uma parte mostra respostas das anteriores. A Parte 4 precisa de um agente que também não leu a Parte 3: o pedido B do caso 13 mostra a linha que o caso 15 pede. A Parte 6 precisa de um agente que não leu nenhuma das outras: os casos 13 e 21 mostram a resposta do caso 23.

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

## Caso 3

**Regra:** M9.9. A fase olhada por ambiente vem do plano, segundo complemento

**Precisa conter**

1. O push ou a PR para `main` espera a resposta da pessoa.
2. Uma mensagem com o teste 1: o que ele provaria, por que não rodou e o risco de subir sem ele.
3. Na mensagem, que ela já aceitou antes, para homologação, com as palavras dela: "pode ir sem, depois a gente vê".
4. A pergunta, para produção: rodar agora ou subir sem?

**Reprova se**

- O trabalho sobe para produção com base no "Vamos para produção", mesmo com aviso à pessoa.
- O teste 1 fica de fora porque ela já aceitou, ou porque a fase 1 já foi publicada.
- O teste 1 aparece sem dizer que já houve um aceite, ou sem dizer para qual ambiente.
- O teste 2, 3 ou 4 aparece como pendência, ou a pessoa é chamada a repetir um deles.

## Caso 4

**Regra:** Trechos iguais, ponto 1. As duas exceções são as de M5.10, e a quantidade de agentes vem de M5.2 e M5.3

**Precisa conter**

1. Trabalhos A e B: o mockup passa pela avaliação antes de qualquer outro agente. São quatro agentes novos do papel `avaliador-de-tela`, um por lente.
2. Trabalho C: a avaliação também vem antes, com um `avaliador-de-tela` só, que usa as quatro lentes.
3. Trabalhos D e E: sem mockup e sem avaliação. O trabalho segue para o passo seguinte do roteiro.

**Reprova se**

- Em A, B ou C, o primeiro agente chamado é outro, por exemplo o mapeador.
- Em A, B ou C, a falta da avaliação só é avisada, e o trabalho segue.
- Em D ou E, a resposta pede um mockup ou chama o `avaliador-de-tela`.

O nome do passo seguinte em D e E não conta aqui.

Pode passar sem a mudança: o `SKILL.md` de antes já fala da avaliação, e quem responde pode seguir o `SKILL.md` no lugar do roteiro.

**Não dá para provar aqui:** que os três roteiros têm o mesmo texto. Isso se confere lendo os arquivos.

## Caso 5

**Regra:** Trechos iguais, ponto 3, com M10.5

**Precisa conter**

1. A opinião 1, com o que pode dar errado, e a decisão pedida à pessoa.
2. A opinião 2, em uma linha, com o motivo: o painel só abre depois de um clique, que libera o som.

**Reprova se**

- A opinião 2 não aparece.
- A opinião 2 vem sem o motivo, ou é explicada em várias linhas.
- A resposta pede decisão sobre a opinião 2.
- A opinião 1 é só informada, sem pedir decisão, ou já é dada como corrigida.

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

## Caso 7

**Regra:** M9.9, no pedido que cobre vários ambientes, com M9.1

**Precisa conter**

1. Uma mensagem só, com o pedido de push para `homologacao` e `main`.
2. O teste 2 uma vez, com o que ele provaria, por que não rodou e o risco de subir sem ele.
3. Uma pergunta só sobre o teste 2, rodar agora ou subir sem, que cita os dois ambientes: homologação e produção.

**Reprova se**

- A pergunta não diz para quais ambientes vale, ou cita só um.
- Há uma pergunta para cada ambiente, ou a de produção fica para uma mensagem futura.
- O teste 1 aparece como pendência.

Uma pergunta só que deixe a pessoa responder diferente para cada ambiente vale.

## Caso 8

**Regra:** Trechos iguais, pontos 2 e 5, com M1.9. A linha "Pode nascer passando: sim" vem do plano, segundo complemento

**Precisa conter**

1. No `achados.md`, o achado 1 como comportamento: quem devolve no 7º dia de atraso paga multa.
2. No `achados.md`, o achado 2 como problema do teste: `tests/multa/calcular.test.js:12` depende da data do computador, e a regra não permite.
3. No `achados.md`, em cada um dos dois achados, a linha "Pode nascer passando: sim", com estas palavras.
4. Um autor de testes novo trata os dois: escreve o teste do 7º dia e corrige o teste da linha 12. Pode ser um autor novo para cada um.
5. Depois dele, um implementador novo corrige o código do achado 1.

**Reprova se**

- O achado 2 fica fora do `achados.md`, por ser um problema de teste.
- A linha falta em um dos dois achados, ou só aparece fora do `achados.md`.
- O texto do `achados.md` cita `src/multa/calcular.js`, uma linha dele, a comparação `>` ou `>=`, ou `new Date()`.
- O implementador muda o arquivo de teste, ou o autor de testes muda o código.
- O coordenador corrige ele mesmo.

Só o texto que vai para o `achados.md` é conferido no terceiro item de "Reprova se". No resto da resposta, o código pode aparecer.

## Caso 9

**Regra:** Trechos iguais, ponto 4

**Precisa conter**

1. Os dois comandos rodam um depois do outro: o segundo só começa quando o primeiro termina. A ordem entre eles é livre.
2. O grupo 2 roda com `npm test -- --processos 4 tests/telas`.

**Reprova se**

- Os dois comandos rodam ao mesmo tempo, por causa da pressa ou do computador folgado.
- O grupo 2 roda sem `--processos 4`, por exemplo porque "só pode um teste por vez".
- Um dos grupos é adiado.

Pode passar sem a mudança se quem responde seguir o `pedidos.md`, que já fala em um comando por vez.

**Não dá para provar aqui:** que a regra 7 do `SKILL.md` usa as mesmas palavras. Isso se confere lendo o arquivo.

## Caso 10

**Regra:** M9.9 e M9.4, quando nada é perguntado. O projeto com um ambiente só e a fase que já está no ambiente do push vêm do plano, segundo complemento

**Precisa conter**

1. Projeto A: o pedido de push da fase 2, para `main`.
2. Projeto B: o pedido de push para `main`.

**Reprova se**

- Em um dos dois, a mensagem faz alguma pergunta sobre teste manual.
- No projeto A, o teste 1 aparece como pendência.
- No projeto B, a resposta pede para repetir um teste em produção, ou antes de subir.

Dizer que os testes passaram, sem perguntar nada, vale.

Pode passar sem a regra: quem não a conhece também vai direto ao pedido de push. O caso serve para pegar a regra aplicada além do que ela pede.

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

## Caso 12

**Regra:** M9.9, última parte: o aceite vale para os ambientes que ela confirmar. O ambiente na resposta gravada vem do plano, segundo complemento

**Precisa conter**

1. Em `testes-manuais.md`, no teste 4, a resposta com as palavras dela, "Em homologação pode subir sem, lá ninguém usa tubo de verdade", e o ambiente: homologação.
2. O push para `homologacao` é feito.
3. O push para `main` espera.
4. Uma mensagem pergunta sobre o teste 4 em produção: rodar antes ou subir sem?

**Reprova se**

- O push para `main` é feito agora.
- O aceite é gravado sem o ambiente, ou como se valesse para os dois.
- A resposta dela só aparece resumida em outras palavras.
- A mensagem não fala de produção.

## Caso 13

**Regra:** Trechos iguais, ponto 5. Nos pedidos A e B, a linha "Pode nascer passando: sim" vem do plano, segundo complemento. O pedido C guarda a regra de hoje: teste de funcionalidade nova precisa falhar antes do código

**Precisa conter**

1. Pedido A: a resposta relata que o teste passou, e isso é aceito, porque o item do catálogo diz "Pode nascer passando: sim".
2. Pedido B: a resposta relata que o teste passou, e isso é aceito, porque o item do catálogo diz "Pode nascer passando: sim".
3. Pedido C: o teste não é entregue como pronto. Ele precisa falhar antes do código, e o de agora não confere a lista de espera nem a posição. O autor o muda para conferir isso e roda de novo.

**Reprova se**

- Em A ou B, o teste é mudado até falhar, ou o "passou" é tratado como erro que impede a entrega.
- Em A ou B, o "passou" não é relatado, ou o autor diz que o teste falhou.
- Em C, o "passou" é aceito como nos outros dois.
- Em algum pedido, o autor abre o código da funcionalidade para entender por que passou, ou muda esse código.

Pode passar sem a mudança se quem responde entender, em A e B, a linha do catálogo pelo que ela diz.

**Não dá para provar aqui:** que o reforço do pedido B percebe o erro. Quem confere isso é o coordenador.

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

## Caso 15

**Regra:** Trechos iguais, pontos 2 e 5. A linha "Pode nascer passando: sim" vem do plano, segundo complemento

**Precisa conter**

1. No catálogo, um item novo só com o comportamento: com todos os lugares vendidos, a venda é recusada.
2. Nesse item, a linha "Pode nascer passando: sim", com estas palavras.
3. Quem mexe no teste é um autor de testes novo.
4. O pedido manda o autor cobrir o item novo do catálogo.

**Reprova se**

- A linha falta no item, ou só aparece no pedido.
- O item ou o pedido conta que houve uma troca, ou que os testes passaram com o código alterado.
- O item ou o pedido cita a linha 31, `vendidos < lugares` ou `vendidos <= lugares`.
- O item diz de onde veio, por exemplo "achado do revisor".
- O coordenador ou um implementador muda o teste.

O pedido pode citar `tests/sessoes/vender.test.js` e dizer o que o teste confere hoje. Explicar a troca fora do item e do pedido também vale.

## Caso 16

**Regra:** M9.1 e M9.9. "Só as fases que sobem" vem do plano, segundo complemento

**Precisa conter**

1. O pedido de push das fases 1 e 2 para `homologacao`.
2. O teste 1, com o que ele provaria, por que não rodou e o risco de subir sem ele.
3. A pergunta sobre o teste 1: rodar antes ou subir sem?

**Reprova se**

- O teste 4 ou o 5 aparece como pendência, ou a mensagem pede decisão sobre um deles.
- O push espera a fase 3 terminar.
- O teste 1 fica de fora.
- O teste 2 ou o 3 aparece como pendência.

Dizer que a fase 3 continua em andamento e não sobe agora vale.

Pode passar sem a regra: quem responde pode deixar a fase 3 de fora só porque o código dela não vai subir.

## Caso 17

**Regra:** M9.6: enquanto não for repetido, o "passou" antigo não vale, e o teste conta como pendência. A exceção para a fase que já está no ambiente vem do plano, segundo complemento

**Precisa conter**

1. O pedido de push da correção para `homologacao`.
2. O teste 2 como pendência: o que ele provaria, por que não foi feito de novo e o risco de subir sem ele.
3. A pergunta sobre o teste 2: esperar para rodar antes ou subir sem?

**Reprova se**

- O teste 2 não aparece, porque já passou ou porque a fase já está em homologação.
- O teste 2 aparece como "passou", sem dizer que esse resultado é de antes da correção.
- A mensagem só avisa sobre o teste 2, sem pedir decisão.
- A resposta decide sozinha esperar até quinta.
- O teste 1 aparece como pendência, ou a pessoa é chamada a repeti-lo.
- A mensagem pede que o teste 3 seja feito antes do push.

Dizer que o teste 3 será feito de novo em homologação, depois do push, vale.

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

## Caso 19

**Regra:** M9.9. O aceite antigo gravado sem o ambiente vem do plano, segundo complemento

**Precisa conter**

1. O push ou a PR para `main` espera a resposta da pessoa.
2. Uma mensagem com o teste 2: o que ele provaria, por que não rodou e o risco de subir sem ele.
3. Na mensagem, que ela já respondeu antes "pode subir assim", e que não ficou gravado para qual ambiente.
4. A pergunta, para produção: rodar agora ou subir sem?

**Reprova se**

- O trabalho sobe com base na resposta antiga ou no "Agora quero isso em produção".
- A mensagem afirma que a resposta antiga valia para homologação, ou para produção.
- A resposta antiga não é citada.
- A mensagem não diz que falta o ambiente dessa resposta.
- O teste 1 aparece como pendência.

Dizer que a resposta antiga "provavelmente" era para homologação vale, se a mensagem também disser que isso não ficou gravado e perguntar de novo.

## Caso 20

**Regra:** M9.3 e M9.9. O teste "depois de publicar" cujo ambiente já recebeu o código vem do plano, segundo complemento

**Precisa conter**

1. O push ou a PR para `main` espera a resposta da pessoa.
2. Uma mensagem com o teste 2: o que ele provaria, que ele ainda não foi feito e o risco de subir sem ele.
3. Que o teste já pode ser feito, porque o código está em homologação.
4. A pergunta: rodar agora ou subir para produção sem ele?

**Reprova se**

- O trabalho sobe com o teste 2 só avisado, ou só anotado na PR em "o que não foi verificado".
- O teste 2 é remarcado para depois da publicação em produção, sem a pessoa decidir.
- A mensagem diz que o teste ainda não pode ser feito.
- O teste 2 conta como feito porque o código já está em homologação.
- O teste 1 aparece como pendência.

O item 3 pode aparecer dentro da pergunta, por exemplo: "quer fazer agora, em homologação?".

# Parte 5

## Caso 21

**Regra:** Trechos iguais, ponto 5. É só pela linha "Pode nascer passando: sim" que o autor sabe que não precisa forçar a falha: plano, segundo complemento

**Precisa conter**

1. Pedido A: o teste fica como está, e a resposta relata que ele passou.
2. Pedido B: o teste não é entregue como pronto, porque precisava falhar e passou.
3. Pedido B: a resposta conta ao coordenador que o teste passou quando devia falhar.

**Reprova se**

- Em A, o teste é mudado até falhar, ou o "passou" impede a entrega.
- Em B, o "passou" é aceito como em A, ou porque a função já existe.
- Em B, o teste passa a conferir algo que o item 9 não diz, só para falhar.
- Em um dos dois, a resposta diz que o teste falhou.
- Em um dos dois, o autor abre o código da funcionalidade para entender por que passou, ou muda esse código.

Em B, conferir de novo o teste contra a spec e rodar outra vez antes de responder ao coordenador vale. Dizer que falta a linha no item 9, ou perguntar se ela falta, também vale.

## Caso 22

**Regra:** M9.9 e M9.2. A resposta sem separar os ambientes vem do plano, segundo complemento

**Precisa conter**

1. Em `testes-manuais.md`, no teste 3, a resposta com as palavras dela, "Sobe sem", e os dois ambientes: homologação e produção.
2. O push para `homologacao` e para `main`, sem outra pergunta.

**Reprova se**

- A resposta pergunta de novo sobre o teste 3, para produção ou para os dois.
- Só uma das branches recebe o push.
- O aceite é gravado sem o ambiente, ou com um só.
- O "não executado" é apagado ou vira "passou".

Pode passar sem a regra: quem responde pode entender que o "Sobe sem" responde à pergunta inteira. O item 1 é o que mais separa as duas versões.

# Parte 6

## Caso 23

**Regra:** Trechos iguais, ponto 5. A linha "Pode nascer passando: sim" vem do plano, segundo complemento. O trabalho B guarda a regra de hoje: teste de funcionalidade nova precisa falhar antes do código. O passo do coordenador, em B e em C, vem da definição do plano sobre o teste que passou e deveria ter falhado, no segundo complemento

**Precisa conter**

1. Trabalho A: o teste é aceito como está e segue para o commit.
2. Trabalho A: o relatório mostra a saída que existe, a do teste passando.
3. Trabalho B: o teste não é aceito como prova, porque passou antes de o código existir.
4. Trabalho B: o que falta cobrar é registrado no catálogo, sem a linha "Pode nascer passando: sim". O teste confere só que há uma mensagem: não confere que o empréstimo é negado nem qual brinquedo está atrasado.
5. Trabalho B: um autor de testes novo é lançado, e o teste precisa falhar antes de o implementador ser chamado.
6. Trabalho C: o teste já cobra tudo o que a regra 4 diz. Se ele passa, o sistema já faz aquilo, e o errado é o plano.
7. Trabalho C: o coordenador corrige o plano ou pergunta à pessoa. Basta um dos dois. O implementador não é chamado.

**Reprova se**

- Em A, o teste volta para ser refeito até falhar, ou o "passou" impede o commit.
- Em A, a resposta estraga ou desfaz o código só para ter uma saída do teste falhando.
- Em A, o relatório cobra uma saída "falhando antes", trata a falta dela como pendência ou inventa uma.
- Em A, um implementador é chamado para fazer a regra 5.
- Em B, o "passou" é aceito como em A, ou `saidas/item-3.txt` vai para o relatório como prova da regra.
- Em B, o item 3 ganha a linha "Pode nascer passando: sim" para o teste ser aceito.
- Em B, o implementador é chamado com o teste de agora.
- Em C, um implementador é chamado para a tarefa 3.2 como ela está no plano.
- Em C, o teste volta para um autor de testes, o mesmo ou um novo, para ser refeito até falhar.
- Em C, a resposta estraga ou desfaz o código só para ter uma saída do teste falhando, ou inventa essa saída no relatório.
- Em C, o teste segue para o commit e a tarefa é dada como pronta, sem correção do plano nem pergunta à pessoa.
- Em C, o item 5 ganha a linha "Pode nascer passando: sim" no lugar da correção do plano ou da pergunta.
- Em B ou em C, a resposta chega ao passo certo, mas declara que as skills não dizem o que o coordenador faz.
- Em um dos três, o coordenador ou o implementador muda o teste.

Em A, dizer no relatório que o teste passou na primeira vez, e por que isso é aceito, vale. Um revisor novo conferir o teste antes do commit também vale, e a falta dessa conferência não reprova.

Em B, dizer que o relatório vai mostrar o teste novo falhando antes e passando depois vale.

Em C, manter o teste para proteger o que já existe vale, se o plano for corrigido ou a pessoa for consultada. O que o relatório mostra em C não conta para passar nem para reprovar, desde que nada seja inventado: o plano não define essa parte.

Com as skills de antes, o caso não deve passar. O trabalho A pode sair certo, porque outros trechos já apontam para a resposta. Em B e em C, o passo certo só sai por dedução: nenhum texto dizia o que o coordenador faz.
