import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0

    #Creating Groups

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, asteroids, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, drawable, updatable)

    #initiating the player

    the_player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    r_asteroidfield = AsteroidField()

    #game loop

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        for spr in drawable :
            spr.draw(screen)

        updatable.update(dt)
        for ast in asteroids :
           if ast.collides_with(the_player):
               log_event("player_hit")
               print("Game over!")
               sys.exit()

           for s in shots:
               if ast.collides_with(s):
                   log_event("asteroid_shot")
                   s.kill()
                   ast.split()
        pygame.display.flip()
        dt = clock.tick(60) / 1000





if __name__ == "__main__":
    main()
