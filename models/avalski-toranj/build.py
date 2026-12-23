"""Cartoon Avala Tower, 205 m: three legs, a triangular shaft, the lookout and the red and white mast."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.6

def triangle(r, rounded=0.28, turn=90.0):
    """An equilateral triangle with its corners cut off, corner radius r."""
    pts = []
    for k in range(3):
        a = np.radians(turn + 120*k)
        for off in (-rounded, rounded):
            pts.append((r*np.cos(a + off), r*np.sin(a + off)))
    return pts

def loft(color, lower, upper, z0, z1):
    n = len(lower)
    v = [(x, y, z0) for x, y in lower] + [(x, y, z1) for x, y in upper]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j), (i, n + j, n + i)]
    for i in range(1, n - 1):
        f += [(n, n + i, n + i + 1), (0, i + 1, i)]
    add(color, v, f)

cyl('stone', 0, 0, 0, 27, 2, 48)
for k in range(3):  # the legs, leaning in to meet under the shaft
    a = np.radians(90 + 120*k)
    out, side = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    def foot(r, depth, half):
        return [tuple(out*(r + u) + side*v) for u, v in ((-depth, -half), (depth, -half), (depth, half), (-depth, half))]
    loft('wall', foot(21, 3.6, 3.0), foot(7, 3.6, 2.6), 2, 40)

loft('wall', triangle(12), triangle(8), 32, 118)
loft('trim', triangle(12.6), triangle(12.4), 38, 41)
for z in range(52, 112, 14):
    r = 12 - (z - 32)*4/86
    loft('glass', triangle(r*1.02, 0.08), triangle(r*1.02 - 0.4, 0.08), z, z + 6)

# the lookout and the cafe
cyl('trim', 0, 0, 116, 9, 2.5)
loft('wall', circle(0, 0, 9, 32), circle(0, 0, 16, 32), 118.5, 125)
cyl('trim', 0, 0, 125, 17, 1.6)
cyl('glass', 0, 0, 126.6, 15, 7)
cyl('trim', 0, 0, 133.6, 16.4, 1.6)
loft('wall', circle(0, 0, 14, 32), circle(0, 0, 6, 32), 135.2, 141)
loft('wall', triangle(6), triangle(4.5), 141, 154)
cyl('trim', 0, 0, 154, 6, 1.5, 24)

for k in range(6):  # the mast
    cyl('red' if k % 2 == 0 else 'white', 0, 0, 155.5 + k*7.5, 2.4 - k*0.3, 7.5, 12)
cyl('red', 0, 0, 200.5, 0.5, 4.5, 8)

export(sys.argv[1])
