from colorama import Fore, Style

black = "LIGHTBLACK_EX"
white = "LIGHTWHITE_EX"


def color_piece(piece, color):
    return getattr(Fore, color) + piece + Style.RESET_ALL
