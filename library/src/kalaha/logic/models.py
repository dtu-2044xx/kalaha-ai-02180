import enum
from dataclasses import dataclass
from functools import cached_property

UP_STORE_IDX = 6
DOWN_STORE_IDX = 13

class Side(str, enum.Enum):
    UP = "up"
    DOWN = "down"

    @property
    def other(self) -> "Side":
        return Side.UP if self is Side.DOWN else Side.DOWN
    
@dataclass(frozen=True)
class Board:
    grid = ""
    init_grid = ""
    
    def __init__(self, marble_amount: int) -> None:
        self.grid: str = str(marble_amount)*6 + "0" + str(marble_amount)*6 + "0"
        self.init_grid: str = str(marble_amount)*6 + "0" + str(marble_amount)*6 + "0"

    @cached_property
    def up_score(self) -> int:
        int(self.grid[6])

    @cached_property
    def down_score(self) -> int:
        int(self.grid[13])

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

    @cached_property
    def game_not_started(self) -> bool:
        if self.board == self.board.init_grid: return True 
        else: False
    
    @cached_property
    def game_over(self) -> bool:
        if self.board.grid[0:UP_STORE_IDX] == "000000" or self.board.grid[UP_STORE_IDX+1:DOWN_STORE_IDX] == "000000": True
        else: False

    @cached_property
    def tie(self) -> bool:
        if self.board.grid[UP_STORE_IDX] == self.board.grid[DOWN_STORE_IDX]: True
        else: False

    @cached_property
    def winner(self) -> Side | None:
        if int(self.board.grid[UP_STORE_IDX]) > int(self.board.grid[DOWN_STORE_IDX]): Side.UP
        elif int(self.board.grid[DOWN_STORE_IDX]) > int(self.board.grid[UP_STORE_IDX]): Side.DOWN
        else: None
    
    @cached_property
    def make_move_to(self, cup: int) -> Move:
        marbles = int(self.board.grid[cup])
        end_cup = (cup+marbles)%14
        if self.current_side == Side.UP and end_cup == UP_STORE_IDX:
            next_player = self.current_side
        elif self.current_side == Side.DOWN and end_cup == DOWN_STORE_IDX:
            next_player = self.current_side
        else: next_player = self.current_side.other

        new_grid = self.board.grid
        new_grid[cup] = "0"
        while (marbles != 0):
            new_grid[cup+1] = str(int(new_grid[cup+1])+1)
            marbles -= 1
            cup = (cup+1)%14

        return Move(
            side=self.current_side,
            cup_index=cup,
            before_state=self,
            after_state=GameState(
                Board(
                    grid = new_grid,
                    init_grid = self.board.init_grid
                ),
                starting_side=self.starting_side,
                current_side=next_player
            )
        )
