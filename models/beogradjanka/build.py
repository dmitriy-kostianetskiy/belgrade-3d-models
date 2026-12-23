"""Cartoon Beograđanka (Palata Beograd), 101 m. Outlines from OpenStreetMap, metres from the tower's centre."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from toon import *  # noqa: E402,F403

TOWER = [(-11.5, -8.5), (6.2, -23.2), (19.6, -13.6), (11.0, 8.9), (-6.1, 23.1), (-18.2, 15.4)]
PODIUM = [(-24.1, 20.2), (-18.2, 15.4), (-11.5, -8.5), (6.2, -23.2), (18.9, -34.1), (28.7, -27.4), (37.9, -21.1), (14.5, 39.4), (4.1, 36.1), (-12.3, 23.2), (-17.4, 27.7)]

# the department store around the foot of the tower
extrude('stone', PODIUM, 0, 19)
extrude('trim', PODIUM, 19, 20.4)
for edge in edges(PODIUM, shortest=7):
    length = edge[3]
    count = int(length // 7)
    for k in range(count):
        s = (k + 0.5) * length / count
        pane('glass', edge, s, 1.2, 4.6, 5.5)
        pane('glass', edge, s, 9.5, 4.0, 6.5, arched=True)

# the dark glass tower: tall light strips between darker piers, a band half way up
extrude('slate', TOWER, 20.4, 94)
for z, h in [(56, 2.2), (91.5, 2.5)]:
    for edge in edges(TOWER):
        a, d, out, length = edge
        pane('white', edge, length/2, z, length + 1.2, h, depth=0.9)
for edge in edges(TOWER):
    length = edge[3]
    count = max(int(length // 5.2), 2)
    for k in range(count):
        s = (k + 0.5) * length / count
        for z0, z1 in [(23.5, 53.5), (60.5, 89)]:
            pane('glass', edge, s, z0, length/count*0.55, z1 - z0, depth=0.5)

# crown, plant room and mast
extrude('slated', TOWER, 94, 99)
extrude('white', TOWER, 99, 100)
extrude('slate', [(x*0.9, y*0.93) for x, y in TOWER], 100, 101)
box('slate', 0, 0, 101, 11, 17, 5)
box('white', 0, 0, 106, 12, 18, 1)
cyl('white', 0, 0, 107, 0.8, 16, 8)
for z in (111, 117):
    cyl('red', 0, 0, z, 1.1, 2.5, 8)
ball = trimesh.creation.icosphere(subdivisions=2, radius=1.8)
ball.apply_translation((0, 0, 124.5))
add('red', ball.vertices, ball.faces, outline=False)

export(sys.argv[1])
