import random
import pygame
from art import rock
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.sprite = rock(radius, random.randrange(6))
        self.angle = 0
        self.spin = random.choice((-1, 1)) * random.uniform(12, 45)

    def draw(self, screen):
        sprite = pygame.transform.rotate(self.sprite, self.angle)
        screen.blit(sprite, sprite.get_rect(center=self.position))

    def update(self, dt):
        self.position += self.velocity * dt
        self.angle += self.spin * dt
        self.retire_outside(90)

    def split(self):
        groups = self.groups()
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        angle = random.uniform(28, 55)
        for direction in (-angle, angle):
            child = Asteroid(*self.position, self.radius - ASTEROID_MIN_RADIUS)
            child.velocity = self.velocity.rotate(direction) * 1.2
            child.add(*groups)
