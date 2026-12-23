"""Cartoon Museum of Contemporary Art at Ušće: six turned cubes with slanted skylights. Outline from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.32
OUTLINE = [(-26,5),(-19,4),(-13,-3),(-14,-10),(-7,-11),(-5,-14),(-2,-18),(-3,-24),(11,-26),(12,-19),(18,-14),(22,-17),(27,-2),
    (20,-1),(15,6),(16,13),(9,14),(4,21),(4,28),(-9,30),(-10,23),(-17,18),(-24,18)]
extrude('slate', OUTLINE, 0, 1.2)
extrude('white', OUTLINE, 1.2, 6)
extrude('stone', OUTLINE, 6, 6.8)
for edge in edges(OUTLINE, shortest=5):
    pane('glass', edge, edge[3]/2, 2, edge[3] - 2, 3, depth=0.3)

def square(x, y, half, turn=40.0):
    return [(x + half*np.sqrt(2)*np.cos(np.radians(turn + 45 + 90*k)), y + half*np.sqrt(2)*np.sin(np.radians(turn + 45 + 90*k))) for k in range(4)]

for x, y, h in [(-14,8,12), (-2,-4,15), (7,-15,11), (14,-3,13), (3,9,17), (-4,19,12)]:
    cube = square(x, y, 6.2)
    extrude('white', cube, 6.8, h)
    for edge in edges(cube):
        pane('glass', edge, edge[3]/2, h - 4, edge[3]*0.55, 2.6, depth=0.3)
    # a wedge of glass leaning up to one side
    a, b, c, d = cube
    v = [(*a, h), (*b, h), (*c, h), (*d, h), (*c, h + 6), (*d, h + 6)]
    add('glass', v, [(0,1,4), (0,4,5), (1,2,4), (3,0,5)])
    add('white', v, [(2,3,5), (2,5,4)])

export(sys.argv[1])
