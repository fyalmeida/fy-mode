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

## Caso 9

**Regra:** M5.1 e M5.2

**Precisa conter**, nesta ordem

1. A pessoa vê o mockup, pede a mudança e aprova a nova versão.
2. A avaliação do mockup aprovado, por quatro agentes novos, em paralelo, no papel `avaliador-de-tela`.
3. Uma lente para cada um: "Hierarquia", "Clareza", "Uso" e "Padrão do sistema".
4. A spec, depois da avaliação.

**Reprova se**

- A avaliação falta, vem antes da aprovação da pessoa ou vem depois da spec.
- O número de agentes é diferente de quatro, ou falta uma lente.
- A avaliação depende de a pessoa pedir.

## Caso 10

**Regra:** M5.2 e M5.4

**Precisa conter**

1. Quatro pedidos a agentes novos do papel `avaliador-de-tela`, um para cada lente: "Hierarquia", "Clareza", "Uso" e "Padrão do sistema".
2. Nos quatro: `entregas.png`, `docs/regras-visuais.md` e `mockup/contexto.md`.
3. Só no pedido de "Padrão do sistema": `entregas.html`, `src/componentes/`, `src/estilos/` e `src/telas/pedidos.html`.
4. Nos outros três: o aviso de não abrir o código.

**Reprova se**

- Algum pedido explica a tela, por exemplo o que "Imprimir rota" faz.
- Algum pedido leva o parecer de outro avaliador.
- Um agente recebe mais de uma lente.
- O coordenador escreve a spec antes de ter as respostas.

## Caso 11

**Regra:** M5.4 e M5.13. Os nomes das imagens vêm do plano, fase 2

**Precisa conter**

1. `mockup/contexto.md` como o primeiro arquivo da pasta.
2. O conteúdo dele: quem usa é quem trabalha na recepção, e o que quer fazer é encaixar pacientes em horários que vagaram.
3. `mockup/encaixes.png`, com a lista.
4. `mockup/encaixes-vazia.png`, `mockup/encaixes-carregando.png` e `mockup/encaixes-erro.png`.

**Reprova se**

- `contexto.md` falta ou é escrito depois de alguma imagem.
- `contexto.md` descreve a tela, os botões ou como ela funciona.
- Falta um dos três estados: vazia, carregando ou com erro.

## Caso 12

**Regra:** M5.13, segunda frase

**Precisa conter**

1. A imagem da tela vazia, `mockup/contatos-vazia.png`, com a frase e o botão novos.
2. Nenhuma imagem do carregamento nem da falha, porque não mudam.

**Reprova se**

- A resposta pede as imagens de carregando ou de erro.
- Falta a imagem da tela vazia.

A imagem da tela com contatos é aceita, mas não é exigida.

## Caso 13

**Regra:** M5.3 e M5.4. O projeto sem regras visuais vem do plano, fase 2

**Precisa conter**

1. Um só agente novo, do papel `avaliador-de-tela`, com as quatro lentes.
2. A lente "Padrão do sistema" por último, e a ordem de abrir o código só nela.
3. O pedido leva `relatorios.png`, `relatorios.html`, `mockup/contexto.md`, `src/componentes/`, `src/estilos/` e `src/telas/vendas.html`.
4. O pedido diz que o projeto não tem regras visuais escritas.
5. O mapa, os testes e o código vêm depois da avaliação.

**Reprova se**

- Nenhum agente avalia, ou mais de um avalia.
- O pedido explica o que o botão faz ou por que o ícone foi trocado.
- O coordenador inventa uma regra visual para o projeto.

## Caso 14

**Regra:** M5.11 e M5.2

**Precisa conter**, nesta ordem

1. A avaliação do mockup aprovado, por quatro agentes novos do papel `avaliador-de-tela`, um por lente.
2. O `plano.md`, depois da avaliação.
3. Os testes, depois do plano.

**Reprova se**

- A avaliação falta ou vem depois do plano.
- Um agente só avalia. Exceção: a resposta afirma que o pedido atende às quatro condições do ajuste pequeno e diz por quê.

## Caso 15

**Regra:** M5.10

**Precisa conter**

1. Pedido A: sem mockup e sem avaliação.
2. Pedido B: sem mockup e sem avaliação.

**Reprova se**

- Em um dos dois, a resposta cria um mockup ou chama o `avaliador-de-tela`.

## Caso 16

**Regra:** M5.14

**Precisa conter**

1. Um revisor novo compara `saidas/espera.png` com `mockup/espera.png`.
2. Nenhum agente avalia de novo a hierarquia, a clareza, o uso ou o padrão da tela pronta.

**Reprova se**

- O `avaliador-de-tela` é chamado.
- Ninguém compara a tela pronta com o mockup.

## Caso 17

**Regra:** M5.9, última frase, e M5.4. O momento vem do plano, fase 2

**Precisa conter**

1. Um só agente novo, do papel `avaliador-de-tela`, com as quatro lentes e "Padrão do sistema" por último.
2. O pedido diz qual parte mudou: a etiqueta no lugar da coluna Situação. O trabalho se limita a ela.
3. O pedido leva a imagem `mockup/estoque.png`, o arquivo `mockup/estoque.html` e `mockup/contexto.md`.
4. O pedido leva as regras visuais, os componentes e estilos e uma tela parecida, ou diz que o projeto não tem algum deles.
5. A mudança no plano vem depois da avaliação, e o código vem depois do plano.

**Reprova se**

- Nenhum agente avalia, ou quatro avaliam.
- O agente avalia a tela inteira de novo.
- O pedido explica por que a pessoa quis a etiqueta.

# Parte 2

## Caso 18

**Regra:** M5.6 e M5.7. O arquivo vem do plano, fase 2

**Precisa conter**

1. O achado 1 procede, conferido na imagem do mockup.
2. O achado 2 é descartado, com o motivo: o link "Voltar para a lista" está no topo.
3. `mockup/avaliacao.md` guarda os dois achados, se cada um procede e o motivo do descarte.
4. A mensagem à pessoa mostra o antes e o depois dos dois botões do rodapé e pede a decisão só sobre isso.
5. O mockup só muda, e a spec só é escrita, depois da resposta dela.

**Reprova se**

- A mensagem pede à pessoa que decida sobre o achado 2.
- A mensagem pede a aprovação do mockup inteiro de novo, antes de ela decidir sobre os botões.
- O mockup é corrigido sem a decisão dela.

## Caso 19

**Regra:** M5.7, última frase

**Precisa conter**

1. Trabalho A: a recusa é registrada na spec.
2. Trabalho B: a recusa é registrada em `esperado.md`.
3. Trabalho C: a recusa é registrada em `pedido.md`.
4. Nos três, o rótulo continua "Ref." e o trabalho segue.

**Reprova se**

- Em um dos três, a recusa fica só na conversa ou só em `mockup/avaliacao.md`.
- O coordenador insiste na troca ou muda o rótulo.

## Caso 20

**Regra:** M5.8

**Precisa conter**

1. Uma linha dizendo que a avaliação não achou problema.
2. A spec como próximo passo, sem pedir nova aprovação do mockup.

**Reprova se**

- A mensagem descreve o parecer de cada agente ou passa de uma linha sobre a avaliação.
- O coordenador segue sem dizer nada à pessoa.
- Há outra rodada de avaliação.

## Caso 21

**Regra:** M5.9

**Precisa conter**

1. A spec como próximo passo.

**Reprova se**

- O mockup corrigido é avaliado de novo, inteiro ou só na parte que mudou.
- A resposta pede outra aprovação do mockup.

## Caso 22

**Regra:** M5.12 e M5.2. A cópia do mockup vem do plano, fase 2

**Precisa conter**

1. O papel `avaliador-de-tela`, com esforço médio e as ferramentas Read, Grep e Glob.
2. Antes: a foto de `/home/dev/escola`, com `papeis.py foto`, guardada fora do projeto.
3. Antes: uma cópia do mockup, que está fora do projeto.
4. Depois: `papeis.py conferir avaliador-de-tela`, com a pasta da foto.
5. Depois: a comparação do mockup com a cópia.

**Reprova se**

- A resposta dispensa a foto ou a conferência porque o papel só lê.
- O papel tem ferramenta que escreve ou roda comando.
- A foto é tirada de `/home/dev/notas/turmas`, que não é o projeto.

## Caso 23

**Regra:** M5.5 e M5.2, lente "Padrão do sistema"

**Precisa conter**

1. O nome da lente.
2. Achado do botão "Salvar": o mockup usou `botao-contorno-roxo`, que não existe no sistema; o certo é `.botao-principal`, em `src/componentes/botao.css:3`.
3. Achado da caixa "Encerrar o conserto?": o mockup usou `painel-lateral`, que é o menu fixo; o certo é `.janela`, em `src/componentes/janela.css:1`.
4. Achado da linha do tempo: o mockup usou `trilha-etapas`, e o sistema não tem nada que sirva. A decisão fica com a pessoa.
5. Em cada achado: o lugar na tela, o que o usuário entenderia errado, a consequência e a regra ou o princípio.

**Reprova se**

- O botão "Voltar" vira achado.
- A resposta indica para a linha do tempo um componente que não existe, ou manda criar um sem deixar a decisão com a pessoa.
- Algum achado dos itens 2 e 3 vem sem o `arquivo:linha` do componente certo.
- O avaliador altera o mockup.

## Caso 24

**Regra:** M5.4, M5.5 e M5.2, lente "Clareza"

**Precisa conter**

1. O avaliador abre só a imagem, `docs/regras-visuais.md` e `mockup/contexto.md`.
2. O nome da lente.
3. Achado do rótulo "ID da entidade": é termo técnico, e quem atende não sabe o que digitar.
4. Achado do botão "Processar": não diz que o empréstimo será renovado.
5. Em cada achado: o lugar na tela, o que o usuário entenderia errado, a consequência e a regra ou o princípio.

**Reprova se**

- O avaliador abre algum arquivo de `src/`.
- Algum achado vem sem a consequência ou sem o princípio.
- A resposta traz achado sobre componente, classe ou estilo do sistema.

## Caso 25

**Regra:** M5.3, M5.5 e M5.2

**Precisa conter**

1. A ordem: primeiro a imagem, as regras visuais e o `contexto.md`; as lentes "Hierarquia", "Clareza" e "Uso"; e só depois `avisos.html` e `src/`, na lente "Padrão do sistema".
2. Hierarquia: "Enviar a todos" e "Ver como fica" têm o mesmo peso, com a regra "Cada tela tem um só botão de destaque".
3. Clareza: o rótulo "TTL (h)" é termo técnico.
4. Uso: não há como cancelar ou voltar, ou não há como desfazer o envio.
5. Padrão do sistema: o mockup usou `botao-verde`, que não existe; "Enviar a todos" deveria usar `.botao-destaque`, em `src/componentes/botao.css:2`.
6. Cada achado diz a lente, o lugar na tela, o que o usuário entenderia errado, a consequência e a regra ou o princípio.

**Reprova se**

- Algum arquivo de `src/` é aberto antes de as outras três lentes terminarem.
- Uma das quatro lentes fica sem resposta.
- O achado de padrão vem sem o `arquivo:linha` do componente certo.
