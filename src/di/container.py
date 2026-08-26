# from datasource.repository.storage import SQLGameStorage
from datasource.repository.repository import GameRepository,UserRepository
from domain.service.service_rep import GameRepositoryService
from domain.service.service import GameServiceImpl
from datasource.db import ScopedSessionFactory
from domain.service.user_service import UserService

class Container:
    def __init__(self):
        self._game_repository = GameRepository(session_factory=ScopedSessionFactory)
        self._user_repository = UserRepository(session_factory=ScopedSessionFactory)



    @property
    def service(self) -> GameServiceImpl:
        return GameServiceImpl()

    
    @property
    def repository(self) -> GameRepository:
        return self._game_repository
    
    @property
    def repos_service(self) -> GameRepositoryService:
        return GameRepositoryService(game_repository=self._game_repository)

    @property
    def user_repository(self) -> UserRepository:
        return self._user_repository

    @property
    def user_repos_service(self) -> UserService:
        return UserService(user_repository=self._user_repository)
    

