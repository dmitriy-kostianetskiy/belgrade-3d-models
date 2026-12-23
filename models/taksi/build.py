"""A yellow Belgrade taxi. Front is +x: a Studio trip layer points it along the road."""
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

body = 'yellow'
wheels((-9, 9), 8, 4.2)
box(body, 0, 0, 3.5, 32, 16, 7)
base = [(-12, -7.5), (7, -7.5), (7, 7.5), (-12, 7.5)]
top = [(-9, -6.5), (2, -6.5), (2, 6.5), (-9, 6.5)]
loft('glass', base, top, 10.5, 17)
box(body, -3.5, 0, 17, 12, 13.6, 1.4)
for y in (-5, 5):
    ball('yellow', 16, y, 8, 1.2, 2.2, 1.8)
    ball('red', -16, y, 8, 1.0, 2.2, 1.5)
box('white', -3.5, 0, 18.4, 4, 8, 3)
export(sys.argv[1])
