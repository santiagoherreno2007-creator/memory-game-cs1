"""
Equipo 5 - Memory Game
Integrantes: Cusba Marin Gabriel Mateo - Herreño Cifuentes Dilan Santiago
Archivo: game.py - Reglas, estado del tablero y condiciones de victoria.
"""

import random

#constantes para el estado de cada carta

HIDDEN = "HIDDEN"
REVEALED = "REVEALED"
MATCHED = "MATCHED"

HUMAN = "HUMAN"
AI = "AI"

class MemoryGame:
    def __init__(self, rows=4, cols=4):
        if (rows*cols) % 2 != 0:
            raise ValueError("Numero de cartas debe ser par para poder formar parejas.")
        self.rows = rows
        self.cols = cols
        self.reset()