"""Belgrade Arena. Outline from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.5
RIM = [(-80,-4),(-72,-24),(9,-72),(23,-74),(44,-65),(79,-8),(80,1),(76,15),(65,25),(-5,70),(-20,74),(-35,71),(-44,65),(-77,12)]
prism('stone', shrink(RIM, 1.06), 0, 3)
prism('glass', RIM, 3, 20)
for edge in edges(RIM):
    n = max(int(edge[3] // 8), 1)
    for k in range(n):
        pane('white', edge, (k + 0.5)*edge[3]/n, 3, 1.2, 17, depth=1.2)
prism('slate', shrink(RIM, 1.05), 20, 25)
prism('red', shrink(RIM, 1.06), 21.8, 23.2)
loft('white', shrink(RIM, 1.02), shrink(RIM, 0.8), 25, 32, caps=False)
loft('white', shrink(RIM, 0.8), shrink(RIM, 0.4), 32, 36)
for k in (-18, 0, 18):
    prism('glass', rect(k*0.86, -k*0.5, 7, 50, 59), 36, 37.5)
for edge in edges(shrink(RIM, 1.01)):
    pane('door', edge, edge[3]/2, 0, min(edge[3]*0.3, 9), 8, depth=1.2)
export(sys.argv[1])
