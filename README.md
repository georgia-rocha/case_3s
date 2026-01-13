
# Case 3S - Atividade de Lógica

Este repositório contém uma solução em Python para uma atividade de lógica. O objetivo deste README é explicar de forma clara e direta o que foi implementado, como executar a aplicação e os testes — voltado tanto para desenvolvedores quanto para profissionais de RH que queiram entender o comportamento da solução.

## O que foi feito

- Implementadas quatro funções principais (cada uma atendendo a uma pergunta do enunciado):
	1. Escreva uma função que determina se uma string termina com ‘A’ e começa com 'B'.
	2. Considerando a sequência numérica a seguir (11, 18, 25, 32, 39... ) faça uma função que recebe como entrada uma posição e devolve qual o valor do número naquela posição, considerando a sequência numérica apresentada, para todos os efeitos, a sequência começa da posição 1.
   Ex:
        - print_valor(x=1) retornará 11; print_valor(x=2) retornará 18; print_valor(x=200) retornará 1404;
        - print_valor(x=254) retornará 1.782;
        - print_valor(x=3.542.158) retornará 24.795.110;

	3. Um jogo com tabuleiro unidirecional comporta dois jogadores. Vence quem chegar primeiro a última casa do tabuleiro com menos turnos.
Para caminhar com as peças, os jogadores utilizam uma roleta que sorteia se devem andar 1, 2 ou 3 casas.
Caso tire um número maior na roleta, que casas faltantes, o jogador deve iniciar novamente o percurso (como um looping), por exemplo, se faltam apenas duas casas para eu ganhar, e tiro 3 na roleta, devo caminhar as duas faltantes mais uma até a primeira casa do tabuleiro, reiniciando todo o percurso.
Regra: O tamanho mínimo do tabuleiro deve ser 3 casas sem um máximo.
Crie uma função que recebe o número de casas do tabuleiro e devolve:
       - 1 - Quantidade mínimo de turnos para se chegar ao destino (caminho ótimo);
       - 2 - Probabilidade de um usuário conseguir executar o caminho ótimo;
       - 3 - Quantas combinações de movimentos diferentes um jogador conseguiria executar sem efetuar nenhum looping no tabuleiro.
   
	4. Escreva uma função que calcula o quanto um funcionário tem a receber de dois benefícios: Férias e Décimo Terceiro Salário ao pedir demissão.
Simplificando o cenário, as férias zeram a cada aniversário de emprego (ou seja, ele sempre tirou as férias corretamente) e o décimo terceiro zera a cada virada de ano (não fica nenhum valor residual de um ano para outro).

## Estrutura do projeto

```
.
├─ Dockerfile
├─ docker-compose.yml
├─ main.py                # programa interativo (menu em português)
├─ requirements.txt
├─ READme.md
├─ src/
│  └─ case_3s/
│     ├─ __init__.py
│     └─ functions.py     # funções
└─ tests/
	 └─ test_functions.py   # testes (pytest)
```

## Tecnologias usadas

- Python 3.11 (imagem base do Dockerfile: `python:3.11-slim`)
- pytest (para testes automatizados)
- Docker / docker-compose (para execução isolada em container)

## Como executar (desenvolvimento local)

1. Instale dependências (se ainda não instalou):

```powershell
python -m pip install -r requirements.txt
```

2. Rodar a suíte de testes:

```powershell
# $env:PYTHONPATH deve apontar para a pasta src para que o pacote seja encontrado
$env:PYTHONPATH='C:\Users\<you>\...\case_3s\src'; python -m pytest -q
```

3. Executar o programa interativo (menu em português):

```powershell
python main.py
```

> Observação: adapte o caminho de `PYTHONPATH` conforme seu ambiente. No Windows/PowerShell use o comando acima; em Linux/macOS ajuste a sintaxe de export.

## Como executar dentro do Docker

1. Build e start (opcional - para serviços):

```powershell
docker-compose up --build -d
```

2. Executar o programa interativo dentro de um container temporário:

```powershell
docker-compose run --rm app python main.py
```

3. Rodar os testes dentro do container (one-off):

```powershell
docker-compose run --rm app sh -c "PYTHONPATH=/app/src python -m pytest -q"
```

4. Entrar em um shell no container para depuração:

```powershell
docker-compose run --rm app sh
# então: python main.py
```

5. Rodar a aplicação e testar a interação via terminal
   
```powershell
python main.py
```

## Observações técnicas (resumo simples)

- O repositório contém um pequeno programa que responde quatro perguntas técnicas (strings, sequência numérica, jogo de tabuleiro probabilístico e cálculo de benefícios proporcionais). Existe um menu em português para executar e testar cada função manualmente; os testes automatizados garantem que o comportamento esteja correto.
-  Mensagens do CLI (em `main.py`) permanecem em português para facilitar uso. A API interna do código está em inglês para facilitar manutenção por desenvolvedores.
- A função `sequence_value` utiliza a fórmula de progressão aritmética: a_n = 11 + (n-1)*7. É O(1) e aceita inteiros grandes (Python usa big integers).
- A contagem de combinações para o tabuleiro (case 3) é feita por programação dinâmica recursiva com memoização (lru_cache) para eficiência.
- Para desenvolvedores: o código segue uma organização simples (módulo `case_3s.functions`) com testes automatizados (`pytest`). A lógica principal está implementada e testada. Há um Dockerfile e um docker-compose para execução isolada.


