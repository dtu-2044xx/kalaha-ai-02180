from kalaha.game.players import ComputerPlayer
from kalaha.logic.models import GameState, Move, Side
import time
import math

class ABPruningPlayerSteal(ComputerPlayer):
    end_time = time.time()

    def get_computer_move(self, game_state: GameState) -> Move | None:
        possible_moves = game_state.possible_moves()
        best_archived_move = possible_moves[0]
        self.end_time = time.time() + self.delay_seconds
        current_depth = 1
        while time.time() < self.end_time:
            best_move = None
            best_score = -math.inf
            for move in possible_moves:
                value = pruning(move.after_state, current_depth, False, -math.inf, math.inf, self.end_time, self.side, True)
                if value > best_score:
                    best_move = move
                    best_score = value
            if time.time() < self.end_time:
                best_archived_move = best_move
                current_depth += 2
        return best_archived_move
    
class ABPruningPlayer(ComputerPlayer):
    end_time = time.time()

    def get_computer_move(self, game_state: GameState) -> Move | None:
        possible_moves = game_state.possible_moves()
        best_archived_move = possible_moves[0]
        self.end_time = time.time() + self.delay_seconds
        current_depth = 1
        while time.time() < self.end_time:
            best_move = None
            best_score = -math.inf
            for move in possible_moves:
                value = pruning(move.after_state, current_depth, False, -math.inf, math.inf, self.end_time, self.side, False)
                if value > best_score:
                    best_move = move
                    best_score = value
            if time.time() < self.end_time:
                best_archived_move = best_move
                current_depth += 2
        return best_archived_move
    
# always use even depth, so both players get an equal amount of turns.
def pruning(state: GameState, depth: int, is_max_player: bool, alpha: int, beta: int, end_time: float, side: Side, steal: bool) -> int:
    if not time.time() < end_time:
        return 0
    if not steal and depth == 0:
        return state.evaluate(side)
    if steal and depth == 0 and not state.can_steal():
        return state.evaluate(side)
    elif state.game_over():
        return state.result(side, depth)

    if is_max_player:
        value = -math.inf
        for move in state.possible_moves():
            child_state = move.after_state
            if child_state.current_side == state.current_side:
                next_depth = depth
                next_max_player = True
            else:
                next_depth = 0 if depth == 0 else depth - 1
                next_max_player = False
            value = max(value, pruning(child_state, next_depth, next_max_player, alpha, beta, end_time, side, steal))
            if value >= beta:
                return value
            alpha = max(alpha, value)
        return value
    else: # is min player
        value = math.inf
        for move in state.possible_moves():
            child_state = move.after_state
            if child_state.current_side == state.current_side:
                next_depth = depth
                next_max_player = False
            else:
                next_depth = 0 if depth == 0 else depth - 1
                next_max_player = True
            value = min(value, pruning(child_state, next_depth, next_max_player, alpha, beta, end_time, side, steal))
            if value <= alpha:
                return value
            beta = min(beta, value)
        return value