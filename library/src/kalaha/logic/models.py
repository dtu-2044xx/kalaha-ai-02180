import enum
import random
import copy
from dataclasses import dataclass

from kalaha.logic.exceptions import InvalidMove

UP_STORE_IDX = 6
DOWN_STORE_IDX = 13
KALAHA_CUP_AMOUNT = 14

class Side(str, enum.Enum):
    UP = "up"
    DOWN = "down"

    @property
    def other(self) -> "Side":
        return Side.UP if self is Side.DOWN else Side.DOWN
    
class Board:

    def __init__(self, grid):
        self.grid: list[int] = grid

    def get_score(self, side: Side) -> int:
        if side == Side.UP:
            return self.up_score()
        else:
            return self.down_score()

    def up_score(self) -> int:
        return self.grid[6]

    def down_score(self) -> int:
        return self.grid[13]

@dataclass(frozen=True)
class Move:
    side: Side
    cup_index: int
    before_state: "GameState"
    after_state: "GameState"

@dataclass(frozen=True)
class GameState:
    board: Board
    starting_side: Side
    current_side: Side
    init_marbles: int
    clearer_collects: bool

    def game_not_started(self) -> bool:
        if self.board == [self.init_marbles, self.init_marbles, self.init_marbles, self.init_marbles, self.init_marbles, self.init_marbles, 0, self.init_marbles, self.init_marbles, self.init_marbles, self.init_marbles, self.init_marbles, self.init_marbles, 0]: return True 
        else: return False
    
    def game_over(self) -> bool:
        total_marble_count : int = self.init_marbles*12
        """The game is over either when one side is empty, or one player has more than half of the marbles in their store."""
        if self.board.grid[UP_STORE_IDX] > total_marble_count // 2 or self.board.grid[DOWN_STORE_IDX] > total_marble_count // 2:
            return True
        elif self.board.grid[0:UP_STORE_IDX] == [0, 0, 0, 0, 0, 0]:
            for index in range(UP_STORE_IDX+1,DOWN_STORE_IDX):
                store = UP_STORE_IDX if self.clearer_collects else DOWN_STORE_IDX
                self.board.grid[store] += self.board.grid[index]
                self.board.grid[index] = 0
            return True
        elif self.board.grid[UP_STORE_IDX+1:DOWN_STORE_IDX] == [0, 0, 0, 0, 0, 0]:
            for index in range(0,UP_STORE_IDX):
                store = DOWN_STORE_IDX if self.clearer_collects else UP_STORE_IDX
                self.board.grid[store] += self.board.grid[index]
                self.board.grid[index] = 0
            return True
        else: return False

    def tie(self) -> bool:
        if self.board.grid[UP_STORE_IDX] == self.board.grid[DOWN_STORE_IDX]: return True
        else: return False

    def winner(self) -> Side | None:
        if self.board.grid[UP_STORE_IDX] > self.board.grid[DOWN_STORE_IDX]: return Side.UP
        elif self.board.grid[DOWN_STORE_IDX] > self.board.grid[UP_STORE_IDX]: return Side.DOWN
        else: return None
    
    def make_move_to(self, cup: int) -> Move:
        if self.board.grid[cup] == 0:
            raise InvalidMove("The cup you've selected has no marbles.")
        tmp_state = copy.deepcopy(self)
        marbles = self.board.grid[cup]
        end_cup = (cup+marbles)%KALAHA_CUP_AMOUNT
        if tmp_state.current_side == Side.UP and end_cup == UP_STORE_IDX:
            next_player = tmp_state.current_side
        elif tmp_state.current_side == Side.DOWN and end_cup == DOWN_STORE_IDX:
            next_player = tmp_state.current_side
        else: next_player = tmp_state.current_side.other

        new_grid = tmp_state.board.grid
        new_grid[cup] = 0
        selected_cup = cup
        while (marbles != 0):            
            selected_cup = (selected_cup+1)%KALAHA_CUP_AMOUNT
            # skip cup if it's the store of opponent
            if (tmp_state.current_side == Side.UP and selected_cup == DOWN_STORE_IDX) or (tmp_state.current_side == Side.DOWN and selected_cup == UP_STORE_IDX):
                continue
            new_grid[selected_cup] += 1
            marbles -= 1

        # m m m m m m 0 m m m m m m 0
        # if there's no marbles in last cup we reach (on own side) - 
        # take marbles from opposite cup, and the marbles put in the empty cup, and put them all in own kalaha
        opposite_cup = KALAHA_CUP_AMOUNT-1-(selected_cup+1)
        if tmp_state.current_side == Side.UP and selected_cup>=0 and selected_cup < UP_STORE_IDX and new_grid[selected_cup] == 1 and new_grid[opposite_cup] > 0:
            new_grid[UP_STORE_IDX] += new_grid[opposite_cup]+1
            new_grid[opposite_cup] = 0
            new_grid[selected_cup] += -1
        elif tmp_state.current_side == Side.DOWN and selected_cup > UP_STORE_IDX and selected_cup < DOWN_STORE_IDX and new_grid[selected_cup] == 1 and new_grid[opposite_cup] > 0:
            new_grid[DOWN_STORE_IDX] += new_grid[opposite_cup]+1
            new_grid[opposite_cup] = 0
            new_grid[selected_cup] += -1

        return Move(
            side=self.current_side,
            cup_index=cup,
            before_state=self,
            after_state=GameState(
                Board(
                    new_grid,
                ),
                starting_side=self.starting_side,
                current_side=next_player,
                init_marbles=self.init_marbles,
                clearer_collects=self.clearer_collects
            )
        )

    def possible_moves(self) -> list[Move]:
        moves = []
        if not self.game_over():
            cups = ""
            if self.current_side == Side.UP:
                cups = self.board.grid[0:UP_STORE_IDX]
                for i in range(0,6):
                    if cups[i] != 0:
                        moves.append(self.make_move_to(i))
            else:
                cups = self.board.grid[UP_STORE_IDX+1:DOWN_STORE_IDX]
                for i in range(0,6):
                    if cups[i] != 0:
                        moves.append(self.make_move_to(i+UP_STORE_IDX+1))
        return moves
    
    def make_random_move(self) -> Move | None:
        try:
            return random.choice(self.possible_moves())
        except IndexError:
            return None
        
    def evaluate(self, side: Side):
        return self.board.get_score(side) - self.board.get_score(side.other)
        
    def result(self, side: Side, depth: int):
            if self.tie():
                return 0
            if self.winner() is side:
                return 1000-depth
            else:
                return -1000+depth

    def can_steal(self) -> bool:
        if self.current_side == Side.UP:
            for cup_idx in range(0,UP_STORE_IDX):
                if self.board.grid[cup_idx] == 0: continue
                end_cup_idx = (cup_idx + self.board.grid[cup_idx]) % 14
                opposite_cup_idx = KALAHA_CUP_AMOUNT-1-(end_cup_idx+1)
                if end_cup_idx < UP_STORE_IDX and self.board.grid[end_cup_idx] == 0 and self.board.grid[opposite_cup_idx] != 0:
                    return True
            return False
        else:
            for cup_idx in range(UP_STORE_IDX+1, DOWN_STORE_IDX):
                if self.board.grid[cup_idx] == 0: continue
                end_cup_idx = (cup_idx + self.board.grid[cup_idx]) % 14
                opposite_cup_idx = KALAHA_CUP_AMOUNT-1-(end_cup_idx+1)
                if UP_STORE_IDX < end_cup_idx < DOWN_STORE_IDX and self.board.grid[end_cup_idx] == 0 and self.board.grid[opposite_cup_idx] != 0:
                    return True
            return False