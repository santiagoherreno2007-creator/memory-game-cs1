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

def main():
    game = MemoryGame(rows=4, cols=4)
    ai = MemoryAI()
    ui = UI(game)

    eval_time = None      # momento (ms) en que se evaluará el par volteado
    ai_wait_until = 0     # la IA no actúa antes de este momento (ms)
    message = ""

    running = True
    while running:
        now = pygame.time.get_ticks()
        restart = False

        # ---------- Eventos ----------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game.is_game_over():
                    restart = True

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if game.is_game_over():
                    if ui.is_restart_click(event.pos):
                        restart = True

                elif game.turn == HUMAN and eval_time is None:
                    cell = ui.get_card_at(event.pos)
                    if cell is not None:
                        value = game.flip_card(*cell)
                        if value is not None:
                            ai.observe_card(value, cell)
                            message = ""
                            if len(game.flipped_cards) == 2:
                                eval_time = now + REVEAL_DELAY