"""Cartoon House of the National Assembly. Built in the building's own frame: u along the front, the entrance towards -v."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from toon import *  # noqa: E402,F403

OUTLINE = [(-44.8, -21.2), (-36.5, -21.2), (-36.6, -20.5), (-12.2, -20.4), (-12.3, -33.7), (-0.7, -33.7), (11.7, -33.7), (11.8, -20.1), (16.7, -20.1), (25.6, -20.1), (30.6, -20.1), (35.8, -20.0), (35.8, -20.7), (44.0, -20.7), (44.0, -12.6), (43.6, -12.6), (43.7, -8.8), (48.9, -8.9), (50.7, -6.8), (53.3, -2.2), (54.6, 2.5), (54.6, 7.5), (54.0, 9.8), (53.4, 12.0), (50.8, 16.6), (49.1, 18.4), (44.0, 18.2), (44.0, 21.9), (44.8, 21.9), (44.9, 30.3), (36.5, 30.3), (36.6, 29.1), (31.5, 29.1), (26.6, 29.1), (22.2, 29.0), (17.3, 29.0), (12.4, 29.0), (12.3, 32.8), (7.0, 32.7), (6.9, 33.6), (0.6, 33.6), (-6.4, 33.6), (-6.5, 32.7), (-11.6, 32.7), (-11.6, 28.8), (-16.7, 28.8), (-21.7, 28.7), (-26.0, 28.6), (-31.1, 28.7), (-35.9, 28.7), (-36.0, 29.8), (-44.4, 29.8), (-44.4, 21.6), (-43.6, 21.6), (-43.6, 17.7), (-48.4, 17.8), (-49.3, 17.8), (-51.0, 15.5), (-53.3, 11.4), (-54.4, 6.9), (-54.5, 1.8), (-53.1, -3.5), (-51.3, -6.9), (-49.7, -9.1), (-49.1, -9.1), (-44.0, -9.1), (-44.0, -12.9), (-44.7, -12.9)]

extrude('stone', OUTLINE, 0, 3)
extrude('wall', OUTLINE, 3, 19)
for z, h in [(10.4, 0.9), (19, 1.6)]:
    for edge in edges(OUTLINE, shortest=1.5):
        pane('trim', edge, edge[3]/2, z, edge[3] + 0.8, h, depth=0.7)
extrude('trim', OUTLINE, 20.6, 21)
for edge in edges(OUTLINE, shortest=3.5):
    a, d, out, length = edge
    count = max(int(length // 4.8), 1)
    for k in range(count):
        s = (k + 0.5) * length / count
        middle = a + d*s
        if middle[1] < -30 and abs(middle[0]) < 13:
            continue  # behind the portico
        pane('glass', edge, s, 4.4, 2.6, 4.8)
        pane('glass', edge, s, 12.2, 2.6, 5.8, arched=True)

# the portico: steps, the door, six columns and a pediment
for k in range(4):
    box('stone', 0, -41.5 + k*0.9, k*0.75, 25 - k, 7 - k*0.9, 0.75)
box('stone', 0, -36.5, 0, 24, 5, 3)
for x in (-6, 0, 6):
    for edge in edges([(-12, -34), (12, -34), (12, -33), (-12, -33)]):
        if edge[2][1] < 0:
            pane('door', edge, 12 + x, 3, 3.8, 6.8, arched=True)
            pane('glass', edge, 12 + x, 12.2, 3.2, 5.8, arched=True)
for x in np.linspace(-10, 10, 6):
    cyl('trim', x, -37.5, 3, 1.35, 0.9, 12)
    cyl('white', x, -37.5, 3.9, 0.95, 13.2, 12)
    cyl('trim', x, -37.5, 17.1, 1.35, 0.9, 12)
box('wall', 0, -36.3, 18, 23, 4.8, 2.6)
corners = [(-12, 20.6), (12, 20.6), (0, 26.6)]
pediment = [(x, y, z) for y in (-39, -34) for x, z in corners]
add('wall', pediment, [(0, 1, 2), (3, 5, 4), (0, 3, 4), (0, 4, 1), (1, 4, 5), (1, 5, 2), (2, 5, 3), (2, 3, 0)])
for x0, x1 in [(-12.8, 0), (0, 12.8)]:  # the two slopes of its roof
    z = lambda x: 27.2 - abs(x)*6.6/12
    roof = [(x0, -39.5, z(x0)), (x1, -39.5, z(x1)), (x1, -34, z(x1)), (x0, -34, z(x0))]
    add('trim', roof, [(0, 1, 2), (0, 2, 3)])

# "Black horses at play": a rearing horse and a man on each side of the steps
for side in (-1, 1):
    x = 17*side
    box('stone', x, -38.5, 0, 6, 8, 4.5)
    box('trim', x, -38.5, 4.5, 6.6, 8.6, 0.7)
    for dx in (-1, 1):
        box('bronze', x + dx, -36.6, 5.2, 0.9, 0.9, 3.4)
    prism('bronze', [(x-1.6, -40), (x+1.6, -40), (x+1.6, -35.8), (x-1.6, -35.8)], 8.3, 11)
    box('bronze', x, -40.3, 10.2, 1.8, 1.8, 3.6)
    box('bronze', x, -41.4, 12.6, 1.5, 2.8, 1.6)
    for dx in (-0.9, 0.9):
        box('bronze', x + dx, -41.3, 8.4, 0.7, 2.4, 0.7)
    cyl('bronze', x + 2.6*side, -39.5, 5.2, 0.75, 4.4, 8)
    head_ = trimesh.creation.icosphere(subdivisions=2, radius=1.0)
    head_.apply_translation((x + 2.6*side, -39.5, 10.5))
    add('bronze', head_.vertices, head_.faces, outline=False)

# central dome on its square base and drum
box('wall', 0, -21, 21, 23, 23, 7)
box('trim', 0, -21, 28, 25, 25, 1.2)
cyl('wall', 0, -21, 29.2, 9.5, 8, 24)
for i in range(12):
    a = i*np.pi/6
    n_, t_ = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    pts = [tuple(np.array((0, -21)) + n_*r + t_*v) for r, v in ((9.3, -1.2), (9.8, -1.2), (9.8, 1.2), (9.3, 1.2))]
    prism('glass', pts, 30.5, 35.5)
cyl('trim', 0, -21, 37.2, 10.6, 1.2, 24)
dome('green', 0, -21, 38.4, 9.8, 9.5, 32, 10)
cyl('white', 0, -21, 49, 2.3, 3.6, 12)
dome('green', 0, -21, 52.6, 2.7, 2.2, 16, 5)
cyl('gold', 0, -21, 55.2, 0.35, 8, 8)
for k, colour in enumerate(['white', 'blue', 'red']):  # the flag, red on top
    box(colour, 2.9, -21, 59 + k*1.3, 5.2, 0.4, 1.3)

# a smaller dome over each end pavilion
for x in (-42, 42):
    box('wall', x, 4.5, 21, 17, 17, 4)
    box('trim', x, 4.5, 25, 18.5, 18.5, 1)
    cyl('wall', x, 4.5, 26, 6.5, 3.5, 16)
    cyl('trim', x, 4.5, 29.5, 7.3, 0.9, 16)
    dome('green', x, 4.5, 30.4, 6.7, 6.2, 24, 8)
    cyl('gold', x, 4.5, 37.4, 0.4, 3.5, 8)

# roof of the central hall
box('stone', 0, 6, 21, 34, 30, 3)
box('trim', 0, 6, 24, 36, 32, 0.8)

export(sys.argv[1], heading=-42.7)  # the walls in OpenStreetMap
