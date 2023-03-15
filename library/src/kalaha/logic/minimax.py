from kalaha.game.players import Player
from kalaha.logic.models import GameState, Side, Move
import time

class MiniMaxPlayer(Player):
    def __init__(self, side: Side) -> None:
        self.side = side
        self.max_value = 1001
        self.allowed_time = 0.1
        self.end_time = time.time()

    def get_move(self, game_state: GameState) -> Move | None:
        possible_moves = game_state.possible_moves()
        best_archived_move = possible_moves[0]
        self.end_time = time.time() + self.allowed_time
        current_depth = 2
        while time.time() < self.end_time:
            best_move = None
            best_score = -self.max_value * 1.1
            for move in possible_moves:
                value = self.minimax(move.after_state, current_depth, True)
                if value > best_score:
                    best_move = move
                    best_score = value
            if time.time() < self.end_time:
                best_archived_move = best_move
                current_depth += 2
        return best_archived_move

    # always use even depth, so both players get an equal amount of turns.
    def minimax(self, state: GameState, depth: int, is_max_player: bool) -> int:
        if not time.time() < self.end_time:
            return 0
        score = state.evalutate_score(self.side, depth)
        if score != None:
            return score

        if is_max_player:
            value = -self.max_value
            for move in state.possible_moves():
                child_state = move.after_state
                if child_state.current_side == state.current_side:
                    value = max(value, self.minimax(child_state, depth, True))
                else:
                    value = max(value, self.minimax(child_state, depth - 1, False))
            return value
        else: # is min player
            value = self.max_value
            for move in state.possible_moves():
                child_state = move.after_state
                if child_state.current_side == state.current_side:
                    value = min(value, self.minimax(child_state, depth, False))
                else:
                    value = min(value, self.minimax(child_state, depth - 1, True))
            return value