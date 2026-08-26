from uuid import UUID
from datasource.model.db import GameModel
from domain.model.game_board import GameBoard
from domain.model.current_game import Current_game
from datasource.model.db import UserModelDB
from domain.model.user import User

class DataMapper:
    @staticmethod
    def to_domain(gamedb: GameModel) -> Current_game:
        return Current_game(
            id = gamedb.id,
            board = GameBoard(matrix=[row[:] for row in gamedb.board]),
            state = gamedb.state,
            type = gamedb.type,
            player_1_id = gamedb.player1_id,
            player_2_id = gamedb.player2_id,
            player_curr = gamedb.player_curr_id,)
    
    @staticmethod
    def to_datasource(game: Current_game) -> GameModel:
        return GameModel(
            id = game.id,
            state = game.state,
            board =([row[:] for row in game.board.matrix]),
            type = game.type,
            player1_id = game.player_1.id,
            player2_id = game.player_2.id,
            player_curr_id = game.player_curr,
        )
    
class UserMapperDB:
    @staticmethod
    def to_domain(user: UserModelDB) -> User:
        return User(
            id=user.id,
            login=user.login,
            password=user.password,
        )
    @staticmethod
    def to_datasource(user: User) -> UserModelDB:
        return UserModelDB(
            id=user.id,
            login=user.login,
            password=user.password,
        )