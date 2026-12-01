"""
Computer Sciences I - Semestre 2026-III
Equipo: 5
Juego: Memory Game (Doubly Linked List para gestión de cartas)
Integrantes: Cusba Marin Gabriel Mateo, Herreño Cifuentes Dilan Santiago

Módulo: game.py
Reglas, estado del tablero y condiciones de victoria.
"""

import random

# Constantes para el estado de cada carta
HIDDEN = "HIDDEN"
REVEALED = "REVEALED"
MATCHED = "MATCHED"

HUMAN = "HUMAN"
AI = "AI"


class MemoryGame:
    def __init__(self, rows=4, cols=4):
        if (rows * cols) % 2 != 0:
            raise ValueError("Number of cards need to be even.")
        self.rows = rows
        self.cols = cols
        self.reset()

    def reset(self):
        """Deja el juego nuevo para otra partida (también sirve para la tecla R)."""
        total_pairs = (self.rows * self.cols) // 2
        values = list(range(1, total_pairs + 1)) * 2   # cada valor aparece 2 veces
        random.shuffle(values)

        # board[fila][columna] = valor de la carta
        self.board = [
            values[r * self.cols:(r + 1) * self.cols] for r in range(self.rows)
        ]

        # state: mismo tamaño, todas las cartas empiezan ocultas
        self.state = [[HIDDEN] * self.cols for _ in range(self.rows)]

        self.turn = HUMAN
        self.scores = {HUMAN: 0, AI: 0}
        self.flipped_cards = []   # lista de tuplas (fila, col)

    def flip_card(self, row, col):
        """Voltea una carta. Retorna su valor, o None si la jugada no es válida."""
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            return None
        if self.state[row][col] != HIDDEN:
            return None
        if len(self.flipped_cards) >= 2:
            return None

        self.state[row][col] = REVEALED
        self.flipped_cards.append((row, col))
        return self.board[row][col]

    def evaluate_pair(self):
        """Evalúa las 2 cartas volteadas.

        Retorna (es_pareja, pos1, pos2), o None si no hay 2 cartas volteadas.
        """
        if len(self.flipped_cards) != 2:
            return None

        pos1, pos2 = self.flipped_cards
        r1, c1 = pos1
        r2, c2 = pos2

        es_pareja = self.board[r1][c1] == self.board[r2][c2]

        if es_pareja:
            self.state[r1][c1] = MATCHED
            self.state[r2][c2] = MATCHED
            self.scores[self.turn] += 1
            # El turno NO cambia: quien acierta sigue jugando
        else:
            self.state[r1][c1] = HIDDEN
            self.state[r2][c2] = HIDDEN
            self.turn = AI if self.turn == HUMAN else HUMAN

        self.flipped_cards = []   # se limpia en ambos casos
        return es_pareja, pos1, pos2

    def is_game_over(self):
        """True cuando todas las cartas están emparejadas."""
        return all(cell == MATCHED for row in self.state for cell in row)

    def get_winner(self):
        """Retorna HUMAN, AI o None (empate o partida sin terminar)."""
        if not self.is_game_over():
            return None
        if self.scores[HUMAN] > self.scores[AI]:
            return HUMAN
        if self.scores[AI] > self.scores[HUMAN]:
            return AI
        return None