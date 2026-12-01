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
            raise ValueError("Number of cards need to be even.")
        self.rows = rows
        self.cols = cols
        self.reset()

    def reset(self):
        """Deja el juego listo para una partida nueva (también sirve para la tecla R)."""
        total_pairs = (self.rows*self.cols) // 2
        values = list(range(1, total_pairs + 1)) * 2 # cada valor aparece 2 veces
        random.shuffle(values)

         # Matriz board: board[fila][columna] = valor de la carta

        self.board = [
            values[r * self.cols:(r + 1) * self.cols] for r in range(self.rows)
        ]

        # Matriz state: mismo tamaño, todas las cartas empiezan ocultas

        self.state = [[HIDDEN] * self.cols for _ in range (self.rows)]

        self.turn = HUMAN
        self.scores = {HUMAN: 0, AI: 0}
        self.flipped_cards = [] #lista de tuplas

        