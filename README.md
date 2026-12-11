# BattleTablets

BattleTablets is a local, two-player strategy game built with Python and Pygame. Players share a computer and take turns placing monsters on a 3×3 board. The goal is to finish the match with more monsters on the board than the other player.

BattleTablets began as a team assignment for the Fundamentals of Programming (FUP) course in the Computer Science undergraduate program at the Federal University of Ceará (UFC). Sávio Moreira later modernized the project as part of his software development portfolio.

## How to play

- Use the mouse to select a monster from your hand and place it on an empty square. Each player starts with a randomized hand of nine monsters, with up to two copies of each monster.
- A newly placed monster can fight adjacent opponents. Combat compares the colors on the facing sides. The advantages form a cycle in which color 1 beats color 2, color 2 beats color 3, and color 3 beats color 1. A decisive comparison removes the losing monster. Equal colors or a side with no combat color leave both monsters in place.
- The match ends when the board is full or either player's hand is empty. The player with more monsters on the board wins. Equal scores produce a draw. Confirm the result to see the victory or draw screen.
- Use the title screen controls to toggle music and sound effects independently. The back arrow during a match returns to the title screen. The exit button on the result screen returns to the title screen.

## Setup and launch

The automated checks were verified on Windows with Python 3.13.17, Pygame 2.6.1, and pytest 9.2.0. Run these commands in PowerShell from the project directory. The game uses a graphical desktop and initializes audio at launch.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe index.py
```

## Running the tests

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -p no:cacheprovider
```

The 75 automated cases cover board operations and scoring, combat color combinations and directions, hand generation and compaction, monster state consistency, and screen navigation. Rule tests exercise the game logic directly. Regression tests also check that importing the game leaves Pygame uninitialized, that navigation forwards winner and draw results correctly, and that repeated screen transitions keep the call stack at a constant depth.

The navigation tests use screen substitutes. Full matches, real mouse events, rendering, and audio playback are outside the automated suite. Potential follow-up work includes integration tests for those interactions and separating more input and rendering code from the match rules.

## Technologies

- Python
- Pygame
- pytest
- Git

## Project structure

| Path | Purpose |
|---|---|
| `index.py` | Pygame initialization, screen controller, and interactive game loops |
| `lib/classes.py` | Monsters and graphical objects, including sprite sheets and the bitmap font |
| `lib/external_functions.py` | Board, combat, and hand operations |
| `tests/` | pytest rule, regression, and navigation tests |
| `sprites/`, `music/`, `sfx/` | Graphics, background music, and sound effects |
| `requirements.txt`, `requirements-dev.txt` | Runtime and development dependencies |

## Modernization

The modernization introduced a consistent board representation and simplified board, combat, and hand operations. It also synchronized monster colors and sprite frames with the monster ID, applied a 60 FPS cap in each screen loop, moved initialization behind the script entry point, and routed screen changes through a central controller. Version 1.0 replaces the original graphics and audio with new pixel art, a new bitmap font, synthesized sound effects, and a CC0 music track. The game rules and controls are unchanged.

## Original authors and contributions

| Author | Original contribution |
|---|---|
| Daniel de Sousa | Combat logic |
| Sávio Moreira | Board management and operations |
| Leonardo Lopes | Player hand management |
| Alfredo Zacarias | Object-oriented programming and graphical objects |

## Assets and licensing

The academic coauthors authorized publication with team credits. The repository has no project-wide license.

Version 1.0 includes original graphics and sound effects created for this version. The background track is “Magic Puzzle In-Game 1” by MintoDog, dedicated under CC0 1.0. See [ASSET_CREDITS.md](ASSET_CREDITS.md) for the inventory and source details.
