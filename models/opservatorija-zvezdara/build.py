"""Astronomical Observatory on Zvezdara: main building and domed pavilions, domes drawn larger. Outlines from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.3
MAIN = ccw([(-17,-8),(-17,-3),(-22,-3),(-22,3),(-17,3),(-17,7),(7,10),(7,7),(22,7),(22,-8)])
extrude('stone', MAIN, 0, 2)
extrude('wall', MAIN, 2, 11)
for edge in edges(MAIN, 4):
    n = max(int(edge[3] // 4), 1)
    for k in range(n):
        for z in (3, 7):
            pane('slated', edge, (k + 0.5)*edge[3]/n, z, 1.6, 2.8, arched=True)
extrude('white', MAIN, 11, 12)
extrude('red', shrink(MAIN, 0.94), 12, 13.5)

def pavilion(x, y, r, h):
    cyl('wall', x, y, 0, r, h, 16)
    cyl('white', x, y, h, r + 0.6, 1, 24)
    dome('white', x, y, h + 1, r, r*0.95, 24, 8)
    for t in np.linspace(0, np.pi/2, 7)[:-1]:
        z = lambda a: h + 1 + r*0.95*1.15*np.sin(a)
        rr = lambda a: r*np.cos(a)*(1 + 0.13*np.sin(2.2*a) if a < 1.42 else 1) + 0.15
        a, b = t, t + np.pi/12
        rod('slated', (x, y - rr(a), z(a)), (x, y - rr(b), z(b)), 0.16*r)
    for edge in edges(circle(x, y, r, 8)):
        pane('slated', edge, edge[3]/2, 1.5, 1.4, 2.6, arched=True)
    pane('door', list(edges(rect(x, y - r + 0.6, 3, 1)))[0], 1.5, 0, 2.2, 3.6, depth=0.8, arched=True)

pavilion(-12, 0, 7, 14)
pavilion(14, 0, 5.5, 13)
pavilion(75, -83, 11, 9)
for x, y, r in [(8,-89,5),(39,-59,6),(55,5,5.5),(25,29,6),(-78,20,7)]:
    pavilion(x, y, r, 6)
rod('dark', (75, -86, 17), (75, -101, 30), 2.0, r1=2.6)
for x, y, s in [(-35,-30,1.2),(30,-30,1.0),(-30,35,1.3),(48,-40,1.1),(-55,-55,1.2),(50,45,1.0),(95,-55,1.1),(-10,-65,1.3),(-50,0,1.0)]:
    tree(x, y, s)
export(sys.argv[1])
