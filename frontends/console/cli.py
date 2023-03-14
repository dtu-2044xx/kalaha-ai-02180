from kalaha.game.engine import Kalaha

from .args import parse_args
from .renderers import ConsoleRenderer

def main() -> None:
    player1, player2, starting_side = parse_args()
    Kalaha(player1, player2, ConsoleRenderer()).play(starting_side)