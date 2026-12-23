"""Cartoon Eastern City Gate: the three towers of Rudo. Positions from OpenStreetMap, metres from their middle."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from toon import *  # noqa: E402,F403

WIDTH = 19.0
# (outer end, inner end) of each slab's middle line
TOWERS = [((-84.8, -2.4), (-28.0, -1.1)), ((45.9, -71.6), (17.1, -23.3)), ((39.4, 75.9), (13.9, 25.6))]
# (from, to) as parts of the length, and the height: the roofs climb in steps towards the middle of the three
STEPS = [(0.0, 0.2, 61), (0.2, 0.4, 70), (0.4, 0.62, 79), (0.62, 1.0, 88)]

for outer, inner in TOWERS:
    a, b = np.array(outer, float), np.array(inner, float)
    length = np.linalg.norm(b - a)
    d = (b - a) / length
    side = np.array([-d[1], d[0]])
    def rect(s0, s1, half):
        return [tuple(a + d*s + side*t) for s, t in ((s0*length, -half), (s1*length, -half), (s1*length, half), (s0*length, half))]
    for s0, s1, height in STEPS:
        outline = rect(s0, s1, WIDTH/2)
        extrude('slate', outline, 0, 5)
        extrude('wall', outline, 5, height)
        for z in range(9, height - 3, 6):
            for edge in edges(outline):
                pane('slate', edge, edge[3]/2, z, edge[3] - 2.6, 2.7)
        extrude('trim', outline, height, height + 1.6)
        extrude('red', rect(s0, s0 + 0.035, WIDTH/2 + 0.6), height - 4, height + 2.6)
    extrude('stone', rect(0.74, 0.92, 4.5), 89.6, 96)
    extrude('trim', rect(0.73, 0.93, 5), 96, 97.2)
    # the stair shaft that runs up the middle of both long sides
    extrude('stone', rect(0.47, 0.55, WIDTH/2 + 1.6), 0, 84)
    extrude('trim', rect(0.46, 0.56, WIDTH/2 + 2.2), 84, 85.6)

export(sys.argv[1])
