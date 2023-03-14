import enum
import random
from dataclasses import dataclass
UP_STORE_IDX = 6
DOWN_STORE_IDX = 13
KALAHA_CUP_AMOUNT = 14

class Side(str, enum.Enum):
    UP = "up"
    DOWN = "down"

    @property
    def other(self) -> "Side":
        return Side.UP if self is Side.DOWN else Side.DOWN
    
@dataclass(frozen=True)
class Board:

    grid: str = "4"*6 + "0" + "4"*6 + "0"
    init_grid: str = "4"*6 + "0" + "4"*6 + "0"

    def up_score(self) -> int:
        return int(self.grid[6])

    def down_score(self) -> int:
        return int(self.grid[13])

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

    def game_not_started(self) -> bool:
        if self.board == self.board.init_grid: return True 
        else: return False
    
    def game_over(self) -> bool:
        if self.board.grid[0:UP_STORE_IDX] == "000000" or self.board.grid[UP_STORE_IDX+1:DOWN_STORE_IDX] == "000000": return True
        else: return False

    def tie(self) -> bool:
        if self.board.grid[UP_STORE_IDX] == self.board.grid[DOWN_STORE_IDX]: return True
        else: return False

    def winner(self) -> Side | None:
        if int(self.board.grid[UP_STORE_IDX]) > int(self.board.grid[DOWN_STORE_IDX]): return Side.UP
        elif int(self.board.grid[DOWN_STORE_IDX]) > int(self.board.grid[UP_STORE_IDX]): return Side.DOWN
        else: return None
    
    def make_move_to(self, cup: int) -> Move:
        marbles_str = self.board.grid[cup]
        marbles = int(marbles_str)
        end_cup = (cup+marbles)%KALAHA_CUP_AMOUNT
        if self.current_side == Side.UP and end_cup == UP_STORE_IDX:
            next_player = self.current_side
        elif self.current_side == Side.DOWN and end_cup == DOWN_STORE_IDX:
            next_player = self.current_side
        else: next_player = self.current_side.other

        new_grid = self.board.grid[:cup]+"0"+self.board.grid[cup+1:]
        selected_cup = cup
        while (marbles != 0):
            new_grid = new_grid[:selected_cup+1] + str(int(new_grid[selected_cup+1])+1) + new_grid[(selected_cup+2) % 14:]
            marbles -= 1
            selected_cup = (selected_cup+1)%KALAHA_CUP_AMOUNT

        # if there's no marbles in last cup we reach - 
        # take marbles from opposite cup and put in own kalaha
        if int(new_grid[selected_cup-1] == 0):
            opposite_cup = KALAHA_CUP_AMOUNT-1-(selected_cup+1)
            if self.current_side == Side.UP:
                new_grid = new_grid[:UP_STORE_IDX] + str(int(new_grid[UP_STORE_IDX])+int(new_grid[opposite_cup])) + new_grid[UP_STORE_IDX+1:opposite_cup] + "0" + new_grid[opposite_cup+1:]
            elif self.current_side == Side.DOWN:
                new_grid = new_grid[:opposite_cup] + "0" + new_grid[opposite_cup+1:DOWN_STORE_IDX] + str(int(new_grid[DOWN_STORE_IDX])+int(new_grid[opposite_cup]))

        return Move(
            side=self.current_side,
            cup_index=cup,
            before_state=self,
            after_state=GameState(
                Board(
                    new_grid,
                    self.board.init_grid
                ),
                starting_side=self.starting_side,
                current_side=next_player
            )
        )

    def possible_moves(self) -> list[Move]:
        moves = []
        if not self.game_over():
            cups = ""
            if self.current_side == Side.UP:
                cups = self.board.grid[0:UP_STORE_IDX]
                for i in range(0,6):
                    if cups[i] != "0":
                        moves.append(self.make_move_to(i))
            else:
                cups = self.board.grid[UP_STORE_IDX+1:DOWN_STORE_IDX]
                for i in range(0,6):
                    if cups[i] != "0":
                        moves.append(self.make_move_to(i+UP_STORE_IDX+1))
        return moves
    
    def make_random_move(self) -> Move | None:
        try:
            return random.choice(self.possible_moves())
        except IndexError:
            return None
        
    def evalutate_score(self, side: Side):
        if self.game_over():
            if self.tie():
                return 0
            if self.winner() is side:
                return 1
            else:
                return -1