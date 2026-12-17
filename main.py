import math
import random
from array import array
from functools import lru_cache

import pygame
from player import Player
from asteroidfield import AsteroidField
from art import sky, planet, rock, ICE, CYAN, GOLD, PINK, MUTED, SIZE

STEP = 1 / 120


@lru_cache(None)
def font(size, italic):
    face = pygame.font.Font(None, size)
    face.set_italic(italic)
    return face


def label(screen, value, pos, size=28, color=ICE, italic=False, center=False):
    image = font(size, italic).render(str(value), True, color)
    screen.blit(image, image.get_rect(center=pos) if center else pos)


@lru_cache(None)
def tone(start, end, duration):
    samples = array("h")
    for i in range(round(duration * 44100)):
        t = i / 44100
        phase = math.tau * t * (start + (end - start) * t / (2 * duration))
        samples.append(int(4200 * math.sin(phase) * (1 - t / duration)**2))
    return pygame.mixer.Sound(buffer=samples)


class Game:
    def __init__(self):
        self.sky = sky()
        self.planet = planet()
        self.best = 0
        self.sound = bool(pygame.mixer.get_init())
        self.start()
        self.state = "title"

    def start(self):
        self.rocks = pygame.sprite.Group()
        self.shots = pygame.sprite.Group()
        self.field = AsteroidField(self.rocks)
        self.player = Player(640, 360)
        self.elapsed = self.score = self.combo = self.window = 0
        self.lives = 3
        self.sparks = []
        self.state = "play"

    def play(self, *args):
        if self.sound:
            tone(*args).play()

    def event(self, event):
        if event.type == pygame.WINDOWFOCUSLOST and self.state == "play":
            self.state = "pause"
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_m and pygame.mixer.get_init():
            self.sound = not self.sound
        if self.state in ("title", "over"):
            if event.key in (pygame.K_RETURN, pygame.K_r, pygame.K_SPACE):
                self.start()
        elif event.key in (pygame.K_p, pygame.K_ESCAPE):
            self.state = "play" if self.state == "pause" else "pause"
        elif self.state == "play" and event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
            self.player.boost()

    def burst(self, pos, color):
        for _ in range(18):
            velocity = pygame.Vector2(random.uniform(40, 270), 0).rotate(random.randrange(360))
            self.sparks.append((pos.copy(), velocity, random.uniform(.15, .48), color))

    def collisions(self):
        for asteroid in self.rocks:
            shot = next((s for s in self.shots if asteroid.collides_with(s)), None)
            if shot:
                shot.kill()
                asteroid.split()
                self.combo = min(5, self.combo + 1) if self.window > 0 else 1
                self.window = 2
                self.score += (80 - asteroid.radius) * self.combo
                self.best = max(self.score, self.best)
                self.burst(asteroid.position, GOLD)
                self.play(180, 32, .22)
            elif self.player.shield <= 0 and asteroid.collides_with(self.player):
                asteroid.kill()
                self.lives -= 1
                self.player.shield = 2
                self.window = 0
                self.burst(self.player.position, PINK)
                self.play(310, 22, .55)
                if not self.lives:
                    self.state = "over"
                    return

    def update(self, dt):
        if self.state != "play":
            return
        self.elapsed += dt
        self.window -= dt
        self.field.level = 1 + int(self.elapsed / 20)
        self.field.update(dt)
        shot = self.player.update(dt)
        if shot is not None:
            self.shots.add(shot)
            self.play(940, 210, .09)
        self.rocks.update(dt)
        self.shots.update(dt)
        self.collisions()
        self.sparks = [(p + v * dt, v, life - dt, c)
                       for p, v, life, c in self.sparks if life > dt]

    def title(self, screen):
        screen.blit(self.planet, self.planet.get_rect(center=(968, 313)))
        for x, y, radius in [(791, 136, 20), (1120, 535, 60), (860, 518, 40)]:
            screen.blit(rock(radius, 1), (x, y))
        label(screen, "A S T E R O I D    /    0 1", (92, 119), 28, GOLD)
        label(screen, "ORAGE", (83, 175), 148, ICE, True)
        label(screen, "ORBITAL", (83, 279), 148, CYAN, True)
        pygame.draw.rect(screen, CYAN, (92, 450, 344, 58), border_radius=6)
        label(screen, "ENTRÉE    /    DÉCOLLER", (264, 480), 31, "#10112b", False, True)
        label(screen, "ZQSD ou flèches   ·   Piloter       ESPACE   ·   Tir continu       MAJ   ·   Esquive",
              (92, 602), 28)
        label(screen, "P   ·   Pause       M   ·   Son       Enchaîne les tirs réussis en moins de 2 s pour multiplier tes points.",
              (92, 646), 24, MUTED)

    def draw(self, screen):
        screen.blit(self.sky, (0, 0))
        if self.state == "title":
            self.title(screen)
            return
        for group in (self.rocks, self.shots):
            for sprite in group:
                sprite.draw(screen)
        for p, v, life, color in self.sparks:
            pygame.draw.line(screen, color, p, p - v * life * .12, 3)
        self.player.draw(screen)
        label(screen, f"{self.score:06}", (30, 22), 46, ICE, True)
        if self.window > 0:
            label(screen, f"x{self.combo}", (182, 26), 36, GOLD)
            pygame.draw.rect(screen, GOLD, (182, 55, 34*self.window, 3))
        label(screen, f"SECTEUR  {self.field.level:02}", (640, 37), 27, MUTED, center=True)
        for i in range(3):
            pygame.draw.rect(screen, PINK if i < self.lives else "#48354e",
                             (1130 + i*41, 24, 36, 12), border_radius=3)
        pygame.draw.rect(screen, CYAN, (1130, 45, 118*(1-max(0, self.player.cooldown)/3), 5))
        if self.state != "play":
            veil = pygame.Surface(SIZE, pygame.SRCALPHA)
            veil.fill((8, 7, 28, 200))
            screen.blit(veil, (0, 0))
            paused = self.state == "pause"
            label(screen, "PAUSE" if paused else "FIN DE VOL", (640, 273), 104, ICE, True, True)
            label(screen, f"Score  {self.score}     /     Record de session  {self.best}",
                  (640, 364), 34, GOLD, center=True)
            label(screen, "P   /   REPRENDRE" if paused else "ENTRÉE   /   REJOUER",
                  (640, 446), 32, CYAN, center=True)


def main():
    pygame.mixer.pre_init(44100, -16, 1, 512)
    pygame.init()
    pygame.display.set_caption("Asteroid   /   Orage orbital")
    screen = pygame.display.set_mode(SIZE)
    clock = pygame.time.Clock()
    game = Game()
    remaining = 0
    while True:
        remaining += min(.1, clock.tick(60) / 1000)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            game.event(event)
        while remaining >= STEP:
            game.update(STEP)
            remaining -= STEP
        game.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    main()
