from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame


class Asteroid(CircleShape):
    def __init__(self, x:float, y:float, radius:float):
        super().__init__(x, y, radius)

    def draw(self, screen:pygame.Surface) -> None:
       pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt:float ):
        self.position += self.velocity * dt
