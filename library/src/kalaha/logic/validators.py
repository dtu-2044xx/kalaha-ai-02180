from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from kalaha.game.players import Player
    from kalaha.logic.models import Board, GameState

def validate_board(board: Board):
    """Check if there is any negative marble counts"""
    for cup in board.grid:
        if cup < 0:
            raise ValueError("Grid can't contain negative numbers")

def validate_players(player1: Player, player2: Player) -> None:
    if player1.side is player2.side:
        raise ValueError("Players must have two different sides")
