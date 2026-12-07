from pieces import *
from player import *


class Cell:
    def __init__(self, x: int, y: int, piece=None):
        self.x = x
        self.y = y
        self.piece = piece


class Board:
    def __init__(self):
        self.board = [[Cell(x=x, y=y) for x in range(8)] for y in range(8)]
        self.set_pieces()

    def set_pieces(self):
        for row in self.board:
            for cell in row:
                for player in (black_player, white_player):
                    for piece in player.pieces:
                        if cell.x == piece.x and cell.y == piece.y:
                            cell.piece = piece

    def get_board(self):
        for y, row in enumerate(self.board):
            for x, cell in enumerate(row):
                match cell.piece:
                    case None:
                        if (x%2==0 and y%2==0) or (x%2!=0 and y%2!=0):
                            print(color_piece("*", white), end='|')
                        else:
                            print(color_piece("*", black), end='|')
                    case _:
                        print(cell.piece.symbol, end='|')
            print()


board = Board()
board.get_board()
