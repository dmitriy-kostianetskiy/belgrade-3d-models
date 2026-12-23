"""Cartoon Cathedral of St Michael the Archangel. Outline from OpenStreetMap, turned so that the church lies along x."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.3
OSM = [(-26,-12),(-20,-19),(-18,-21),(-13,-26),(-7,-20),(-3,-16),(1,-12),(7,-7),(13,0),(15,5),(15,8),(13,12),(10,13),(6,14),
       (2,14),(0,13),(-6,7),(-10,4),(-16,-2),(-20,-6)]
TURN = 45.0
c, s = np.cos(np.radians(TURN)), np.sin(np.radians(TURN))
BODY = [(x*c + y*s, -x*s + y*c) for x, y in OSM]
W = min(p[0] for p in BODY)
mid = (min(p[1] for p in BODY) + max(p[1] for p in BODY))/2
centre = np.mean(BODY, axis=0)

extrude('stone', BODY, 0, 2)
extrude('wall', BODY, 2, 14)
for z in (2, 13.2):
    for edge in edges(BODY, shortest=3):
        pane('white', edge, edge[3]/2, z, edge[3] + 0.4, 0.8, depth=0.5)
for edge in edges(BODY, shortest=4.5):
    n = max(int(edge[3] // 5), 1)
    for k in range(n):
        pane('slated', edge, (k + 0.5)*edge[3]/n, 4.5, 1.8, 6.5, depth=0.4, arched=True)
loft('slate', BODY, [tuple(centre + (np.array(p) - centre)*(0.75, 0.15)) for p in BODY], 14, 20)

def square(x, y, w):
    return [(x-w/2, y-w/2), (x+w/2, y-w/2), (x+w/2, y+w/2), (x-w/2, y+w/2)]

def windows(poly, z, w, h):
    for edge in edges(poly):
        pane('slated', edge, edge[3]/2, z, w, h, depth=0.35, arched=True)

# the front with its pediment, columns and door
x = W + 5.5
extrude('wall', square(x, mid, 11), 0, 27)
for z in (13.5, 20, 27):
    extrude('white', square(x, mid, 12), z, z + 0.8)
windows(square(x, mid, 11), 21.4, 2.8, 4.8)
windows(square(x, mid, 11), 14.8, 2, 3.6)
for dy in (-6.8, -3.2, 3.2, 6.8):
    cyl('white', W - 0.6, mid + dy, 0, 0.7, 13, 10)
extrude('white', [(W - 1.8, mid - 8), (W + 1, mid - 8), (W + 1, mid + 8), (W - 1.8, mid + 8)], 13, 14.4)
tri = [(mid - 8, 14.4), (mid + 8, 14.4), (mid, 18.5)]
v = [(u, y, z) for u in (W - 1.5, W + 0.5) for y, z in tri]
add('wall', v, [(0,1,2), (3,5,4), (0,3,4), (0,4,1), (1,4,5), (1,5,2), (2,5,3), (2,3,0)])
for edge in edges([(W - 0.2, mid - 3), (W + 1, mid - 3), (W + 1, mid + 3), (W - 0.2, mid + 3)]):
    if edge[2][0] < -0.9:
        pane('door', edge, 3, 0, 3.6, 7.5, depth=0.5, arched=True)

# the baroque spire
dome('greend', x, mid, 27.8, 5.6, 4.6, 24, 7)
cyl('gold', x, mid, 33.0, 2.9, 0.8, 8)
cyl('wall', x, mid, 33.8, 2.3, 4.5, 8)
windows(square(x, mid, 4.3), 34.3, 1.2, 3)
cyl('gold', x, mid, 38.3, 2.8, 0.6, 8)
dome('greend', x, mid, 38.9, 2.6, 2.6, 16, 6)
cyl('gold', x, mid, 41.6, 0.7, 2.4, 8)
loft('greend', circle(x, mid, 1.3, 8), circle(x, mid, 0.15, 8), 44, 48)
cross(x, mid, 47.8, 2.8)

export(sys.argv[1], heading=TURN)
