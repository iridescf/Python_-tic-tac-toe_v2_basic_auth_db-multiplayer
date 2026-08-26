from uuid import UUID
from web.model.model import GameWeb,UserWeb
from domain.model.game_board import GameBoard
from domain.model.current_game import Current_game
from domain.model.user import User


class WebMapper:
    @staticmethod
    def web_to_domain(gamedb: GameWeb) -> Current_game:
        return Current_game(
            id=gamedb.id,
            type=gamedb.game_type, 
            state=gamedb.game_status,
            player_1_id=gamedb.player,
            player_2_id=gamedb.player_2,
            player_curr=gamedb.player_curr,
            board= GameBoard(matrix=[row[:] for row in gamedb.board.matrix]) if gamedb.board is not None else GameBoard(None)
        )
    @staticmethod
    def domain_to_web(game: Current_game) -> GameWeb:
        return GameWeb(
            id=game.id,
            player=game.player_1.id,
            player_2=game.player_2.id,
            player_curr=game.player_curr,
            game_type=game.type,
            game_status=game.state,
            board=game.board
        )

    @staticmethod
    def user_domain_to_web(user: User) -> UserWeb:
        return UserWeb(
            id=user.id,
            login=user.login,
        )
    