import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS, ASTEROID_KINDS
from logger import log_event





class Asteroid(CircleShape):
    def __init__ (self, x, y, size):
        super().__init__(x, y, size)
        
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            new_asteroid1_rotation = self.velocity.rotate(random_angle)
            new_asteroid2_rotation = self.velocity.rotate(-random_angle)
            new_size = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(self.position.x, self.position.y, new_size)
            new_asteroid2 = Asteroid(self.position.x, self.position.y, new_size)
            new_asteroid1.velocity = new_asteroid1_rotation * 1.2
            new_asteroid2.velocity = new_asteroid2_rotation * 1.2


