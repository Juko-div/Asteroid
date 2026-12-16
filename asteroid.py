from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
import pygame
import random

from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x:float, y:float, radius:float):
        super().__init__(x, y, radius)

    def draw(self, screen:pygame.Surface) -> None:
       pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt:float ):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS :
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        velocity_1 = self.velocity.rotate(angle)
        velocity_2 = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        Ast_1 = Asteroid(self.position.x, self.position.y, new_radius)
        Ast_1.velocity = velocity_1 * 1.2
        Ast_2 = Asteroid(self.position.x, self.position.y, new_radius)
        Ast_2.velocity = velocity_2
