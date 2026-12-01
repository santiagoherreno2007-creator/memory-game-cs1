"""
Equipo 5 - Memory Game
Integrantes: Herreño Cifuentes Dilan Santiago,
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

# Dificultad de la IA (cambia el nivel para ajustar)
DIFFICULTIES = {
    "facil":   {"memory_limit": 3,    "forget_prob": 0.35},
    "medio":   {"memory_limit": 6,    "forget_prob": 0.15},
    "dificil": {"memory_limit": None, "forget_prob": 0.0},
}
LEVEL = "medio"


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
    ai = MemoryAI(**DIFFICULTIES[LEVEL])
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

# - Reinicio -
        if restart:
            game.reset()
            ai = MemoryAI(**DIFFICULTIES[LEVEL])     # new memory
            eval_time, ai_wait_until, message = None, 0, ""

# - AI turn -
        if(game.turn == AI and not game.is_game_over()
           and eval_time is None and now >= ai_wait_until):
            available = hidden_positions(game)

            if len(game.flipped_cards) == 0:
                cell = ai.choose_first_card(available)
            else:
                first_pos = game.flipped_cards[0]
                first_value = game.board[first_pos[0]][first_pos[1]]
                cell = ai.choose_second_card(first_pos, first_value, available)

            value = game.flip_card(*cell) if cell is not None else None
            if value is None:                 # jugada inválida -> respaldo
                cell = available[0]
                value = game.flip_card(*cell)

            ai.observe_card(value, cell)
            message = ""

            if len(game.flipped_cards) == 2:
                eval_time = now + REVEAL_DELAY       # ver resultado 1 s
            else:
                ai_wait_until = now + AI_PICK_DELAY  # pausa antes de la 2ª

# - Evaluate the pair when beats the timer -
        if eval_time is not None and now >= eval_time:
            result = game.evaluate_pair()
            eval_time = None
            ai_wait_until = now + AI_PICK_DELAY   # pausa antes de la siguiente jugada
            if result is not None:
                es_pareja, pos1, pos2 = result
                if es_pareja:
                    ai.notify_match(pos1, pos2)
                    message = "¡Pareja!"
                else:
                    message = "No coinciden"

        # ---------- Dibujar ----------
        ui.draw(game, message)
        ui.tick(60)

    ui.quit()
    sys.exit()


if __name__ == "__main__":
    main()