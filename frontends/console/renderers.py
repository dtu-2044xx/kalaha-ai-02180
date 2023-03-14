import textwrap
from typing import Iterable

from kalaha.game.renderers import Renderer
from kalaha.logic.models import GameState

class ConsoleRenderer(Renderer):
    def render(self, game_state: GameState) -> None:
        clear_screen()
        print_grid(game_state.board.grid)
        if game_state.game_over():
            clear_screen()
            print_grid(game_state.board.grid)
            if game_state.winner():
                print(f"{game_state.winner()} player wins")
            elif game_state.tie():
                print("No one wins this time")

def clear_screen() -> None:
    print("\033c", end="")

def print_grid(grid: Iterable[str]) -> None:
    print((
        '      1   2   3   4   5   6 \n'
        ' ─── ─── ─── ─── ─── ─── ─── ───\n'
        '|   │ {5:<2}│ {4:<2}│ {3:<2}│ {2:<2}│ {1:<2}│ {0:<2}│   |\n'
        '|{6:>2} |───|───|───|───|───|───| {13:<2}|\n'
        '|   │ {7:<2}│ {8:<2}│ {9:<2}│ {10:<2}│ {11:<2}│ {12:<2}│   |\n'
        ' ─── ─── ─── ─── ─── ─── ─── ───\n'
        '      1   2   3   4   5   6 \n'
    ).format(*grid))
