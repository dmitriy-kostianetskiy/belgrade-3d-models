"""A red city bus. Front is +x: a Studio trip layer points it along the road."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.35

def wheels(xs, half, r):
    for x in xs:
        for side in (-1, 1):
            rod('dark', (x, side*(half-2), r), (x, side*(half+1), r), r, 14)
            rod('white', (x, side*(half+1), r), (x, side*(half+1.4), r), r*0.45, 10)

wheels((-18, 17), 9, 4.5)
box('red', 0, 0, 3.5, 56, 18, 8)
box('glass', 0, 0, 11.5, 55, 17.4, 8)
for x in (-27, -14, 0, 14, 27):
    for y in (-8.8, 8.8):
        box('red', x, y, 11.5, 2, 1, 8)
box('white', 0, 0, 19.5, 57, 18.4, 3)
box('trim', -6, 0, 22.5, 24, 12, 2)
for y in (-6, 6):
    ball('yellow', 28, y, 8, 1.2, 2.4, 1.8)
export(sys.argv[1])
