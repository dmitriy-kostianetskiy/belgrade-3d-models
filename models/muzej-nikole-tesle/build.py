"""Nikola Tesla Museum: the villa with an oversized Tesla coil throwing sparks."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.3
body = rect(0, 0, 26, 15)
prism('stone', body, 0, 2.5)
prism('yellow', body, 2.5, 14)
for edge in edges(body):
    n = max(int(edge[3] // 5.2), 1)
    for k in range(n):
        s = (k + 0.5)*edge[3]/n
        pane('white', edge, s, 3.4, 3.2, 4.8, depth=0.3, arched=True)
        pane('slated', edge, s, 3.8, 2.2, 4.0, depth=0.5, arched=True)
        pane('slated', edge, s, 9.4, 2.0, 3.0, depth=0.4)
for z in (8.4, 13.4):
    prism('white', rect(0, 0, 27.2, 16.2), z, z + 0.8)
loft('red', rect(0, 0, 28, 17), rect(0, 0, 16, 2), 14.2, 20)
box('wall', 0, -8.2, 0, 9, 2, 10)
box('door', 0, -9.3, 0, 3.6, 0.6, 6)
box('white', 0, -9, 10, 10.4, 3, 1)

# Tesla coil
X, Y = 0, -26
cyl('slate', X, Y, 0, 6, 2, 16)
cyl('stone', X, Y, 2, 2.4, 2, 16)
cyl('door', X, Y, 4, 2, 18, 16)
for z in np.arange(5, 22, 1.5):
    cyl('gold', X, Y, z, 2.3, 0.6, 16)
ring = circle(X, Y, 6, 16)
for a, b in zip(ring, ring[1:] + ring[:1]):
    rod('white', (*a, 24), (*b, 24), 1.9, 10)
ball('white', X, Y, 24, 3.2)
rng = np.random.default_rng(3)
for t in np.linspace(0, 2*np.pi, 6, endpoint=False) + 0.3:
    u = np.array([np.cos(t), np.sin(t), 0])
    p = np.array([X, Y, 24.0]) + u*7.5
    for k in range(4):
        q = p + u*2.8 + (0, 0, (3.0 if k % 2 else -1.6) + rng.uniform(-0.6, 0.6))
        rod('glass', p, q, 0.65 - 0.12*k, 6, r1=0.55 - 0.12*k)
        p = q
for x, y in [(-18,-10),(18,-10),(-19,8)]:
    tree(x, y, 0.9)
export(sys.argv[1], heading=-45)
