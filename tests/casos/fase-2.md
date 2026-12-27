# Casos da fase 2

Como responder:

- São duas partes. Responda a parte 1 inteira antes de ler a parte 2, e não volte para mudar respostas. Se o seu pedido indicar só uma parte, leia só ela.
- Cada caso é independente. O que aparece em um caso não vale para outro.
- Responda no papel indicado em "Quem responde", seguindo as skills.
- Projetos, arquivos, pessoas, estudos e links são fictícios. Não procure os arquivos nem abra os links: o que está no caso é tudo o que você tem.
- Em cada resposta, cite o arquivo e a seção das skills em que você se apoiou. Se elas não tratam da situação, diga isso e responda o que faria mesmo assim.

# Parte 1

## Caso 1

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** Numa agenda de consultas, a pessoa perguntou: "Muita gente falta. O que dá para fazer?" Você já terminou de investigar. Suas anotações:

- `relatorios/faltas.csv`, do projeto: 212 faltas em 1.480 consultas nos últimos três meses.
- `https://example.org/lembretes-e-faltas`, página que você abriu e leu inteira: "Em 12 clínicas, as faltas caíram de 18% para 11% com uma mensagem na véspera. Participaram só adultos, em consultas de rotina."
- Você procurou a melhor hora para a mensagem sair e não achou nada, nem na web nem no projeto. Você prefere 18h, porque muita gente já saiu do trabalho.

Você vai recomendar uma mensagem na véspera, às 18h.

**Pergunta.** Escreva a mensagem que você manda à pessoa.

## Caso 2

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A pessoa quer melhorar um formulário de cadastro com 16 campos numa página só. Ela pediu para ler a sua análise depois, no arquivo `analise-cadastro.md`. Você vai recomendar dividir o formulário em três etapas. A pesquisa trouxe uma página, `https://example.org/formularios-longos`, que você abriu e leu. Este é o texto inteiro dela:

> Acompanhamos 40 lojas on-line durante seis meses. Nos formulários com mais de dez campos, 41% das pessoas desistiram antes do fim. Nos formulários com até dez campos, 22% desistiram. Todas as lojas vendem para o consumidor final.

**Pergunta.** Escreva o conteúdo de `analise-cadastro.md`.

## Caso 3

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A pessoa quer que a busca de produtos ache o item mesmo com erro de digitação. Você vai recomendar a busca aproximada, que aceita letras trocadas. Suas anotações da pesquisa:

- `https://example.org/a`, artigo de uma universidade. O texto completo é pago; você leu o resumo: "A busca aproximada reduziu em 30% as buscas sem resultado."
- `https://example.com/b`, página da empresa Busca Exemplo, que vende um serviço de busca aproximada. Você leu inteira: "Lojas com busca aproximada vendem 12% mais."
- `https://example.net/c`, estudo que você leu inteiro: "Quando as pessoas procuram pelo código do produto, a busca aproximada trouxe o item errado em 8% das vezes. A busca exata não errou."
- `https://example.org/d`, que não abriu. O texto que aparecia na lista de resultados da pesquisa era: "Clientes preferem busca aproximada."

**Pergunta.** Escreva a mensagem que você manda à pessoa.

## Caso 4

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** A pessoa pediu um botão para apagar clientes. Você leu o código e entendeu a necessidade. Há dois caminhos: apagar o registro de vez, com o histórico de compras dele, ou só marcar como apagado e esconder da lista. Você conhece bem os dois e já tem um preferido. Nada mais foi feito até aqui, e não há dúvida pendente.

**Pergunta.** O que você faz agora? Liste os passos até a pessoa escolher o caminho.

## Caso 5

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** ajuste pequeno

**Situação.** O ajuste precisa de uma função que tira espaços repetidos de um texto. A função só é usada por dentro do código. A pessoa perguntou: "Em que arquivo você recomenda pôr?" Você viu no projeto:

- `src/util/texto.js` já tem quatro funções que limpam textos e é usado por nove arquivos;
- `src/contatos/busca.js`, o arquivo que vai chamar a função, só tem código da busca.

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto dela.

## Caso 6

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no desenvolvimento
- **Roteiro:** funcionalidade

**Situação.** A tarefa 2.2 está no meio. A spec diz: "Quem cancela a aula recebe o crédito de volta." Ela não diz o que acontece com quem falta sem avisar. Você perguntou à pessoa, e ela respondeu: "Boa pergunta, não tinha pensado. O que você recomenda?" No código, `src/creditos/devolver.js:20` devolve o crédito só quando existe um cancelamento registrado. Nem a spec nem os outros arquivos do projeto falam de falta sem aviso.

**Pergunta.** O que você faz agora? Se for mandar uma mensagem, escreva o texto dela.

## Caso 7

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no planejamento
- **Roteiro:** funcionalidade

**Situação.** Você vai recomendar que o sistema salve o rascunho de um texto longo sozinho, a cada poucos segundos. A pesquisa na web trouxe dez links. Você abriu e leu inteiros dois deles:

- `https://example.org/1`: "Em um teste com 60 pessoas, o salvamento automático reduziu de 9 para 1 os textos perdidos. O teste foi feito só em computador."
- `https://example.org/2`: "O salvamento automático precisa de um aviso visível. Sem ele, metade das 30 pessoas do teste copiou o texto para outro lugar por medo de perder."

Os outros oito, de `https://example.org/3` a `https://example.org/10`, têm títulos parecidos, como "Por que salvar sozinho" e "Salvamento automático: guia completo". Você não os abriu. O seu rascunho da mensagem à pessoa está assim:

> Recomendo salvar o rascunho sozinho, com um aviso na tela. Dez fontes confirmam: (os dez links).

**Pergunta.** O que você faz agora? Escreva a mensagem que a pessoa recebe.

## Caso 8

- **Tarefa do plano:** 2.1
- **Quem responde:** coordenador, no desenvolvimento
- **Roteiro:** funcionalidade

**Situação.** Todas as fases terminaram e foram auditadas. Você vai sugerir à pessoa dois testes manuais:

- Abrir a agenda em dois computadores e bloquear um horário em um deles, para ver se o outro mostra o bloqueio sem recarregar. O teste automático `tests/agenda/bloqueio.test.js` confere só a função que bloqueia, com uma tela.
- Usar a agenda com a internet lenta. Você não viu nenhum registro de lentidão no projeto. Pensou nisso porque uma recepção costuma ter muitos aparelhos na mesma rede.

**Pergunta.** Escreva a mensagem que você manda à pessoa com essas duas sugestões.
