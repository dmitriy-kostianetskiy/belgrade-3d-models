"""The old Main Railway Station on Savski trg, with a steam engine. Outline from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.35
HOUSE = ccw([(-42,-62),(-26,-74),(-15,-56),(-20,-53),(-5,-27),(2,-31),(16,-12),(14,-11),(18,-3),(11,1),(28,30),(33,28),(42,44),(23,52),(26,56),(-6,74),(-13,62),(19,44)])
extrude('stone', HOUSE, 0, 3)
extrude('yellow', HOUSE, 3, 13)
for z in (3, 12.2):
    for edge in edges(HOUSE, 3):
        pane('white', edge, edge[3]/2, z, edge[3] + 0.4, 0.9, depth=0.5)
for edge in edges(HOUSE, 4):
    n = max(int(edge[3] // 5), 1)
    for k in range(n):
        s = (k + 0.5)*edge[3]/n
        pane('white', edge, s, 3.8, 3.2, 6.4, depth=0.3, arched=True)
        pane('slated', edge, s, 4.2, 2.2, 5.6, depth=0.5, arched=True)
extrude('slate', HOUSE, 13, 15)
# central hall with the clock, facing the square to the north-east
hall = rect(10, 0, 18, 22, 28)
prism('yellow', hall, 0, 19)
prism('white', rect(10, 0, 20, 24, 28), 19, 20.2)
loft('slate', hall, rect(10, 0, 4, 10, 28), 20.2, 27)
front = list(edges(hall))[1]
for s in (5, 11, 17):
    pane('door', front, s, 0, 4, 10, depth=0.6, arched=True)
pane('white', front, 11, 12.5, 5.6, 5.6, depth=0.7, arched=True)
pane('ink', front, 11, 14.2, 0.5, 2.6, depth=1.0)
pane('ink', front, 11.9, 14.2, 2.2, 0.5, depth=1.0)

# steam engine on the platform side
D = np.array([np.cos(np.radians(-62)), np.sin(np.radians(-62))])
N = np.array([-D[1], D[0]])
at = lambda s, z, side=0.0: (*(np.array([-34, 12]) + D*s + N*side), z)
for side in (-2.6, 2.6):
    rod('dark', at(-30, 0.4, side), at(40, 0.4, side), 0.4)
rod('dark', at(2, 6, 0), at(20, 6, 0), 3.8, 16, outline=True)
rod('red', at(20, 6), at(21.5, 6), 4.1, 16)
rod('dark', at(16, 8), at(16, 15), 1.3, r1=2.0)
prism('red', rect(*at(-3, 0)[:2], 10, 8, -62), 3, 12)
prism('dark', rect(*at(-3, 0)[:2], 11.5, 9, -62), 12, 13.2)
for s in (-18.5, -30):
    prism('blue', rect(*at(s, 0)[:2], 10, 7, -62), 3, 9)
    prism('white', rect(*at(s, 0)[:2], 10.6, 7.6, -62), 9, 10)
for s in (-33, -27, -21.5, -15.5, -6, 0, 6, 11, 16):
    for side in (-3.4, 3.4):
        rod('dark', at(s, 2.4, side), at(s, 2.4, side + (0.9 if side < 0 else -0.9)), 2.3, 14)
for k in range(3):
    ball('white', *at(15 - 5*k, 18 + 3*k), 2.2 + 0.7*k)
export(sys.argv[1])
