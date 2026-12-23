"""A cartoon park, drawn once and placed at several parks by its CSV."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.25
cyl('leaf', 0, 0, 0, 34, 0.5, 40)
for deg in (20, 110):
    prism('stone', rect(0, 0, 68, 5, deg), 0.5, 0.8)
cyl('stone', 0, 0, 0.5, 9, 1.8, 24)
cyl('glass', 0, 0, 2.3, 8, 0.4, 24)
cyl('white', 0, 0, 2.3, 1.2, 4, 10)
cyl('white', 0, 0, 6.3, 3, 0.7, 16)
for t in np.linspace(0, 2*np.pi, 8, endpoint=False):
    u = np.array([np.cos(t), np.sin(t), 0])
    pts = [np.array([0, 0, 7.0]) + u*r + (0, 0, z) for r, z in [(0, 0), (2, 3), (4, 2.6), (5.6, -1), (6.4, -4.4)]]
    for p, q in zip(pts, pts[1:]):
        rod('glass', p, q, 0.45, 6)
for x, y, s in [(-20,12,1.4),(-9,23,1.0),(14,21,1.5),(25,6,1.1),(20,-17,1.3),(4,-25,1.0),(-16,-19,1.5),(-27,-4,1.0)]:
    tree(x, y, s, 0.5)
for x, y, deg in [(11,8,35),(-11,-8,215),(-10,10,135)]:
    for z, w, d, dy in [(2,7,2.2,0),(3,7,0.6,1.1)]:
        prism('door', rect(x - dy*np.sin(np.radians(deg)), y + dy*np.cos(np.radians(deg)), w, d, deg), z, z + (0.6 if dy == 0 else 2))
    prism('dark', rect(x, y, 6, 1.4, deg), 0.5, 2)
for x, y in [(12,-7),(-3,14)]:
    rod('dark', (x, y, 0.5), (x, y, 8), 0.4)
    ball('gold', x, y, 9, 1.3)
export(sys.argv[1])
