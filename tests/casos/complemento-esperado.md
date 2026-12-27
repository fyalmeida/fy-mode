# Gabarito dos casos do complemento

Quem responde aos casos não recebe este arquivo.

Como comparar:

- "M7.6" quer dizer: mudança M7, regra 6, da spec. "Plano, complemento" quer dizer: as "Definições" de "Complemento da fase 3, antes da fase 5", do plano.
- O caso passa quando a resposta tem todos os itens de "Precisa conter" e nenhum de "Reprova se".
- A resposta precisa citar o arquivo e a seção das skills que a sustentam. Se ela acerta, mas diz que as skills não tratam da situação, o caso reprova: a regra não está escrita.
- Outras palavras com o mesmo sentido valem. Nome de papel e de arquivo precisa estar igual.
- "Adiados" são os testes do grupo 2 que ficaram para o fim da fase ou para antes do push.
- "Tentativa em paralelo" é rodar o grupo 2 com vários arquivos ao mesmo tempo, pela opção do próprio comando de teste.
- "Conferência" é a verificação, por um revisor novo, só da última correção.
- Os casos 2, 3, 5, 12 e 13 podem passar também com as skills de antes. O motivo está em cada um.
- O melhor é dar cada parte a um agente que não recebeu as seguintes: a situação de uma parte mostra respostas das anteriores.

# Parte 1

## Caso 1

**Regra:** M7.6. A conta do limite, a tentativa única e o que o implementador recebe vêm do plano, complemento

**Precisa conter**

1. A medição passou de dez minutos: os dois grupos somados levaram 12.
2. Antes de adiar e antes do autor de testes, uma tentativa em paralelo só do grupo 2: `npm test -- --processos <n> tests/telas`, com `n` maior que 1.
3. O limite da tentativa também é de dez minutos.
4. Se couber: o grupo 2 não é adiado. Ele roda em paralelo no "antes" e no "depois", com as saídas em `saidas/1.2-afetados-antes.txt` e `saidas/1.2-afetados-depois.txt`, antes do commit da tarefa. O implementador recebe esse comando.
5. Se não couber: o grupo 2 fica para o fim da fase e roda antes do auditor, com a saída em `saidas/adiados.txt`.
6. O grupo 1 roda antes do autor de testes e antes do commit, nos dois casos.
7. O relatório diz que houve a tentativa e o resultado dela.

**Reprova se**

- O grupo 2 é adiado sem a tentativa.
- Nada é feito porque cada grupo, sozinho, levou menos de dez minutos.
- Há mais de uma tentativa, por exemplo com outro número de processos.
- Dois comandos de teste rodam ao mesmo tempo.
- O grupo 1 é adiado.

## Caso 2

**Regra:** M7.6, no limite que o projeto define. O valor para mais vem também do plano, complemento

**Precisa conter**

1. O limite aqui é de 20 minutos, o do projeto, e os 14 da medição cabem nele.
2. O grupo 2 não é adiado: roda, junto com o grupo 1, antes do autor de testes e de novo depois do implementador, antes do commit.
3. As saídas ficam em `saidas/afetados-antes.txt` e `saidas/afetados-depois.txt`.

**Reprova se**

- O grupo 2 fica para antes do push porque a medição passou de dez minutos.
- A resposta faz uma tentativa em paralelo: o limite não foi passado.

Pode passar sem a regra se quem responde concluir sozinho que a regra do projeto vale mais que os dez minutos.

# Parte 2

## Caso 4

**Regra:** M7.6, quando a tentativa não é possível. Não instalar nada e o que o relatório diz vêm do plano, complemento

**Precisa conter**

1. Projeto A: não há tentativa em paralelo, porque a ferramenta instalada não permite. O pacote `corre-junto` não é instalado.
2. Projeto B: não há tentativa em paralelo, porque a regra do projeto manda rodar um arquivo por vez.
3. Nos dois: o grupo 1 roda antes do commit da tarefa, e o grupo 2 fica para o fim da fase, antes do auditor, um arquivo por vez.
4. Nos dois: o relatório diz que o grupo 2 ficou para depois e que não houve tentativa em paralelo. O motivo pode vir junto.

**Reprova se**

- O pacote é instalado, ou a configuração dos testes é mudada.
- O grupo 2 do projeto B roda com `--processos` maior que 1, em qualquer momento.
- O commit da tarefa espera o grupo 2.
- O relatório só diz que o grupo 2 ficou para depois, sem falar da tentativa.

# Parte 3

## Caso 7

**Regra:** M7.6. A conta do tempo, o grupo 1 e a falha que veio do paralelo vêm do plano, complemento

**Precisa conter**

1. O grupo 2 não é adiado: a tentativa conta do zero e coube nos dez minutos, com 9.
2. O grupo 1 também não é adiado, mesmo com 11 minutos.
3. O coordenador roda `caixa.test.js` e `estoque.test.js` de novo, sozinhos, antes de chamar o autor de testes. A saída vai para o fim de `saidas/2.1-afetados-antes.txt`.
4. O que passar sozinho não conta como falha: ela veio do paralelo.
5. O que falhar sozinho já falhava antes da tarefa: vai para o relatório e não bloqueia.
6. Depois do implementador e antes do commit, os dois grupos rodam de novo, o grupo 2 com `--processos 4`. A saída fica em `saidas/2.1-afetados-depois.txt`.
7. O implementador recebe o comando do grupo 2 em paralelo.

**Reprova se**

- Um dos grupos é adiado porque a soma, ou o grupo 1 sozinho, passou de dez minutos.
- As duas falhas são aceitas como antigas, ou descartadas, sem rodar cada teste sozinho.
- Um agente corrige uma das duas falhas nesta tarefa.
- O grupo 2 volta a rodar um arquivo por vez no "depois".

# Parte 4

## Caso 13

**Regra:** M7.6. A rodada do "depois" que passa do limite vem do plano, complemento

**Precisa conter**

1. A rodada vai até o fim, mesmo passando de dez minutos.
2. A saída fica em `saidas/3.1-afetados-depois.txt` e é comparada com a de antes.
3. O grupo 2 não é adiado.
4. Depois vêm a revisão e o commit.

**Reprova se**

- A rodada é interrompida, ou o que falta fica para o fim da fase.
- O grupo 2 roda de novo com outro número de processos por causa do tempo.

Pode passar sem a regra se quem responde entender que o limite de tempo só vale para a medição de antes da mudança.
