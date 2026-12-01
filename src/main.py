"""
Equipo 5 - Memory Game
Integrantes: Herreño Cifuentes Delan Santiago,
             Cusba Marin Gabriel Mateo
Archivo: main.py - Punto de entrada y bucle principal del juego.
"""

import sys
import pygame

from game import MemoryGame, HUMAN, AI, HIDDEN
from opponent import MemoryAI
from ui import UI

REVEAL_DELAY = 1000   # ms con las 2 cartas visibles antes de evaluar
AI_PICK_DELAY = 600   # ms entre la 1ª y la 2ª carta de la IA


def hidden_positions(game):
    """Lista de posiciones (fila, col) de las cartas que siguen ocultas."""
    return [
        (r, c)
        for r in range(game.rows)
        for c in range(game.cols)
        if game.state[r][c] == HIDDEN
    ]