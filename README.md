# BattleTablets

Português (Brasil) | [English](README.en.md)

BattleTablets é um jogo de estratégia local para dois jogadores, desenvolvido com Python e Pygame. Os jogadores compartilham um computador e se alternam para posicionar monstros em um tabuleiro de 3×3 casas. O objetivo é terminar a partida com mais monstros no tabuleiro que o adversário.

BattleTablets surgiu como um trabalho em equipe da disciplina de Fundamentos de Programação (FUP) do curso de graduação em Ciência da Computação da Universidade Federal do Ceará (UFC). Mais tarde, Sávio Moreira modernizou o projeto como parte de seu portfólio de desenvolvimento de software.

## Como jogar

- Use o mouse para selecionar um monstro da sua mão e colocá-lo em uma casa vazia. Cada jogador começa com uma mão de nove monstros sorteados, com até duas cópias de cada monstro.
- Um monstro recém-posicionado pode combater monstros adversários em casas adjacentes. O combate compara as cores dos lados que se enfrentam. As vantagens formam um ciclo em que a cor 1 vence a cor 2, a cor 2 vence a cor 3 e a cor 3 vence a cor 1. Quando a comparação define um vencedor, o monstro derrotado é removido. Se as cores forem iguais ou se um dos lados não tiver cor de combate, ambos os monstros permanecem no tabuleiro.
- A partida termina quando o tabuleiro está cheio ou quando um dos jogadores fica sem monstros na mão. Vence quem tiver mais monstros no tabuleiro. Se as pontuações forem iguais, a partida termina empatada. Confirme o resultado para ver a tela de vitória ou de empate.
- Use os controles da tela inicial para ativar ou desativar a música e os efeitos sonoros de forma independente. Durante a partida, a seta de voltar leva à tela inicial. O botão de sair da tela de resultado também leva à tela inicial.

## Instalação e execução

O funcionamento do jogo foi verificado no Windows com Python 3.13.17 e Pygame 2.6.1. Execute os comandos a seguir no PowerShell, a partir do diretório do projeto. O jogo usa um ambiente gráfico e inicializa o áudio durante a execução inicial.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe index.py
```

## Tecnologias

- Python
- Pygame
- Git

## Estrutura do projeto

| Caminho | Finalidade |
|---|---|
| `index.py` | Inicialização do Pygame, controlador de telas e loops interativos do jogo |
| `lib/classes.py` | Monstros e objetos gráficos, incluindo folhas de sprites e a fonte bitmap |
| `lib/external_functions.py` | Operações de tabuleiro, combate e mão |
| `sprites/`, `music/`, `sfx/` | Recursos gráficos, música de fundo e efeitos sonoros |
| `requirements.txt` | Dependências de execução |

## Modernização

A modernização introduziu uma representação consistente do tabuleiro e simplificou as operações de tabuleiro, combate e mão. Também sincronizou as cores e os quadros de animação dos monstros com seus IDs, limitou cada loop de tela a 60 FPS, passou a executar a inicialização apenas pelo ponto de entrada do script e centralizou as transições de tela em um controlador. A versão 1.0 substitui os gráficos e o áudio originais por novos recursos em pixel art, uma nova fonte bitmap, efeitos sonoros sintetizados e uma faixa musical sob CC0. As regras e os controles do jogo continuam os mesmos.

## Autores e contribuições originais

| Autor | Contribuição original |
|---|---|
| Daniel de Sousa | Lógica de combate |
| Sávio Moreira | Gerenciamento e operações do tabuleiro |
| Leonardo Lopes | Gerenciamento das mãos dos jogadores |
| Alfredo Zacarias | Programação orientada a objetos e objetos gráficos |

## Recursos e licenciamento

Este é um projeto acadêmico. O repositório não possui uma licença geral para o projeto.

A versão 1.0 inclui recursos gráficos e efeitos sonoros originais, criados para essa versão. A música de fundo é “Magic Puzzle In-Game 1”, de MintoDog, disponibilizada sob CC0 1.0.
