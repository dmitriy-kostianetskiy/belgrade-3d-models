"""Cartoon Hotel Moskva on Terazije. Outline from OpenStreetMap; the main front looks north-east."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.3
OUTLINE = [(-14.7,20.6),(-9.2,-23.4),(-3.5,-21.8),(-0.4,-20.9),(20.8,-14.4),(25.4,-13),(2.3,28),(-6.2,24.3)]
middle = np.mean(OUTLINE, axis=0)
def inset(k, poly=OUTLINE):
    return [tuple(middle + (np.array(p) - middle)*k) for p in poly]

extrude('slate', OUTLINE, 0, 5)
extrude('white', OUTLINE, 5, 5.8)
extrude('wall', OUTLINE, 5.8, 20)
extrude('green', OUTLINE, 20, 24.5)
for z in (10.2, 19.6, 24.5):
    extrude('white', inset(1.02), z, z + 0.7)
for edge in edges(OUTLINE, shortest=5):
    length = edge[3]
    count = int(length // 4.2)
    for k in range(count):
        s = (k + 0.5)*length/count
        pane('glass', edge, s, 0.8, 2.6, 3.6, arched=True)
        for z in (6.8, 11.8, 15.8):
            pane('slated', edge, s, z, 1.8, 2.9, depth=0.4, arched=z > 14)
        pane('white', edge, s, 20.9, 1.9, 2.8, depth=0.35, arched=True)
        pane('slated', edge, s, 21.2, 1.2, 2.2, depth=0.55, arched=True)

# the steep green roof
loft('greend', inset(1.0), inset(0.66), 25.2, 31)
loft('green', inset(0.66), inset(0.6), 31, 32)

def gable(edge, s, w, h):
    """The tall front with its coloured tile picture."""
    a, d, out, _ = edge
    c = a + d*s
    base = [c - d*w/2 - out*2, c + d*w/2 - out*2, c + d*w/2 + out*0.8, c - d*w/2 + out*0.8]
    extrude('wall', [tuple(p) for p in base], 20, 29)
    tri = [(-w/2 - 0.6, 29), (w/2 + 0.6, 29), (0, 29 + h)]
    verts = [(*(c + d*x + out*t), z) for t in (-2, 1.0) for x, z in tri]
    add('green', verts, [(0,1,2),(3,5,4),(0,3,4),(0,4,1),(1,4,5),(1,5,2),(2,5,3),(2,3,0)])
    pane('blue', edge, s, 21, w*0.6, 7, depth=1.2, arched=True)
    pane('gold', edge, s, 30, w*0.18, h*0.35, depth=1.3, arched=True)

front = max(edges(OUTLINE, shortest=10), key=lambda e: e[2] @ np.array([0.87, 0.49]))
gable(front, front[3]*0.5, 13, 9)
for x, y in [OUTLINE[5], OUTLINE[6], OUTLINE[1]]:  # turrets on the corners
    x, y = middle + (np.array((x, y)) - middle)*0.9
    cyl('wall', x, y, 20, 3.4, 10, 8)
    cyl('white', x, y, 30, 3.9, 0.8, 8)
    loft('green', circle(x, y, 3.7, 8), circle(x, y, 0.5, 8), 30.8, 38)
    cyl('gold', x, y, 38, 0.25, 2.5, 8)

export(sys.argv[1])
