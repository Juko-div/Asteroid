import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

    def collides_with(self, other: "CircleShape") -> bool:
        distance = self.position.distance_to(other.position)
        r1 = self.radius
        r2 = other.radius
        return distance <= r1 + r2

    def retire_outside(self, margin):
        from constants import SCREEN_WIDTH, SCREEN_HEIGHT
        x, y = self.position
        if not (-margin <= x <= SCREEN_WIDTH + margin and
                -margin <= y <= SCREEN_HEIGHT + margin):
            self.kill()
