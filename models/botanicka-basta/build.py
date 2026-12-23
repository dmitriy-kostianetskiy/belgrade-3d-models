"""Jevremovac Botanical Garden: the glasshouse (drawn wider), pond, flower beds and trees. Placement from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.25
A = 3.1  # the glasshouse lies almost north-south
C = np.array([-14.0, 12.0])
D = np.array([-np.sin(np.radians(A)), np.cos(np.radians(A))])
N = np.array([D[1], -D[0]])
at = lambda s, t, z: (*(C + D*s + N*t), z)
def wing(s0, s1):
    mid, length = (s0 + s1)/2, s1 - s0
    body = rect(*at(mid, 0, 0)[:2], 13, length, A)
    prism('stone', body, 0, 1.5)
    prism('glass', body, 1.5, 7)
    prism('white', rect(*at(mid, 0, 0)[:2], 14, length + 1, A), 7, 7.8)
    arc = [(6.5*np.cos(t), 7.8 + 4.5*np.sin(t)) for t in np.linspace(0, np.pi, 9)]
    n = len(arc)
    v = [at(s, x, z) for s in (s0, s1) for x, z in arc]
    f = []
    for i in range(n - 1):
        f += [(i, i + 1, n + i + 1), (i, n + i + 1, n + i)]
    for i in range(1, n - 1):
        f += [(0, i, i + 1), (n, n + i + 1, n + i)]
    add('glass', v, f, outline=False)
    for s in np.arange(s0, s1 + 0.1, length/4):
        for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
            rod('white', at(s, x0, z0), at(s, x1, z1), 0.35, 6)
        for t in (-6.6, 6.6):
            rod('white', at(s, t, 1.5), at(s, t, 7.8), 0.4, 6)
wing(-28, -7)
wing(7, 28)
body = rect(*at(0, 0, 0)[:2], 18, 16, A)
prism('stone', body, 0, 1.5)
prism('glass', body, 1.5, 11)
prism('white', rect(*at(0, 0, 0)[:2], 19, 17, A), 11, 12.2)
for edge in edges(body):
    for k in range(int(edge[3] // 3.2) + 1):
        pane('white', edge, 0.4 + k*(edge[3] - 0.8)/int(edge[3] // 3.2), 1.5, 0.6, 9.5, depth=0.4)
dome('glass', *C, 12.2, 8, 7.5, 24, 8)
for t in np.linspace(0, 2*np.pi, 8, endpoint=False):
    pts = [(C[0] + 8.3*np.cos(a)*(1 + 0.13*np.sin(2.2*a))*np.cos(t), C[1] + 8.3*np.cos(a)*(1 + 0.13*np.sin(2.2*a))*np.sin(t), 12.2 + 8.6*np.sin(a)) for a in np.linspace(0, 1.4, 6)]
    for p, q in zip(pts, pts[1:]):
        rod('white', p, q, 0.35, 6)
cyl('white', *C, 20.5, 1.8, 2.2, 8)
dome('greend', *C, 22.7, 2.1, 1.8, 12, 5)
cyl('glass', 26, -40, 0, 14, 0.8, 32)
for x, y in [(21,-37),(30,-44),(27,-34)]:
    cyl('green', x, y, 0.8, 2.2, 0.3, 10)
    ball('white', x, y, 1.6, 0.9)
for i, (x, y) in enumerate([(12,6),(12,24),(-36,-12),(8,-12)]):
    cyl('grass', x, y, 0, 6, 0.8, 20)
    for k, (px, py) in enumerate(circle(x, y, 4, 7) + [(x, y)]):
        ball(['red','yellow','white','trim'][(i + k) % 4], px, py, 2, 1.3)
for x, y, s in [(-50,60,1.4),(-34,44,1.1),(20,55,1.3),(45,30,1.5),(60,-5,1.2),(75,-60,1.1),(40,-75,1.4),(-5,-70,1.2),(-35,-55,1.5),(-45,-30,1.0),(5,-105,1.3),(55,-35,1.0),(-70,95,1.2),(20,95,1.4),(-20,80,1.0),(75,-30,1.3)]:
    tree(x, y, s)
export(sys.argv[1])
