from abc import ABC, abstractmethod
from uuid import UUID
from domain.model.current_game import Current_game

class IFGameRepositoryService(ABC):
    """Интерфейс репозитория для работы с играми."""
    
    @abstractmethod
    def save_game(self, game: Current_game) -> Current_game:
        """Сохранить или обновить текущую игру."""
        pass

    @abstractmethod
    def get_use_id(self, game_id: UUID) -> Current_game | None:
        """Получить текущую игру по её ID."""
        pass

    @abstractmethod
    def get_avail_games(self,user_id: UUID) -> list[Current_game]:
        """Получить досутпные игры по ID."""
        pass

    @abstractmethod
    def get_one_avail_game(self,user_id: UUID) -> Current_game | None:
            """Получить доступную игру для пользователя"""
            pass