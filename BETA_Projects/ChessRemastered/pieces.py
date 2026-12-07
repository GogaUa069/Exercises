from dataclasses import dataclass
from piece_template import *


@dataclass
class Piece:
    color: str
    x: int
    y: int
    symbol: str


@dataclass
class Pawn(Piece):
    material: int = 1


@dataclass
class Knight(Piece):
    material: int = 3


@dataclass
class Bishop(Piece):
    material: int = 3


@dataclass
class Rook(Piece):
    material: int = 5


@dataclass
class Queen(Piece):
    material: int = 9


@dataclass
class King(Piece):
    material: int = 0

piece_templates = {Pawn: pawn_template, Knight: knight_template, Bishop: bishop_template, Rook: rook_template, Queen: queen_template, King: king_template}
set_piece = lambda color, piece: [piece(color=color, x=x, y=piece_templates[piece].y[color], symbol=piece_templates[piece].symbol[color]) for x in piece_templates[piece].x]
pieces = (Pawn, Knight, Bishop, Rook, Queen, King)
