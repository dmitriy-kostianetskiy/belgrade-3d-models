"""Partizan Stadium: a black and white bowl with floodlights. Outline from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.5
RIM = ccw([(-103,24),(-90,-5),(-65,-39),(-76,-47),(-66,-61),(-55,-53),(-32,-82),(-19,-101),(-6,-109),(26,-111),(55,-108),(78,-95),(97,-71),(103,-31),(94,1),(36,79),(11,99),(-10,107),(-40,106),(-66,102),(-90,68),(-97,50)])
C = np.mean(RIM, axis=0)
def ring(k):
    return [tuple(C + (np.array(p) - C)*k) for p in RIM]
loft('wall', ring(1.0), ring(1.0), 0, 13, caps=False)
loft('white', ring(1.02), ring(1.02), 11.5, 13.5, caps=False)
loft('white', ring(1.02), ring(0.94), 13.5, 13.6, caps=False)
steps = [0.60, 0.67, 0.74, 0.81, 0.88, 0.94]
for i, (k0, k1) in enumerate(zip(steps, steps[1:])):
    loft('dark' if i % 2 == 0 else 'white', ring(k0), ring(k1), 2 + i*2.2, 2 + (i + 1)*2.2, caps=False)
loft('stone', ring(0.60), ring(0.60), 0, 2, caps=False)
for edge in edges(RIM, 6):
    n = max(int(edge[3] // 10), 1)
    for k in range(n):
        pane('dark', edge, (k + 0.5)*edge[3]/n, 0, 4.5, 8, depth=0.6, arched=True)
extrude('red', ring(0.60), 0, 0.6)
PITCH = 55  # long axis, north-west to south-east
def pitch(color, s, t, w, h, z):
    a = np.radians(PITCH)
    prism(color, rect(C[0] + s*np.cos(-a) - t*np.sin(-a), C[1] + s*np.sin(-a) + t*np.cos(-a), w, h, -PITCH), 0.6, z)
pitch('leaf', 0, 0, 100, 66, 1.2)
for s in range(-40, 41, 20):
    pitch('green', s, 0, 10, 66, 1.3)
for s, t, w, h in [(0,0,1,66),(-49,0,1,66),(49,0,1,66),(0,32.5,99,1),(0,-32.5,99,1),(-35,0,1,36),(35,0,1,36),(-42,18,14,1),(-42,-18,14,1),(42,18,14,1),(42,-18,14,1)]:
    pitch('white', s, t, w, h, 1.6)
centre = circle(*C, 9, 24)
for a, b in zip(centre, centre[1:] + centre[:1]):
    rod('white', (*a, 1.5), (*b, 1.5), 0.6, 6)
for x, y in [(-88,70),(-72,-62),(92,-78),(52,70)]:
    rod('slate', (x, y, 0), (x, y, 42), 2.0, r1=1.2)
    deg = np.degrees(np.arctan2(C[1] - y, C[0] - x)) + 90
    prism('dark', rect(x, y, 16, 3, deg), 42, 50)
    for i in range(4):
        for z in (44, 47):
            a = np.radians(deg)
            u = (i - 1.5)*3.6
            ball('white', x + u*np.cos(a) - 1.8*np.sin(a), y + u*np.sin(a) + 1.8*np.cos(a), z + 0.3, 1.2)
export(sys.argv[1])
