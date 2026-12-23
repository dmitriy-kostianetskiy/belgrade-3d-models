"""Small sailboats on the Sava and the Danube."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.22
for x, y, s, deg, sail, hull in [(0,0,1.2,25,'white','red'),(30,18,0.9,70,'yellow','blue'),(-24,22,0.8,-10,'white','door')]:
    c, sn = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    at = lambda u, v, z: (x + (u*c - v*sn)*s, y + (u*sn + v*c)*s, z*s)
    plan = [(-8,-3),(4,-3),(11,0),(4,3),(-8,3)]
    loft(hull, [at(u*0.85, v*0.6, 0)[:2] for u, v in plan], [at(u, v, 0)[:2] for u, v in plan], 0, 3*s)
    rod('door', at(0, 0, 3), at(0, 0, 22), 0.35*s)
    add(sail, [at(0.5, 0, 6), at(10, 0, 5), at(0.5, 0, 21)], [(0,1,2)])
    add('white', [at(-0.5, 0, 6), at(-7.5, 1.2, 6), at(-0.5, 0, 18)], [(0,1,2)])
    add('red', [at(0, 0, 22), at(-3.5, 0, 21), at(0, 0, 20)], [(0,1,2)])
    for k in (-1, 1):
        rod('white', at(-9, k*2, 0.4), at(-16, k*4.5, 0.4), 0.45*s, r1=0.05)
export(sys.argv[1])
