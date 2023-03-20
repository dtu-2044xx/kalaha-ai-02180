from kalaha.game.engine import Kalaha

from .args import parse_args
from .renderers import ConsoleRenderer

def main() -> None:
    player1, player2, starting_side, init_marbles, clearer_collects = parse_args()
    Kalaha(player1, player2, ConsoleRenderer()).play(starting_side, init_marbles, clearer_collects)