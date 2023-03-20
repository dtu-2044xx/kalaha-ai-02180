import argparse
from typing import NamedTuple

from kalaha.game.players import Player, RandomComputerPlayer
from kalaha.logic.models import Side
from kalaha.logic.minimax import MiniMaxPlayer
from kalaha.logic.pruning import ABPruningPlayer, ABPruningPlayerSteal

from .players import ConsolePlayer

PLAYER_CLASSES = {
    "human": ConsolePlayer,
    "minimax": MiniMaxPlayer,
    "random": RandomComputerPlayer,
    "pruning": ABPruningPlayer,
    "steal": ABPruningPlayerSteal
}

class Args(NamedTuple) :
    player1: Player
    player2: Player
    starting_side: Side
    init_marbles: int
    clearer_collects: bool

def parse_args() -> Args:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-U",
        dest="player_up",
        choices=PLAYER_CLASSES.keys(),
        default="pruning",
        help="Player type for the up side. Default is pruning."
    )
    parser.add_argument(
        "-D",
        dest="player_down",
        choices=PLAYER_CLASSES.keys(),
        default="human",
        help="Player type for the down side. Default is human."
    )
    parser.add_argument(
        "--starting",
        dest="starting_side",
        choices=Side,
        type=Side,
        default="up",
        help="Determines which sides starts. Default is the up side."
    )
    parser.add_argument(
        "--marbles",
        dest="init_marbles",
        type=int,
        choices=range(1,7),
        default=4,
        help="Determines how many marbles each cup starts with. Default is 4."
    )
    parser.add_argument(
        "--clear-collect-off",
        dest="clearer_collects_off",
        action="store_true",
        help="If used, the one that clears their side first, does not get their opponent's marbles. By default this is not used."
    )
    args = parser.parse_args()

    player1 = PLAYER_CLASSES[args.player_up](Side.UP)
    player2 = PLAYER_CLASSES[args.player_down](Side.DOWN)

    if args.starting_side == Side.DOWN:
        player1 , player2 = player2, player1

    return Args(player1, player2, args.starting_side, args.init_marbles, False if args.clearer_collects_off else True)