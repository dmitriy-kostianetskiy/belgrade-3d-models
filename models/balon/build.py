"""A hot air balloon floating above the city."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.25
Z = 190
for k, color in enumerate(['red','yellow','blue','white','red','yellow','blue','white']):
    a0, a1 = k*np.pi/4, (k + 1)*np.pi/4
    profile = [(5,0),(13,9),(21,20),(24,31),(21,41),(13,48),(0.2,51)]
    v = [(r*np.cos(a), r*np.sin(a), Z + z) for r, z in profile for a in np.linspace(a0, a1, 4)]
    f = []
    for i in range(len(profile) - 1):
        for j in range(3):
            p = i*4 + j
            f += [(p, p + 1, p + 5), (p, p + 5, p + 4)]
    add(color, v, f)
box('door', 0, 0, Z - 16, 8, 8, 6)
box('trunk', 0, 0, Z - 10.6, 9, 9, 1)
for x, y in [(-3.5,-3.5),(3.5,-3.5),(3.5,3.5),(-3.5,3.5)]:
    rod('dark', (x, y, Z - 10), (x*1.3, y*1.3, Z + 0.5), 0.3)
ball('gold', 0, 0, Z - 4, 1.6, rz=2.8)
export(sys.argv[1])
