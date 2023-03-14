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
    print(
        textwrap.dedent(
        """\
          1   2   3   4    5    6
        │{5}│{4}│{3}│{2} │{1} │{0} │ 
     {6}┼───│───│───│────│────│────┼{13}  
        │{7}│{8}│{9}│{10}│{11}│{12}│    
          1   2   3   4    5    6 
        """
        ).format(*grid)
    )