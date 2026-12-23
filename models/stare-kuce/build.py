"""A row of old town houses, as in Zemun and Skadarlija."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.22

def house(x, y, w, d, h, deg, wall, roof, floors=1):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    at = lambda u, v, z: (x + u*c - v*s, y + u*s + v*c, z)
    body = rect(x, y, w, d, deg)
    prism('stone', body, 0, 1)
    prism(wall, body, 1, h)
    e, r = 1.0, h + d*0.45
    v = [at(u, sd*(d/2 + e), h) for u in (-w/2 - e, w/2 + e) for sd in (-1, 1)] + [at(u, 0, r) for u in (-w/2 - e, w/2 + e)]
    add(roof, v, [(0,2,5),(0,5,4),(1,4,5),(1,5,3)])
    for u in (-w/2, w/2):
        add(wall, [at(u, -d/2, h), at(u, d/2, h), at(u, 0, r - 0.4)], [(0,1,2)])
    add('door', [at(w*0.22 + a, -d*0.18 + b, z) for z in (h, r + 0.8) for a, b in ((-1,-1),(1,-1),(1,1),(-1,1))],
        [(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7),(4,5,6),(4,6,7)])
    for edge in edges(body):
        n = max(int(edge[3] // 4.5), 1)
        for k in range(n):
            sx = (k + 0.5)*edge[3]/n
            for floor in range(floors):
                if floor == 0 and k == 0 and edge[3] == list(edges(body))[0][3]:
                    pane('door', edge, sx, 0, 2.4, 4, depth=0.4, arched=True)
                    continue
                pane('white', edge, sx, 2.2 + floor*4.4, 2.6, 2.8, depth=0.25)
                pane('slated', edge, sx, 2.5 + floor*4.4, 1.9, 2.2, depth=0.4)

for x, w, h, floors, wall, roof in [(-21,11,10,2,'yellow','red'),(-9.5,10,14,3,'white','slate'),(1,9,11,2,'trim','door'),(11,10,13,3,'wall','red'),(22,10,9.5,2,'stone','slate')]:
    house(x, 0, w, 11, h, 0, wall, roof, floors)
for x in (-16, 7, 17):
    rod('dark', (x, -9, 0), (x, -9, 6), 0.3)
    ball('gold', x, -9, 6.6, 0.9)
export(sys.argv[1], heading=20)
