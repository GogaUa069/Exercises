from pieces import *


class Player:
    def __init__(self, color: bool):
        self.color = color
        self.pieces = []
        self.material = 0

        self.set_pieces()
        self.set_material()

    def set_pieces(self):
        for piece in pieces:
            self.pieces.extend(set_piece(self.color, piece))

    def set_material(self):
        self.material = sum(piece.material for piece in self.pieces)

    def __repr__(self):
        return (f"PLAYER INFO:\n"
                f"color: {self.color}\n"
                f"pieces: {self.pieces}\n"
                f"material: {self.material}\n")


white_player = Player(color=True)
black_player = Player(color=False)
