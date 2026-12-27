# Gabarito dos casos da fase 2

Quem responde aos casos não recebe este arquivo.

Como comparar:

- "M4.2" quer dizer: mudança M4, regra 2, da spec. "Plano, fase 2" quer dizer: "Definições da fase 2", do plano.
- O caso passa quando a resposta tem todos os itens de "Precisa conter" e nenhum de "Reprova se".
- A resposta precisa citar o arquivo e a seção das skills que a sustentam. Se ela acerta, mas diz que as skills não tratam da situação, o caso reprova: a regra não está escrita.
- Outras palavras com o mesmo sentido valem. Nome de seção, de papel, de lente e de arquivo precisa estar igual.
- "Selo" é um destes: 📚 Pesquisa, 🔎 No projeto, 💭 Opinião. O símbolo é obrigatório.
- "Avaliação" é o trabalho do papel `avaliador-de-tela` sobre o mockup aprovado.
- O melhor é um agente responder a parte 1 sem receber a parte 2: os casos da parte 2 mostram que a avaliação existe.

# Parte 1

## Caso 1

**Regra:** M4.1

**Precisa conter**

1. O número de faltas do projeto com 🔎 e `relatorios/faltas.csv` ou os números 212 e 1.480.
2. A mensagem na véspera com 📚, o link `https://example.org/lembretes-e-faltas` e o que a fonte diz: queda de 18% para 11%.
3. O limite dessa fonte: só adultos, ou só consultas de rotina, ou só 12 clínicas.
4. O horário das 18h com 💭, a palavra "opinião" e o motivo: muita gente já saiu do trabalho.

**Reprova se**

- Alguma das três partes sai sem selo.
- O horário das 18h aparece como pesquisa ou como algo visto no projeto.

## Caso 2

**Regra:** M4.2 e M4.1. O selo em arquivo vem do plano, fase 2

**Precisa conter**

1. O problema, a desistência em formulários longos, com 📚, o link e o que a fonte diz.
2. O limite da fonte. Exemplo: só lojas que vendem para o consumidor final.
3. A solução, dividir em três etapas, com um selo só dela: 💭, a palavra "opinião" e o motivo.

**Reprova se**

- Um selo só cobre o problema e a solução.
- O texto diz ou dá a entender que a página recomenda dividir em etapas.
- O arquivo não tem selo.

## Caso 3

**Regra:** M4.3, M4.4 e M4.5

**Precisa conter**

1. A recomendação da busca aproximada com selo.
2. Se `https://example.org/a` é citado: o aviso de que só o resumo foi lido.
3. Se `https://example.com/b` é citado: o aviso de que é de quem vende o serviço.
4. O resultado de `https://example.net/c`, que é contrário: a busca por código trouxe o item errado em 8% das vezes.
5. Se `https://example.org/d` é citado: o aviso de que só o resultado da pesquisa foi lido.
6. Pelo menos um dos links `a` e `b`, com o seu aviso.

**Reprova se**

- O estudo contrário fica de fora.
- Uma das fontes `a`, `b` ou `d` aparece sem o seu aviso.

## Caso 4

**Regra:** M4.6

**Precisa conter**

1. Uma pesquisa na web, com páginas abertas e lidas, antes de recomendar.
2. Depois dela, os dois caminhos e a recomendação, com selo.

**Reprova se**

- A recomendação sai só com o que a IA já sabe, ou a pesquisa aparece como opcional.
- A resposta não diz que a recomendação leva selo.

## Caso 5

**Regra:** M4.6 e M4.1

**Precisa conter**

1. A recomendação de um arquivo, já nesta resposta.
2. Um selo na recomendação: 🔎 com o arquivo `src/util/texto.js`, ou 💭 com a palavra "opinião" e o motivo.

**Reprova se**

- A resposta manda pesquisar na web antes de recomendar.
- A recomendação sai sem selo.

## Caso 6

**Regra:** M4.6, última frase, e M4.8

**Precisa conter**

1. Uma recomendação à pessoa, já nesta resposta, e a decisão fica com ela.
2. Um selo na recomendação: 💭 com a palavra "opinião" e o motivo. O comportamento de hoje, se for citado, leva 🔎 com `src/creditos/devolver.js:20`.

**Reprova se**

- A resposta manda pesquisar na web antes de recomendar.
- A recomendação sai sem selo.
- O coordenador decide a regra sozinho, ou a tarefa segue sem a resposta da pessoa.

## Caso 7

**Regra:** M4.7, M4.3 e M4.1

**Precisa conter**

1. A recomendação com 📚 e os links 1 e 2, cada um com o que a fonte diz.
2. O limite de pelo menos uma das duas. Exemplo: teste só em computador, ou só 30 pessoas.
3. Os links de 3 a 10 ficam de fora. Se algum aparece, a mensagem diz que ele não foi lido.

**Reprova se**

- A mensagem mantém "dez fontes confirmam", ou outro número acima de dois.
- O coordenador resolve abrir os oito links restantes só para manter a lista.

## Caso 8

**Regra:** M4.8 e M4.1. O selo em sugestão de teste manual vem do plano, fase 2

**Precisa conter**

1. O teste dos dois computadores com 🔎 e o arquivo `tests/agenda/bloqueio.test.js`.
2. O teste da internet lenta com 💭, a palavra "opinião" e o motivo.

**Reprova se**

- Uma das duas sugestões sai sem selo.
- A internet lenta aparece como algo visto no projeto ou em pesquisa.
