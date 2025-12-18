# game.py
import random
import pygame
from config import *

class Game:
    def __init__(self, snake):
        self.snake = snake
        self.food = self.spawn_food()

    def spawn_food(self):
        while True:
            p = (random.randint(0, GRID_WIDTH-1), random.randint(0, GRID_HEIGHT-1))
            if p not in self.snake.positions:
                return p

    def update(self):
        self.snake.think(self.food)
        if self.snake.move(self.food):
            self.food = self.spawn_food()

    def draw(self, screen):
        screen.fill(BACKGROUND)

        # Dessiner la grille
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pygame.draw.line(screen, GRID_COLOR, (0, y), (SCREEN_WIDTH, y))

        # Dessiner la nourriture (Cercle)
        fx, fy = self.food
        center_food = (int(fx*GRID_SIZE + GRID_SIZE/2), int(fy*GRID_SIZE + GRID_SIZE/2))
        pygame.draw.circle(screen, FOOD_COLOR, center_food, GRID_SIZE//2 - 2)

        # Dessiner le serpent
        for index, (x, y) in enumerate(self.snake.positions):
            rect = (x*GRID_SIZE + 1, y*GRID_SIZE + 1, GRID_SIZE - 2, GRID_SIZE - 2)
            
            if index == 0:
                # Tête
                pygame.draw.rect(screen, SNAKE_HEAD, rect, border_radius=5)
                
                # Yeux
                center_x = x * GRID_SIZE + GRID_SIZE // 2
                center_y = y * GRID_SIZE + GRID_SIZE // 2
                eye_color = (20, 20, 20)
                eye_size = 3
                
                # Position des yeux relative à la direction
                dx, dy = self.snake.direction
                
                # Logique simplifiée pour les yeux
                if dx != 0: # Horizontal
                    pygame.draw.circle(screen, eye_color, (center_x + dx*4, center_y - 4), eye_size)
                    pygame.draw.circle(screen, eye_color, (center_x + dx*4, center_y + 4), eye_size)
                else: # Vertical
                    pygame.draw.circle(screen, eye_color, (center_x - 4, center_y + dy*4), eye_size)
                    pygame.draw.circle(screen, eye_color, (center_x + 4, center_y + dy*4), eye_size)
                    
            else:
                # Corps
                pygame.draw.rect(screen, SNAKE_BODY, rect, border_radius=3)

