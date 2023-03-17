from kalaha.game.players import ComputerPlayer
from kalaha.logic.models import GameState, Move
import time
import math

class PruningPlayer(ComputerPlayer):
    end_time = time.time()

    def get_computer_move(self, game_state: GameState) -> Move | None:
        possible_moves = game_state.possible_moves()
        best_archived_move = possible_moves[0]
        self.end_time = time.time() + self.delay_seconds
        current_depth = 2
        while time.time() < self.end_time:
            best_move = None
            best_score = -math.inf
            for move in possible_moves:
                value = self.pruning(move.after_state, current_depth, True, -math.inf, math.inf)
                if value > best_score:
                    best_move = move
                    best_score = value
            if time.time() < self.end_time:
                best_archived_move = best_move
                current_depth += 2
        return best_archived_move

    # always use even depth, so both players get an equal amount of turns.
    def pruning(self, state: GameState, depth: int, is_max_player: bool, alpha: int, beta: int) -> int:
        if not time.time() < self.end_time:
            return 0
        score = state.evalutate_score(self.side, depth)
        if score != None:
            return score

        if is_max_player:
            value = -math.inf
            for move in state.possible_moves():
                child_state = move.after_state
                if child_state.current_side == state.current_side:
                    value = max(value, self.pruning(child_state, depth, True, alpha, beta))
                else:
                    value = max(value, self.pruning(child_state, depth - 1, False, alpha, beta))
                if value > beta:
                    break
                alpha = max(alpha, value)
            return value
        else: # is min player
            value = math.inf
            for move in state.possible_moves():
                child_state = move.after_state
                if child_state.current_side == state.current_side:
                    value = min(value, self.pruning(child_state, depth, False, alpha, beta))
                else:
                    value = min(value, self.pruning(child_state, depth - 1, True, alpha, beta))
                if value < alpha:
                    break
                beta = min(beta, value)
            return value