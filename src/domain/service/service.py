from domain.model.current_game import Current_game, GameState, GameType
from domain.service.if_service import GameServiceInterface
from domain.model.game_board import GameBoard
import sys



class GameServiceImpl(GameServiceInterface):

    user_move = False
    ai_move = True
    hum_move = 88
    pc_move = 79
    empty_pole = 0
    

    def next_move(self, session: Current_game) -> tuple:
        # move = None
        best_score = -sys.maxsize
        board_check = GameBoard(session.board.copy_matrix())
        for r in range(board_check.row):
            for c in range(board_check.col):
                if board_check.get_cell(r,c) == self.empty_pole:
                    board_check.set_cell(r,c,self.pc_move)
                    score = self._minimax(board_check, self.user_move)
                    board_check.set_cell(r,c,self.empty_pole)
                    if score > best_score:
                        best_score = score
                        move = (r,c)             
        return move
    
    def _minimax(self, board: GameBoard, is_ai_turn):
        match self._win_check(board):
            case self.pc_move:
                return 100
            case self.hum_move:
                return -100
        if self._full(board):
            return 0
        
        if is_ai_turn:
            best_score = -sys.maxsize
            for r in range(board.row):
                for c in range(board.col):
                    if board.get_cell(r,c) == self.empty_pole:
                        board.set_cell(r,c,self.pc_move)
                        score = self._minimax(board, self.user_move) 
                        board.set_cell(r,c,self.empty_pole)
                        best_score = max(best_score,score)
        else:
            best_score = sys.maxsize
            for r in range(board.row):
                for c in range(board.col):
                    if board.get_cell(r,c) == self.empty_pole:
                        board.set_cell(r,c,self.hum_move)
                        score = self._minimax(board, self.ai_move) 
                        board.set_cell(r,c,self.empty_pole)
                        best_score = min(best_score,score)
        return best_score
        
    def validate_board(self, old: GameBoard, new: GameBoard) -> bool:
    # def validate_board(self, old: Current_game, new: Current_game) -> bool:
    #     current_board = new.board
    #     check_board = old.board
    #     moves = 0
    
        current_board = new
        check_board = old
        moves = 0

        if current_board.row != check_board.row or current_board.col != check_board.col:
            raise ValueError("изменение размеров поля")

        # Проверяем, что ни одна ранее занятая ячейка не изменила значение
        for r in range(current_board.row):
            for c in range(current_board.col):
                pos_check = check_board.get_cell(r, c)
                pos_new = current_board.get_cell(r, c)
                if pos_check != 0 and pos_new != pos_check:
                    raise ValueError("заменен предидущий ход") # заменен предыдущий ход
                if pos_check != pos_new:
                    moves+=1
        if moves > 1 :
            raise ValueError(f"больше одного хода или не одного ходов:{moves}") # больше одного хода или не одного
        elif moves == 0:
            raise ValueError(f"сделайте ход")           
        return True
    
    def game_end(self, session: Current_game) -> str:
        # if self._win_check(session.board) != 0 or self._full(session.board):
        #     return True
        # return False
        if session.player_1.id is None:
            return GameState.WHAIT
        if session.player_2.id is None and session.type == GameType.PVP:
            return GameState.WHAIT
        if self._win_check(session.board):
            return GameState.WIN
        if self._full(session.board):
            return GameState.DROW
        return GameState.TURN
    
    def _full(self, session: GameBoard) -> bool:
        current_board = session
        for r in range(current_board.row):
            for c in range(current_board.col):
                if current_board.get_cell(r, c) == self.empty_pole:
                    return False
        return True
    
    def _win_check(self, session: GameBoard) -> int:
        current_board = session
        for row in range(current_board.row):
            if current_board.get_cell(row,0) == current_board.get_cell(row,1) == current_board.get_cell(row,2) and current_board.get_cell(row,0) != 0:
                return current_board.get_cell(row,0)
        for col in range(current_board.col):
            if current_board.get_cell(0,col) == current_board.get_cell(1,col) == current_board.get_cell(2,col) and current_board.get_cell(0,col) != 0:
                return current_board.get_cell(0,col)
        if current_board.get_cell(0,0) == current_board.get_cell(1,1) == current_board.get_cell(2,2) and current_board.get_cell(0,0) != 0:
            return current_board.get_cell(0,0)
        if current_board.get_cell(0,2) == current_board.get_cell(1,1) == current_board.get_cell(2,0) and current_board.get_cell(0,2) != 0:
            return current_board.get_cell(0,2)
        return 0
