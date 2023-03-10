import abc

from kalaha.logic.models import Side, GameState, Move
from kalaha.logic.exceptions import InvalidMove

class Player(metaclass=abc.ABCMeta):
    def __init__(self, side: Side) -> None:
        self.side = side

    @abc.abstractmethod
    def get_move(self, game_state: GameState) -> Move | None:
        """Return the current player's move in the given game state"""

    def make_move(self, game_state: GameState) -> GameState:
        if self.side is game_state.current_side:
            if move := self.get_move(game_state):
                return move.after_state
            raise InvalidMove("No more possible moves.")
        else:
            raise InvalidMove("It's the other player's turn.")


