from dataclasses import dataclass
from uuid import UUID

@dataclass
class BoardWeb:
    matrix: list[list[int]]

    def __post_init__(self):
        if not isinstance(self.matrix, list):
            raise TypeError("data должно быть типа list[list[int]]")
        if len(self.matrix) != 3:
            raise ValueError("Матрица должна иметь ровно 3 строки")
        for i, row in enumerate(self.matrix):
            if not isinstance(row, list):
                raise TypeError(f"Строка {i} должна быть списком (list)")
            if len(row) != 3:
                raise ValueError(f"Строка {i} должна содержать ровно 3 элемента")
            for j, item in enumerate(row):
                if not isinstance(item, int):
                    raise TypeError(f"Элемент [{i}][{j}] должен быть чиcлом целым числом")
                if item not in (0,79,88):
                    raise TypeError(f"Элемент [{i}][{j}] должен быть чиcлом 0 79 88")

@dataclass
class GameWeb:
    id: UUID
    player: UUID
    player_2: UUID | None
    player_curr: UUID | None
    game_type: str
    game_status: str 
    board: BoardWeb | None

@dataclass
class UserWeb:
    id: UUID
    login: str


