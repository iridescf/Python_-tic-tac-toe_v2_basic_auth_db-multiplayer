class GameBoard:
    def __init__(self,matrix = None):
        self.matrix = matrix if matrix is not None else [[0 for _ in range(3)] for _ in range(3)]
        self.row = len(self.matrix)
        self.col = len(self.matrix[0]) if self.row > 0 else 0

    def get_cell(self, row: int, col: int) -> int:
        return self.matrix[row][col]

    def set_cell(self, row: int, col: int, value: int) -> None:
        self.matrix[row][col] = value
    
    def show_matrix(self):
        for row in self.matrix:
            for col in row:
                print(col," | ",end='')
            print("")

    def copy_matrix(self) -> list[list[int]]:
        return [row[:] for row in self.matrix]
    
    def __repr__(self):
        return f"Matrix({self.matrix!r})"
