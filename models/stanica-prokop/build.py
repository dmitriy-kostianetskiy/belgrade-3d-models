"""Beograd Centar (Prokop): deck, platforms with canopies, station hall and trains. Outlines from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.5
DECK = ccw([(183,-117),(221,-53),(180,-19),(70,55),(-58,107),(-137,124),(-188,125),(-217,29),(-96,-3),(-15,-31),(44,-64),(167,-142)])
HALL = ccw([(71,36),(89,25),(49,-45),(40,-40),(33,-31),(40,-19),(49,-24),(50,-2),(62,-4),(59,14),(71,12),(60,18)])
extrude('slate', DECK, 0, 2)
ANGLE = -22
D = np.array([np.cos(np.radians(ANGLE)), np.sin(np.radians(ANGLE))])
N = np.array([-D[1], D[0]])
at = lambda s, t: np.array([-20, 35]) + D*s + N*t
for t in (-32, -12, 8, 28):
    for side in (-2.5, 2.5):
        rod('dark', (*at(-150, t + side), 2.5), (*at(170, t + side), 2.5), 0.7)
for t in (-22, 18):
    prism('stone', rect(*at(10, t), 250, 8, ANGLE), 2, 4)
    for s in range(-100, 121, 40):
        rod('white', (*at(s, t), 4), (*at(s, t), 12), 1.0)
    prism('white', rect(*at(10, t), 240, 12, ANGLE), 12, 13.5)
    prism('red', rect(*at(10, t), 240, 2.5, ANGLE), 13.5, 14.3)
for t, s, body in [(-12, -30, 'red'), (28, 60, 'blue')]:
    for k in range(4):
        c = at(s + k*29, t)
        prism(body, rect(*c, 27, 10, ANGLE), 3.5, 14)
        prism('glass', rect(*c, 23, 10.6, ANGLE), 8.5, 11.5)
        prism('white', rect(*c, 27, 8, ANGLE), 14, 15.5)
extrude('glass', HALL, 2, 18)
for edge in edges(HALL, 4):
    n = max(int(edge[3] // 6), 1)
    for k in range(n + 1):
        pane('white', edge, min(max(k*edge[3]/n, 0.4), edge[3] - 0.4), 2, 0.8, 16, depth=0.5)
extrude('white', HALL, 18, 20)
export(sys.argv[1])
