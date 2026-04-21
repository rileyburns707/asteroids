import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:  # small asteroid
            return
        else:   # medium or large asteroid
            log_event("asteroid_split")
            rand_num = random.uniform(20, 50)
            astro1_vector = pygame.math.Vector2.rotate(self.velocity, rand_num)
            astro2_vector = pygame.math.Vector2.rotate(self.velocity, -rand_num)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            
            astro1 = Asteroid(self.position.x, self.position.y, new_radius)
            astro2 = Asteroid(self.position.x, self.position.y, new_radius)
            astro1.velocity = astro1_vector * 1.2
            astro2.velocity = astro2_vector * 1.2
        
        
