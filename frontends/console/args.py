import argparse
from typing import NamedTuple

from kalaha.game.players import Player, RandomComputerPlayer
from kalaha.logic.models import Side
from kalaha.logic.minimax import MiniMaxPlayer
from kalaha.logic.pruning import HardPruningPlayer, SoftPruningPlayer

from .players import ConsolePlayer

PLAYER_CLASSES = {
    "human": ConsolePlayer,
    "minimax": MiniMaxPlayer,
    "random": RandomComputerPlayer,
    "hardprune": HardPruningPlayer,
    "softprune": SoftPruningPlayer
}

class Args(NamedTuple) :
    player1: Player
    player2: Player
    starting_side: Side

def parse_args() -> Args:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-U",
        dest="player_up",
        choices=PLAYER_CLASSES.keys(),
        default="human"
    )
    parser.add_argument(
        "-D",
        dest="player_down",
        choices=PLAYER_CLASSES.keys(),
        default="human"
    )
    parser.add_argument(
        "--starting",
        dest="starting_side",
        choices=Side,
        type=Side,
        default="up"
    )
    args = parser.parse_args()

    player1 = PLAYER_CLASSES[args.player_up](Side.UP)
    player2 = PLAYER_CLASSES[args.player_down](Side.DOWN)

    if args.starting_side == Side.DOWN:
        player1 , player2 = player2, player1

    return Args(player1, player2, args.starting_side)