import re

from kalaha.game.players import Player
from kalaha.logic.exceptions import InvalidMove
from kalaha.logic.models import GameState, Move, Side

class ConsolePlayer(Player):
    def get_move(self, game_state: GameState) -> Move | None:
        while not game_state.game_over():
            try:
                index = cup_to_index(input(f"{self.side}'s move: ").strip(), game_state.current_side)
            except ValueError: 
                print("Please type a cup number from 1-6")
            else:
                try:
                    return game_state.make_move_to(index)
                except InvalidMove:
                    print("That cup either does not have any marbles, or does not belong to you.")
        return None

def cup_to_index(cup: str, side: Side) -> int:
    if re.match(r"^[123456]{1}$", cup):
        index = int(cup)
    else:
        raise ValueError("Invalid cup number")
    if side == Side.UP:
        return 6 - index
    else:
        return index + 6