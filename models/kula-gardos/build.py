"""Cartoon Millennium Tower on Gardoš hill in Zemun, 36 m."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.22

def square(x, y, w):
    return [(x-w/2, y-w/2), (x+w/2, y-w/2), (x+w/2, y+w/2), (x-w/2, y+w/2)]

def windows(poly, z, w, h, color='slated'):
    for edge in edges(poly):
        pane(color, edge, edge[3]/2, z, w, h, depth=0.3, arched=True)

extrude('stone', square(0, 0, 11), 0, 2.5)
extrude('door', square(0, 0, 9), 2.5, 17)
for z in (6, 10, 14, 17):
    extrude('wall', square(0, 0, 9.4), z, z + 0.5)
windows(square(0, 0, 9), 2.8, 2.2, 3.2)
windows(square(0, 0, 9), 7.2, 1.4, 2.4)
windows(square(0, 0, 9), 11.2, 1.4, 2.4)
extrude('wall', square(0, 0, 11), 17.5, 19)        # the gallery
for x, y in square(0, 0, 10.6):
    box('wall', x, y, 19, 0.6, 0.6, 1.4)
extrude('door', square(0, 0, 6.6), 19, 26)
windows(square(0, 0, 6.6), 20, 1.8, 4)
extrude('wall', square(0, 0, 7.6), 26, 27)
cyl('door', 0, 0, 27, 2.8, 3, 8)
cyl('wall', 0, 0, 30, 3.3, 0.6, 8)
loft('slate', circle(0, 0, 3.2, 8), circle(0, 0, 0.2, 8), 30.6, 36)
cyl('gold', 0, 0, 36, 0.15, 3.5, 6)
box('red', 1.0, 0, 38.2, 2.0, 0.15, 1.1)
for x, y in square(0, 0, 9):                        # turrets on the corners
    cyl('door', x, y, 2.5, 1.25, 19.5, 8)
    cyl('wall', x, y, 17.3, 1.55, 0.7, 8)
    cyl('wall', x, y, 22, 1.55, 0.6, 8)
    loft('slate', circle(x, y, 1.45, 8), circle(x, y, 0.1, 8), 22.6, 26.5)

export(sys.argv[1])
