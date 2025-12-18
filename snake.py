# snake.py
import random
import numpy as np
from neural_network import NeuralNetwork
from config import GRID_WIDTH, GRID_HEIGHT

DIRECTIONS = [(0,-1), (1,0), (0,1), (-1,0)]

class Snake:
    def __init__(self, network=None):
        self.network = network or NeuralNetwork()
        self.reset()

    def reset(self):
        self.positions = [(GRID_WIDTH//2, GRID_HEIGHT//2)]
        self.direction = random.choice(DIRECTIONS)
        self.length = 3
        self.alive = True
        self.score = 0
        self.steps = 0
        self.steps_without_food = 0
        self.fitness = 0

    def get_head(self):
        return self.positions[0]

    def turn(self, d):
        if (-d[0], -d[1]) != self.direction:
            self.direction = d

    def move(self, food):
        if not self.alive:
            return False

        x, y = self.get_head()
        nx = (x + self.direction[0]) % GRID_WIDTH
        ny = (y + self.direction[1]) % GRID_HEIGHT
        new = (nx, ny)

        if new in self.positions:
            self.alive = False
            return False

        self.positions.insert(0, new)

        if new == food:
            self.score += 1
            self.length += 1
            self.steps_without_food = 0
            return True

        self.positions = self.positions[:self.length]
        self.steps += 1
        self.steps_without_food += 1

        if self.steps_without_food > 120:
            self.alive = False

        return False

    def get_vision(self, food):
        head = self.get_head()
        
        # Vérif collision
        def is_unsafe(pt):
            x, y = pt
            if x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT:
                return True
            if pt in self.positions:
                return True
            return False

        # Directions relatives
        try:    
            dir_idx = DIRECTIONS.index(self.direction)
        except ValueError:
            dir_idx = 0
            
        straight_vec = self.direction
        right_vec = DIRECTIONS[(dir_idx + 1) % 4]
        left_vec = DIRECTIONS[(dir_idx - 1) % 4]
        
        point_straight = (head[0] + straight_vec[0], head[1] + straight_vec[1])
        point_right = (head[0] + right_vec[0], head[1] + right_vec[1])
        point_left = (head[0] + left_vec[0], head[1] + left_vec[1])
        
        # Danger (3)
        danger_straight = 1 if is_unsafe(point_straight) else 0
        danger_right = 1 if is_unsafe(point_right) else 0
        danger_left = 1 if is_unsafe(point_left) else 0
        
        # Direction (4) - One Hot
        dir_up = 1 if self.direction == (0, -1) else 0
        dir_right = 1 if self.direction == (1, 0) else 0
        dir_down = 1 if self.direction == (0, 1) else 0
        dir_left = 1 if self.direction == (-1, 0) else 0
        
        # Nourriture (4) - Relative
        food_left = 1 if food[0] < head[0] else 0
        food_right = 1 if food[0] > head[0] else 0
        food_up = 1 if food[1] < head[1] else 0
        food_down = 1 if food[1] > head[1] else 0
        
        # Total 11 entrées
        vision = [
            danger_straight, danger_right, danger_left,
            dir_left, dir_right, dir_up, dir_down,
            food_left, food_right, food_up, food_down
        ]
        
        return vision

    def think(self, food):
        out = self.network.forward(self.get_vision(food))
        # Choix direction absolue via réseau
        self.turn(DIRECTIONS[np.argmax(out)])

    def calculate_fitness(self):
        # Fitness intelligente :
        # Bonus pomme, malus temps perdu
        self.fitness = (self.score * 500) + (self.steps * 0.1) - (self.steps_without_food * 0.5)
        
        if self.score > 0:
             self.fitness += 1000 # Bonus 1ère pomme
             
        self.fitness = max(0, self.fitness)
        return self.fitness
