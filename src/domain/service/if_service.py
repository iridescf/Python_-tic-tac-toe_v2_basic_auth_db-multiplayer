from abc import ABC,abstractmethod
from domain.model.current_game import Current_game
from domain.model.game_board import GameBoard

class GameServiceInterface(ABC):
    """Абстрактный интерфейс сервиса (Port в чистой архитектуре)."""

    @abstractmethod
    def next_move(self, session: Current_game, player: int) -> None:
        """Метод получения следующего хода текущей игры алгоритмом Минимакс."""
        pass

    @abstractmethod
    def validate_board(self, session: Current_game) -> bool:
        """Метод валидации игрового поля (проверка неизменяемости прошлых ходов)."""
        pass

    @abstractmethod
    def game_end(self, session: Current_game) -> bool:
        """Метод проверки окончания игры."""
        pass