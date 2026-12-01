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