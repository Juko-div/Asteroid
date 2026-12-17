import pygame
from circleshape import CircleShape
from shot import Shot
from constants import (PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED,
                       PLAYER_SHOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS)
from art import ship, CYAN, SIZE


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = self.shoot_timer = self.cooldown = self.dash = 0
        self.shield = 2
        self.thrust = False

    @property
    def forward(self):
        return pygame.Vector2(0, -1).rotate(self.rotation)

    def draw(self, screen):
        sprite = pygame.transform.rotate(ship(self.thrust), -self.rotation)
        screen.blit(sprite, sprite.get_rect(center=self.position))
        if self.shield > 0:
            pygame.draw.circle(screen, CYAN, self.position, 28, 2)

    def boost(self):
        if self.cooldown <= 0:
            self.cooldown = 3
            self.dash = .17
            self.shield = max(self.shield, .35)
            self.velocity = self.forward * 920

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.shoot_timer -= dt
        self.shield -= dt
        self.cooldown -= dt
        left = keys[pygame.K_q] or keys[pygame.K_a] or keys[pygame.K_LEFT]
        right = keys[pygame.K_d] or keys[pygame.K_RIGHT]
        up = keys[pygame.K_z] or keys[pygame.K_w] or keys[pygame.K_UP]
        down = keys[pygame.K_s] or keys[pygame.K_DOWN]
        self.rotation += (right - left) * PLAYER_TURN_SPEED * dt
        self.thrust = up or self.dash > 0
        if self.dash <= 0:
            target = self.forward * (up - down) * PLAYER_SPEED
            self.velocity = self.velocity.lerp(target, min(1, dt * 12))
        self.dash -= dt
        self.position += self.velocity * dt
        self.position.x %= SIZE[0]
        self.position.y %= SIZE[1]
        if keys[pygame.K_SPACE] and self.shoot_timer <= 0:
            shot = Shot(*(self.position + self.forward * 17))
            shot.velocity = self.forward * PLAYER_SHOT_SPEED
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
            return shot
