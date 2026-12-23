"""Belgrade Fortress: upper town walls, clock tower and Stambol gate. Outlines from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.5
WALLS = [(-190,-58),(-149,-71),(-129,-70),(-110,-101),(-72,-151),(-85,-162),(-72,-179),(-49,-155),(-54,-133),(-22,-115),(29,-80),
         (92,-29),(190,30),(189,41),(148,90),(109,135),(91,155),(77,170),(55,172),(24,145),(-22,98),(-72,69),(-105,43),(-119,35),
         (-161,6),(-170,-9),(-171,-33),(-182,-40)]
for a, d, out, length in edges(ccw(WALLS)):
    deg = np.degrees(np.arctan2(d[1], d[0]))
    mid = a + d*length/2
    prism('door', rect(*mid, length + 3, 5, deg), 0, 9)
    prism('stone', rect(*mid, length + 3, 6, deg), 9, 10)
    for k in range(int(length // 7)):
        prism('door', rect(*(a + d*(k + 0.5)*length/int(length // 7)), 3.2, 6, deg), 10, 13)
for x, y in [(-190,-58),(-72,-179),(190,30),(55,172),(-171,-33)]:
    cyl('door', x, y, 0, 9, 13, 8)
    cyl('stone', x, y, 13, 10, 1.5, 8)
    loft('red', circle(x, y, 10, 8), circle(x, y, 0.3, 8), 14.5, 23)

# clock tower
X, Y = 62, -46
box('door', X, Y, 0, 14, 14, 16)
box('stone', X, Y, 16, 16, 16, 2)
box('wall', X, Y, 18, 11, 11, 16)
for edge in edges(rect(X, Y, 11, 11)):
    pane('slated', edge, 5.5, 25.2, 5.4, 5.4, depth=0.3, arched=True)
    pane('white', edge, 5.5, 26, 3.8, 3.8, depth=0.6, arched=True)
    pane('ink', edge, 5.5, 27.6, 0.5, 2, depth=0.9)
    pane('ink', edge, 6.2, 27.6, 1.8, 0.5, depth=0.9)
    pane('slated', edge, 5.5, 19, 2.6, 4.5, depth=0.4, arched=True)
box('white', X, Y, 34, 13, 13, 1.2)
loft('slate', rect(X, Y, 12, 12), rect(X, Y, 3, 3), 35.2, 42)
cyl('wall', X, Y, 42, 2, 3, 8)
dome('slated', X, Y, 45, 2.4, 2.4, 12, 5)
cross(X, Y, 47.6, 3.5)

# Stambol gate
X, Y = 80, -86
for s in (-1, 1):
    cyl('stone', X + s*13, Y, 0, 8, 17, 8)
    loft('red', circle(X + s*13, Y, 9.5, 8), circle(X + s*13, Y, 0.3, 8), 17, 27)
    box('stone', X + s*5.5, Y, 0, 4, 9, 14)
box('stone', X, Y, 10, 12, 9, 4)
box('white', X, Y, 14, 14, 10, 1.2)
box('dark', X, Y, 0, 7, 6, 10)
for x, y, s in [(-60,-20,1.3),(-90,0,1.1),(-30,30,1.4),(10,60,1.2),(40,90,1.1),(100,30,1.3),(-120,-40,1.2),(-40,-60,1.1),(20,-10,1.2),(130,55,1.0),(-10,120,1.1)]:
    tree(x, y, s)
export(sys.argv[1])
