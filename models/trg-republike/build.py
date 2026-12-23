"""Republic Square: Prince Michael monument (drawn 2.5 times life size), National Museum and National Theatre."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.35
MUSEUM = [(-72,44),(-34,0),(-19,13),(-15,10),(-9,15),(-11,20),(4,32),(-35,76)]
THEATRE = [(24,39),(29,33),(32,35),(44,17),(51,23),(48,26),(97,70),(100,67),(128,92),(109,113),(81,89),(84,86),(34,42),(31,45)]

def house(poly, wall, h, roof):
    poly = ccw(poly)
    extrude('stone', poly, 0, 4)
    extrude(wall, poly, 4, h)
    for z in (4, h - 0.8):
        for edge in edges(poly, 3):
            pane('white', edge, edge[3]/2, z, edge[3] + 0.4, 0.9, depth=0.5)
    for edge in edges(poly, 4):
        n = max(int(edge[3] // 5), 1)
        for k in range(n):
            s = (k + 0.5)*edge[3]/n
            pane('slated', edge, s, 6, 2.2, 5, arched=True)
            pane('slated', edge, s, 0.6, 2, 2.6)
    extrude(roof, poly, h, h + 2)

house(MUSEUM, 'wall', 17, 'greend')
house(THEATRE, 'yellow', 18, 'slate')
dome('greend', -34, 30, 19, 9, 8, 24, 7)
cyl('gold', -34, 30, 28, 0.6, 3, 6)
box('wall', 75, 66, 20, 16, 16, 6)
loft('slate', rect(75, 66, 17, 17), rect(75, 66, 2, 2), 26, 33)

# the monument: pedestal, horse and rider
cyl('white', 0, 0, 0, 11, 1.2, 24)
loft('stone', rect(0, 0, 12, 9), rect(0, 0, 9, 6), 1.2, 12)
box('white', 0, 0, 12, 11, 8, 1.2)
ball('bronze', 0, 0, 19, 6, 3, 3.4)
for x, y, lift in [(-4,-1.8,0),(-4,1.8,0),(4,-1.8,0),(4,1.8,2.2)]:
    rod('bronze', (x, y, 18), (x + lift*0.7, y, 13.2 + lift), 1.0, r1=0.7)
rod('bronze', (4, 0, 20), (7.5, 0, 25), 2.0, r1=1.2)
rod('bronze', (7, 0, 25.2), (10.5, 0, 23.6), 1.5, r1=0.9)
rod('bronze', (-5.5, 0, 20), (-9, 0, 15), 1.0, r1=0.4)
rod('bronze', (-0.5, 0, 21), (0, 0, 27), 1.8, r1=1.3)
ball('bronze', 0, 0, 28.8, 1.6)
rod('bronze', (0, -1, 26), (8, -4, 25), 0.7)
export(sys.argv[1])
