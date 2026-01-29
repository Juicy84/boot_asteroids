import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import *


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
        else:
            log_event("asteroid_split")
            ran_rot = random.uniform(20,50)
            ast1_vel = self.velocity.rotate(ran_rot)
            ast2_vel = self.velocity.rotate(-ran_rot)

            new_rad = self.radius - ASTEROID_MIN_RADIUS

            ast1 = Asteroid(self.position.x, self.position.y, new_rad)
            ast2 = Asteroid(self.position.x, self.position.y, new_rad)

            ast1.velocity = ast1_vel * 1.2
            ast2.velocity = ast2_vel * 1.2

