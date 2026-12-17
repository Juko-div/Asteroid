import pygame
from circleshape import CircleShape
from constants import BULLET_RADIUS


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, BULLET_RADIUS)

    def draw(self, screen):
        tail = self.position - self.velocity * .024
        pygame.draw.line(screen, "#14bccf", tail, self.position, 5)
        pygame.draw.circle(screen, "#eaffff", self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt
        self.retire_outside(25)
