import uuid
from domain.model.game_board import GameBoard
from dataclasses import dataclass
from enum import StrEnum

@dataclass
class Player:
    id: int
    symb: str

class GameState(StrEnum):
    WHAIT = 'WAIT'
    TURN = 'TURN'
    DROW = 'DROW'
    WIN = 'WIN'

class GameType(StrEnum):
    PVP = 'PVP'
    PVE = 'PVE'

class Current_game:

    def __init__(self, board: GameBoard, type: GameType,
                  player_1_id: uuid.UUID, player_2_id: uuid.UUID | None, 
                  id = None, state = None,player_curr = None):
        self.id = id if id is not None else uuid.uuid4()
        self.board = board
        self.state = state 
        self.type = type
        self.player_1 = Player(player_1_id, symb='X')
        self.player_2 = Player(player_2_id, symb='O')
        self.player_curr = player_curr if player_curr is not None else self.player_1.id


    
    def change_player(self):
        if self.player_curr == self.player_1.id:
            self.player_curr = self.player_2.id
        elif self.player_curr == self.player_2.id:
            self.player_curr = self.player_1.id

    def cur_symb(self):
        return self.player_1.symb if  self.player_1.id == self.player_curr else self.player_2.symb







    