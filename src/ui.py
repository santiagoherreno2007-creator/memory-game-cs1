"""
Equipo 5 - Memory Game
Integrantes: Nossa Orjuela Isabella, Herrero Cifuentes Delan Santiago,
             Cusba Marin Gabriel Mateo
Archivo: ui.py - Renderizado con Pygame y detección de clics.
"""

import pygame
from game import HIDDEN, REVEALED, MATCHED, HUMAN, AI

WIDTH, HEIGHT = 800, 600

# Colores (R, G, B)
BG_COLOR = (24, 26, 33)
PANEL_COLOR = (36, 39, 48)
HIDDEN_COLOR = (70, 74, 85)
REVEALED_COLOR = (52, 120, 220)
MATCHED_COLOR = (46, 160, 90)
TEXT_COLOR = (235, 235, 235)
HUMAN_COLOR = (90, 170, 255)
AI_COLOR = (255, 170, 70)

CARD_SIZE = 110
CARD_GAP = 14
GRID_X = 40


class UI:
    def __init__(self, game):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Memory Game - Equipo 5")
        self.clock = pygame.time.Clock()

        self.card_font = pygame.font.SysFont(None, 72)
        self.title_font = pygame.font.SysFont(None, 44)
        self.text_font = pygame.font.SysFont(None, 32)
        self.small_font = pygame.font.SysFont(None, 24)

        self.card_rects = self._build_card_rects(game.rows, game.cols)
        self.panel_rect = pygame.Rect(560, 59, 220, 482)
        self.restart_rect = pygame.Rect(580, 470, 180, 50)

    def _build_card_rects(self, rows, cols):
        """Crea una matriz de pygame.Rect, una por carta."""
        grid_h = rows * CARD_SIZE + (rows - 1) * CARD_GAP
        grid_y = (HEIGHT - grid_h) // 2
        rects = []
        for r in range(rows):
            row_rects = []
            for c in range(cols):
                x = GRID_X + c * (CARD_SIZE + CARD_GAP)
                y = grid_y + r * (CARD_SIZE + CARD_GAP)
                row_rects.append(pygame.Rect(x, y, CARD_SIZE, CARD_SIZE))
            rects.append(row_rects)
        return rects

    # ---------- Enter ----------
    def get_card_at(self, pos):
        """Retorna (fila, columna) de la carta bajo el mouse, o None."""
        for r, row_rects in enumerate(self.card_rects):
            for c, rect in enumerate(row_rects):
                if rect.collidepoint(pos):
                    return (r, c)
        return None

    def is_restart_click(self, pos):
        return self.restart_rect.collidepoint(pos)

     # ---------- Draw ----------
    def _draw_text(self, text, font, color, center=None, topleft=None):
        surface = font.render(text, True, color)
        rect = surface.get_rect()
        if center is not None:
            rect.center = center
        else:
            rect.topleft = topleft
        self.screen.blit(surface, rect)

    def _draw_cards(self, game):
        for r in range(game.rows):
            for c in range(game.cols):
                rect = self.card_rects[r][c]
                state = game.state[r][c]

                if state == HIDDEN:
                    color = HIDDEN_COLOR
                elif state == REVEALED:
                    color = REVEALED_COLOR
                else:
                    color = MATCHED_COLOR

                pygame.draw.rect(self.screen, color, rect, border_radius=10)

                if state != HIDDEN:
                    self._draw_text(str(game.board[r][c]), self.card_font,
                                    TEXT_COLOR, center=rect.center)