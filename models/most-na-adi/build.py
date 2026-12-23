"""Cartoon Ada Bridge, origin at the foot of the 200 m pylon. The deck line is from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.8
NORTH = np.array([-0.153, 0.988]); EAST = np.array([0.988, 0.153])  # along and across the deck

def at(s, t=0.0):
    return tuple(NORTH*s + EAST*t)

def strip(color, s0, s1, t0, t1, z0, z1):
    prism(color, [at(s0, t1), at(s0, t0), at(s1, t0), at(s1, t1)][::-1], z0, z1)

strip('white', -215, 390, -22, 22, 14, 17)
strip('slate', -215, 390, -19, -4, 17, 17.6)
strip('slate', -215, 390, 4, 19, 17, 17.6)
strip('stone', -215, 390, -3, 3, 17, 18)
for s in range(-190, 380, 24):
    for t in (-11.5, 11.5):
        strip('white', s, s + 10, t - 0.5, t + 0.5, 17.6, 17.9)
for s in (-200, -120, 250, 370):   # the piers under the deck
    strip('stone', s - 5, s + 5, -12, 12, 0, 14)

# the pylon
cyl('stone', 0, 0, 0, 20, 8, 8)
for z0, z1, r0, r1 in [(8, 60, 13, 10), (60, 130, 10, 7), (130, 185, 7, 3.2), (185, 200, 3.2, 1.0)]:
    loft('wall', circle(0, 0, r0, 8), circle(0, 0, r1, 8), z0, z1)
for z in (60, 130):
    cyl('trim', 0, 0, z - 1.5, 10.8 if z == 60 else 7.8, 3, 8)
cyl('red', 0, 0, 200, 1.6, 4, 8)

def cable(z, s):
    p, q = np.array((0.0, 0.0, z)), np.array((*at(s), 18.0))
    m = trimesh.creation.cylinder(radius=0.75, segment=(p, q), sections=5)
    add('white' if s > 0 else 'stone', m.vertices, m.faces, outline=False)

for k in range(13):
    cable(100 + k*6.5, 55 + k*24)   # the long span over the Sava
for k in range(7):
    cable(112 + k*11, -(55 + k*22))

export(sys.argv[1])
