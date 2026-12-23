"""Cartoon St Mark's Church. Outline from OpenStreetMap, turned so that the church lies along x."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

OSM = [(-40.3,-16.4),(-30,-4.7),(-31.4,-3.5),(-25.3,3.5),(-23.7,2.1),(-17.6,9.1),(-20.8,11.9),(-20,12.7),(-17.5,16.2),
       (-16.5,16.6),(-13.3,13.8),(-7.4,20.5),(-8.9,21.8),(-2.7,28.8),(4.3,22.6),(8.2,18.7),(9.1,19.7),(14.9,19.9),(18.7,16.5),
       (18.9,10.9),(18.1,10),(22.5,6.7),(29.5,0.5),(23.5,-6.5),(21.9,-5.2),(16.1,-11.9),(19.4,-14.7),(16.2,-19),(15.3,-19.6),
       (12,-16.8),(6,-23.9),(7.5,-25.3),(1.4,-32.2),(-0.2,-30.9),(-10.1,-43)]
TURN = 44.0
c, s = np.cos(np.radians(TURN)), np.sin(np.radians(TURN))
BODY = [(x*c + y*s, -x*s + y*c) for x, y in OSM]
xs, ys = [p[0] for p in BODY], [p[1] for p in BODY]
W, E, mid = min(xs), max(xs), (min(ys) + max(ys))/2

def stripes(poly, z0, z1, step=2.6):
    z, k = z0, 0
    while z < z1 - 0.1:
        extrude('trim' if k % 2 == 0 else 'red', poly, z, min(z + step, z1))
        z, k = z + step, k + 1

def square(x, y, w, d):
    return [(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]

def tower(x, y, z, r, h):
    """A drum with tall windows under a lead dome."""
    cyl('trim', x, y, z, r, h, 16)
    for i in range(8):
        a = i*np.pi/4
        n_, t_ = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
        prism('slated', [tuple(np.array((x, y)) + n_*u + t_*v) for u, v in ((r*0.9, -r*0.14), (r*1.06, -r*0.14), (r*1.06, r*0.14), (r*0.9, r*0.14))], z + h*0.18, z + h*0.82)
    cyl('red', x, y, z + h, r*1.12, r*0.18, 16)
    dome('slate', x, y, z + h + r*0.18, r*1.02, r*0.95, 24, 7)
    cross(x, y, z + h + r*1.2, r*0.75)

stripes(BODY, 0, 20.8)
extrude('stone', BODY, 20.8, 22)
for edge in edges(BODY, shortest=6):
    a, d, out, length = edge
    for k in range(max(int(length // 7), 1)):
        s_ = (k + 0.5)*length/max(int(length // 7), 1)
        pane('slated', edge, s_, 4, 2.4, 6, depth=0.5, arched=True)
        pane('slated', edge, s_, 13, 2.4, 5, depth=0.5, arched=True)

centre = 4.0
stripes(square(centre, mid, 40, 22), 22, 29)
stripes(square(centre, mid, 22, 40), 22, 29)
extrude('slate', square(centre, mid, 41, 23), 29, 30.2)
extrude('slate', square(centre, mid, 23, 41), 29, 30.2)
stripes(square(centre, mid, 21, 21), 30, 36)
tower(centre, mid, 36, 8.6, 12)
for dx in (-12.5, 12.5):
    for dy in (-12.5, 12.5):
        stripes(square(centre + dx, mid + dy, 8.5, 8.5), 22, 29)
        tower(centre + dx, mid + dy, 29, 3.4, 6)

# the bell tower over the entrance
stripes(square(W + 9, mid, 11, 11), 22, 34)
tower(W + 9, mid, 34, 4.6, 8)
for edge in edges(square(W + 0.3, mid, 1, 16)):
    if edge[2][0] < -0.9:
        pane('door', edge, 8, 0, 5.5, 9, depth=0.9, arched=True)
        pane('white', edge, 8, 10, 7, 6, depth=0.6, arched=True)

export(sys.argv[1], heading=TURN)
