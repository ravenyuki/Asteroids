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
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        random_angel = random.uniform(20, 50)

        vel1 = self.velocity.rotate(random_angel)
        vel2 = self.velocity.rotate(random_angel)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        for vel in [vel1, vel2]:
            asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid.velocity = vel * 1.2
