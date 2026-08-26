from uuid import UUID
from domain.model.current_game import Current_game,GameState,GameType
from sqlalchemy.orm import scoped_session
from domain.service.if_rep import IFGameRepositoryService
from datasource.mapper.mapper import DataMapper,UserMapperDB
from datasource.model.db import GameModel,UserModelDB
from domain.service.if_user import IFUserService
from domain.model.user import User
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy import select
from domain.service.exept import DataError,DatabaseError

class GameRepository(IFGameRepositoryService):
    
    def __init__(self, session_factory: scoped_session):
        self._session_factory = session_factory

    def save_game(self, game: Current_game) -> Current_game:
        try:
            db_model = DataMapper.to_datasource(game)
            with self._session_factory() as session:
                with session.begin():
                    session.merge(db_model)
            return game
        except IntegrityError as e:
            raise DataError(f'Data error: {e.orig}') from e
        except SQLAlchemyError as e:
            raise DatabaseError(f'Database error, save_game: {e}') from e


    def get_use_id(self, game_id: UUID) -> Current_game | None:
        try:
            with self._session_factory() as session:
                db_model = session.get(GameModel, game_id)
                if not db_model:
                    return None
                return DataMapper.to_domain(db_model)
        except SQLAlchemyError as e:
            raise DatabaseError(f'Database error, get by id: {e}') from e

    def get_avail_games(self, user_id: UUID) -> list[Current_game]:
        try:
            with self._session_factory() as session:
                statement = select(GameModel).where(GameModel.state == GameState.WHAIT, GameModel.player1_id != user_id,GameModel.player2_id == None, GameModel.type == GameType.PVP) #.limit(2) 
                games = session.scalars(statement).all()
                result_connect = [DataMapper.to_domain(game) for game in games]
                statement_2 = select(GameModel).where(GameModel.state == GameState.TURN, GameModel.player_curr_id == user_id) #.limit(2) 
                games_2 = session.scalars(statement_2).all()
                result_move = [DataMapper.to_domain(game) for game in games_2]
            return {"avail_conn": result_connect, "avail_move":result_move}
        except SQLAlchemyError as e:
            raise DatabaseError(f'Database error, get avail games: {e}') from e

    def get_one_avail_game(self, user_id: UUID) -> Current_game | None:
        try:
            with self._session_factory() as session:
                statement = select(GameModel).where(GameModel.state == GameState.WHAIT, GameModel.player1_id != user_id,GameModel.player2_id == None
                                                     , GameModel.type == GameType.PVP).order_by(GameModel.id.asc()).limit(1) 
                game = session.execute(statement).scalars().first()
                if not game:
                    return None      
                result = DataMapper.to_domain(game)
            return result
        except SQLAlchemyError as e:
            raise DatabaseError(f'Database error, get avail games: {e}') from e
    
class UserRepository(IFUserService):
    
    def __init__(self, session_factory: scoped_session):
        self._session_factory = session_factory

    def save_user(self, user: User) -> User:
        try:
            db_user = UserMapperDB.to_datasource(user)
            with self._session_factory() as session:
                with session.begin():
                    session.add(db_user)
            return user
        except IntegrityError as e:
            raise DataError(f'Data error, save user: {e.orig}') from e
        except SQLAlchemyError as e:
            raise DatabaseError(f'Database error, save user: {e}') from e
    

    def get_user(self, login: str) -> User | None:
        try:
            with self._session_factory() as session:
                statement = select(UserModelDB).where(UserModelDB.login == login)
                user = session.execute(statement).scalar_one_or_none()
                if user:
                    return UserMapperDB.to_domain(user)
                return None
        except SQLAlchemyError as e:
            raise DatabaseError(f'Database error, get user: {e}') from e

    def get_user_id(self, id: UUID) -> str | None:
        try:
            with self._session_factory() as session:
                db_user = session.get(UserModelDB, id)
                if not db_user:
                    return None
                return UserMapperDB.to_domain(db_user)
        except SQLAlchemyError as e:
            raise DatabaseError(f'Database error, get user: {e}') from e




