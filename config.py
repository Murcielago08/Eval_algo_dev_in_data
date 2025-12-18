# config.py
import pygame

pygame.init()

GRID_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20

SCREEN_WIDTH = GRID_WIDTH * GRID_SIZE
SCREEN_HEIGHT = GRID_HEIGHT * GRID_SIZE
FPS = 60

# Couleurs
# Couleurs (Thème Dark Modern)
BACKGROUND = (30, 30, 35)      # Gris/Bleu très sombre
GRID_COLOR = (40, 40, 45)      # Grille discrete
SNAKE_HEAD = (60, 200, 100)    # Vert vif
SNAKE_BODY = (46, 139, 87)     # Vert SeaGreen
FOOD_COLOR = (231, 76, 60)     # Rouge tomate
TEXT_COLOR = (240, 240, 240)   # Blanc cassé
