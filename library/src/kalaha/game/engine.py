from dataclasses import dataclass
from kalaha.game.players import Player
from kalaha.game.renderers import Renderer
from kalaha.logic.models import Side, GameState, Board
from kalaha.logic.exceptions import InvalidMove
from kalaha.logic.validators import validate_players

from typing import Callable, TypeAlias

ErrorHandler: TypeAlias = Callable[[Exception], None]

@dataclass(frozen=True)
class Kalaha:
    player1: Player
    player2: Player
    renderer: Renderer
    error_handler: ErrorHandler | None = None

    def __post_init__(self):
        validate_players(self.player1, self.player2)

    def get_current_player(self, game_state: GameState) -> Player:
        if game_state.current_side is self.player1.side:
            return self.player1
        else:
            return self.player2

    def play(self, starting_side: Side = Side.UP, init_marbles: int = 4, clearer_collect: bool = True) -> None:
        game_state = GameState(Board([init_marbles,init_marbles,init_marbles,init_marbles,init_marbles,init_marbles,0,init_marbles,init_marbles,init_marbles,init_marbles,init_marbles,init_marbles,0]), starting_side, starting_side, init_marbles, clearer_collect)
        while True:
            self.renderer.render(game_state)
            if game_state.game_over():
                break
            player = self.get_current_player(game_state)
            try:
                game_state = player.make_move(game_state)
            except InvalidMove as ex:
                if self.error_handler:
                    self.error_handler(ex)