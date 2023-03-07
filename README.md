Setup the virtual environment

`python3 -m venv venv/`

Activate venv

Windows:
`.\venv\Scripts\Activate.ps1`

Unix:
`source venv/bin/activate`

Install our library
`python -m pip install --editable library/`

## Class diagram

```mermaid
classDiagram
	class Engine {
		+player1: Player
		+player2: Player
		+renderer: Renderer
		+play(starting_side: Side): None
		+get_current_player(game_state: GameState): Player
	}

	class Player {
		<<abstract>>
		+side: Side
		+get_move(game_state: GameState)*: GameState
		+make_move(game_state: GameState): GameState
	}

	class ComputerPlayer {
		<<abstract>>
		+delay_seconds: float
		+get_computer_move(game_state: GameState)*: Move | None
	}

	class Side {
		<<enumeration>>
		UP
		DOWN
		+other(): Side
	}

	class Board {
		+grid: str
		+__post__init(): None
		+up_count(): int
		+down_count(): int
		+empty_count(): int
	}

	class Move {
		+player: Player
		+cup_index: int
		+before_state: GameState
		+after_state: GameState
	}

	class GameState {
		+board: Board
		+starting_side: Side
		+__post_init__(): None
		+current_side(): Side
		+game_not_started(): bool
		+game_over(): bool
		+tie(): bool
		+winner(): Side | None
		+possible_moves(): list[Move]
		+make_random_move(): Move | None
		+make_move_to(cup: int): Move
		+evaluate_score(side: Side): int
	}

	GameState --* Move
	GameState --* Board
	GameState --* Side
	Player <|-- ComputerPlayer
	ComputerPlayer <|-- RandomComputerPlayer
	ComputerPlayer <|-- MinimaxComputerPlayer
	Engine --* Player
	Engine --* Renderer
	Engine --* GameState
```
