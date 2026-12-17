"""Décors et sprites originaux dessinés à la résolution du pixel art."""
import math
import random
from functools import lru_cache

import pygame as pg

from constants import SCREEN_WIDTH, SCREEN_HEIGHT

ICE = "#e9fbff"
CYAN = "#56f8ed"
GOLD = "#ffb659"
PINK = "#ff547d"
MUTED = "#a5aecf"
SIZE = SCREEN_WIDTH, SCREEN_HEIGHT


def sky():
    rng = random.Random(47)
    canvas = pg.Surface((640, 360))
    for y in range(360):
        pg.draw.line(canvas, (10 + y // 30, 11, 32 + y // 16), (0, y), (640, y))
    for _ in range(4500):
        x = rng.randrange(640)
        y = int(rng.gauss(310 - x * .38, 32))
        pg.draw.circle(canvas, rng.choice(["#20143c", "#24183f", "#291945"]),
                       (x, y), rng.randrange(1, 8))
    for _ in range(650):
        x, y = rng.randrange(640), rng.randrange(360)
        color = rng.choice(["#5f5188", "#827bb8", "#494571", "#babdea"])
        if rng.random() < .04:
            pg.draw.line(canvas, color, (x-1, y), (x+1, y))
            pg.draw.line(canvas, color, (x, y-2), (x, y+2))
        canvas.set_at((x, y), color)
    return pg.transform.scale(canvas, SIZE)


def planet():
    surface = pg.Surface((400, 300), pg.SRCALPHA)
    colors = ["#ffcf85", "#ff996b", "#fc696d", "#df426c", "#aa366f",
              "#7c3068", "#52265c", "#391e50"]
    for y in range(-104, 105):
        w = round(math.sqrt(104**2 - y**2))
        band = int((y + 104 + 5 * math.sin(y * .37)) / 26)
        pg.draw.line(surface, colors[min(7, band)], (200-w, 150+y), (200+w, 150+y))
    for r, color, width in [(181, "#ff956e", 2), (172, "#ffdf9a", 6), (163, PINK, 2)]:
        pg.draw.arc(surface, color, (200-r, 120, r*2, 60), math.pi, 2*math.pi, width)
        for x in range(105, r):
            y = round(30 * math.sqrt(1 - (x/r)**2))
            for sign in (-1, 1):
                pg.draw.line(surface, color, (200+sign*x, 150-y), (200+sign*x, 150-y+width-1))
    return pg.transform.rotozoom(surface, 22, 1.8)


@lru_cache(None)
def ship(boost):
    sprite = pg.Surface((24, 24), pg.SRCALPHA)
    def poly(color, *points):
        pg.draw.polygon(sprite, color, points)
    poly(CYAN, (9, 17), (12, 23 if boost else 20), (15, 17))
    poly("#526399", (2, 20), (4, 12), (12, 3), (20, 12), (22, 20), (12, 16))
    poly(ICE, (3, 17), (12, 1), (21, 17), (12, 13))
    poly("#91b4d8", (12, 1), (16, 17), (8, 17))
    poly("#192449", (12, 5), (15, 13), (9, 13))
    poly(CYAN, (12, 6), (13, 10), (11, 10))
    for x in (3, 19):
        pg.draw.rect(sprite, PINK, (x, 14, 2, 5))
    return pg.transform.scale(sprite, (48, 48))


@lru_cache(None)
def rock(radius, variant):
    rng = random.Random(variant + radius)
    size = radius + 4
    sprite = pg.Surface((size, size), pg.SRCALPHA)
    center = pg.Vector2(size / 2)
    rim = [center + pg.Vector2(0, radius * rng.uniform(.44, .54)).rotate(i*24)
           for i in range(15)]
    inner = [center.lerp(p, rng.uniform(.55, .84)) for p in rim]
    pg.draw.polygon(sprite, "#695782", rim)
    palette = ["#44385f", "#504266", "#9482a1", "#c5adc0"]
    for i, p in enumerate(rim):
        shade = int(p.y < center.y) * 2 + rng.randrange(2)
        pg.draw.polygon(sprite, palette[shade], [rim[i-1], p, inner[i], inner[i-1]])
    for _ in range(5):
        p = center + pg.Vector2(radius * rng.uniform(.06, .31), 0).rotate(rng.randrange(360))
        r = max(1, int(radius * rng.uniform(.04, .11)))
        pg.draw.circle(sprite, "#ab8eaa", p + (0, 1), r)
        pg.draw.circle(sprite, "#493959", p, r)
    pg.draw.polygon(sprite, "#dbadba", rim, 1)
    return pg.transform.scale_by(sprite, 2)
