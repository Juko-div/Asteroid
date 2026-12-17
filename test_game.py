import os
import unittest
from collections import defaultdict
from unittest.mock import patch

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame
from asteroid import Asteroid
from main import Game, STEP
from shot import Shot


class GameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.mixer.pre_init(44100, -16, 1)
        pygame.init()
        cls.screen = pygame.display.set_mode((1280, 720))

    def setUp(self):
        self.game = Game()
        self.game.draw(self.screen)
        self.key(pygame.K_RETURN)

    def key(self, key):
        self.game.event(pygame.event.Event(pygame.KEYDOWN, key=key))

    def test_split_once(self):
        self.game.rocks.add(Asteroid(200, 200, 60))
        self.game.shots.add(Shot(200, 200), Shot(200, 200))
        self.game.collisions()
        self.assertEqual(len(self.game.rocks), 2)
        self.assertEqual(len(self.game.shots), 1)
        self.assertEqual(self.game.score, 20)
        self.game.collisions()
        self.assertEqual(self.game.score, 100)

    def test_lives_and_restart(self):
        for lives in (2, 1, 0):
            self.game.player.shield = 0
            self.game.rocks.add(Asteroid(640, 360, 20), Asteroid(640, 360, 20))
            self.game.collisions()
            self.assertEqual(self.game.lives, lives)
        self.assertEqual(self.game.state, "over")
        self.game.draw(self.screen)
        self.key(pygame.K_RETURN)
        self.assertEqual(self.game.lives, 3)
        self.assertFalse(self.game.rocks)

    def test_dash_pause_and_wrap(self):
        player = self.game.player
        player.position.y = 1
        self.key(pygame.K_LSHIFT)
        self.key(pygame.K_p)
        self.game.update(STEP)
        self.assertEqual(player.position.y, 1)
        self.key(pygame.K_p)
        self.game.update(STEP)
        self.assertGreater(player.position.y, 700)
        self.key(pygame.K_LSHIFT)
        self.assertLess(player.cooldown, 3)

    def test_fire_and_cleanup(self):
        keys = defaultdict(int, {pygame.K_SPACE: 1})
        with patch("pygame.key.get_pressed", return_value=keys):
            for _ in range(24):
                self.game.update(STEP)
        self.assertEqual(len(self.game.shots), 2)
        self.game.draw(self.screen)
        self.game.rocks.add(Asteroid(-100, 200, 20))
        for _ in range(70):
            self.game.update(STEP)
        self.assertFalse(self.game.shots)
        self.assertFalse(self.game.rocks)
