from uuid import UUID
from domain.model.current_game import Current_game
from domain.service.if_rep import IFGameRepositoryService

class GameRepositoryService:


    def __init__(self, game_repository: IFGameRepositoryService) -> None:
        self._repository = game_repository

    def get_by_id(self, game_id: UUID) -> Current_game | None:
        game = self._repository.get_use_id(game_id)
        if game is None:
            return None
        return game

    def save_current_game(self, game: Current_game) -> Current_game:
        """Сохранить текущее состояние игры."""
        game = self._repository.save_game(game)
        return game

    def get_avail_games(self, user_id: UUID) -> list[Current_game]:
        games = self._repository.get_avail_games(user_id)
        return games

    def get_one_avail_game(self, user_id: UUID) -> Current_game | None:
        games = self._repository.get_one_avail_game(user_id)
        return games