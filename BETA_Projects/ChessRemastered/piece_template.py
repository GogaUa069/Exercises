from settings import *


class PieceTemplate:
    def __init__(self, x: tuple, y: tuple[int, int], symbol: tuple[str, str]):
        self.x = x
        self.y = y
        self.symbol = symbol


pawn_template = PieceTemplate(x=tuple(range(8)), y=(1, 6), symbol=(color_piece("P", black), color_piece("P", white)))
knight_template = PieceTemplate(x=(1, 6), y=(0, 7), symbol=(color_piece("K", black), color_piece("K", white)))
bishop_template = PieceTemplate(x=(2, 5), y=(0, 7), symbol=(color_piece("B", black), color_piece("B", white)))
rook_template = PieceTemplate(x=(0, 7), y=(0, 7), symbol=(color_piece("R", black), color_piece("R", white)))
queen_template = PieceTemplate(x=(3, ), y=(0, 7), symbol=(color_piece("Q", black), color_piece("Q", white)))
king_template = PieceTemplate(x=(4, ), y=(0, 7), symbol=(color_piece("k", black), color_piece("k", white)))

piece_templates = (pawn_template, knight_template, bishop_template, rook_template, queen_template, king_template)
