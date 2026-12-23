"""A splav, the Belgrade river raft bar, with umbrellas and a string of lights."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.25
for x in (-13, 0, 13):
    for y in (-6, 6):
        rod('slate', (x - 6, y, 0.8), (x + 6, y, 0.8), 1.6, 10, outline=True)
box('door', 0, 0, 1.6, 40, 18, 1.2)
box('wall', -8, 1, 2.8, 18, 11, 6)
for edge in edges(rect(-8, 1, 18, 11)):
    n = int(edge[3] // 4.5)
    for k in range(n):
        pane('slated', edge, (k + 0.5)*edge[3]/n, 4, 2.6, 3.4, depth=0.3, arched=True)
loft('red', rect(-8, 1, 21, 14), rect(-8, 1, 8, 2), 8.8, 13)
for x, y, c in [(7,4,'yellow'),(14,-3,'red'),(5,-4,'blue')]:
    rod('white', (x, y, 2.8), (x, y, 7.5), 0.3)
    loft(c, circle(x, y, 4, 8), circle(x, y, 0.2, 8), 7, 9.4)
    cyl('white', x, y, 4.4, 1.6, 0.3, 10)
for x in (-19, 19):
    rod('dark', (x, -8.5, 2.8), (x, -8.5, 11), 0.35)
for i, x in enumerate(np.linspace(-17, 17, 12)):
    ball(['gold','red','white','blue'][i % 4], x, -8.5, 10.6 - 1.6*np.sin((x + 19)/38*np.pi), 0.6)
for x in np.arange(-19, 20, 4.75):
    rod('white', (x, -8.8, 2.8), (x, -8.8, 4.6), 0.2)
rod('white', (-19, -8.8, 4.6), (19, -8.8, 4.6), 0.25)
export(sys.argv[1])
