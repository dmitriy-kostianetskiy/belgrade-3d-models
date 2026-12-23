"""Cartoon Western City Gate (Genex). Tower outlines from OpenStreetMap, metres from the middle of the bridge."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from toon import *  # noqa: E402,F403

HOMES = [(-4.1,15.4),(-7.1,10.5),(-12.9,1.0),(-15.7,-3.6),(-6.8,-9.1),(-8.8,-9.1),(-10.5,-9.9),(-11.7,-11.5),(-12,-13.4),
         (-11.4,-15.3),(-10,-16.7),(-8.1,-17.3),(-6.2,-17),(-4.6,-15.8),(-3.7,-14),(-3.7,-12),(-4.7,-10.3),(4.4,-15.9),(16,3.2),(7,8.7)]
OFFICE = [(6.7,8.3),(8.7,8.3),(10.5,9.1),(11.6,10.7),(11.9,12.6),(11.4,14.5),(10,15.9),(8.1,16.5),(6.2,16.2),(4.6,15),(3.7,13.3),
          (3.8,11.3),(4.7,9.6),(-4.2,15.1),(-15.6,-3.3),(-6.6,-8.9),(-8.6,-8.8),(-10.3,-9.7),(-11.5,-11.3),(-11.8,-13.2),
          (-11.2,-15),(-9.9,-16.4),(-8,-17),(-6.1,-16.7),(-4.5,-15.6),(-3.6,-13.8),(-3.6,-11.9),(-4.6,-10.1),(4.1,-15.5),(15.5,2.9)]
homes = [(x + 11.8, y + 19.6) for x, y in HOMES]
office = [(x - 13.1, y - 21.2) for x, y in OFFICE]

for outline, height in [(homes, 102), (office, 96)]:
    extrude('slate', outline, 0, 7)
    extrude('wall', outline, 7, height)
    for z in range(12, height - 3, 6):
        for edge in edges(outline, shortest=7):
            length = edge[3]
            pane('slate', edge, length/2, z, length - 2.4, 2.6)
    extrude('trim', outline, height, height + 1.8)

# the round stair shafts that stick out above the roofs
for x, y, h in [(4.0, 6.0, 114), (-5.0, -7.6, 108)]:
    cyl('stone', x, y, 0, 4.6, h, 20)
    cyl('trim', x, y, h, 5.3, 1.6, 20)
    for z in range(10, h - 6, 12):
        cyl('slate', x, y, z, 4.8, 1.4, 20)

# the two-storey bridge
a, b = np.array([11.8, 19.6]), np.array([-13.1, -21.2])
d = (b - a) / np.linalg.norm(b - a)
s = np.array([-d[1], d[0]]) * 3.6
span = [tuple(p) for p in (a + d*8 - s, b - d*8 - s, b - d*8 + s, a + d*8 + s)]
prism('trim', span, 76, 78)
prism('glass', span, 78, 85)
prism('trim', span, 85, 87)

# the round restaurant on top of the office tower
x, y = -13.1, -21.2
cyl('stone', x, y, 97.8, 5, 7)
cyl('trim', x, y, 104.8, 11, 2)
cyl('glass', x, y, 106.8, 10.4, 5.5)
cyl('trim', x, y, 112.3, 11.4, 1.8)
cyl('slate', x, y, 114.1, 5.5, 3)
cyl('white', x, y, 117.1, 0.7, 14, 8)
cyl('red', x, y, 124, 1.0, 3, 8)

export(sys.argv[1])
