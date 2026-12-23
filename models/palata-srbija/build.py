"""Cartoon Palace of Serbia (SIV). Outline from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.7
OUTLINE = [(-195,29),(-149,-24),(-122,-2),(-99,20),(-86,7),(-78,1),(-54,-17),(-67,-36),(-70,-42),(-33,-65),(5,-89),(9,-82),
    (20,-64),(42,-76),(76,-92),(66,-124),(58,-151),(123,-173),(133,-141),(87,-111),(98,-73),(100,-73),(103,-65),(114,-69),
    (115,-82),(126,-83),(127,-71),(132,-61),(137,-54),(143,-48),(136,-41),(126,-47),(116,-41),(117,-36),(151,12),(138,20),
    (101,-31),(92,-44),(82,-40),(84,-34),(30,-6),(23,-2),(31,12),(51,4),(54,12),(0,47),(-6,41),(0,34),(10,25),(1,12),
    (-21,26),(-60,57),(-68,59),(-58,79),(-30,129),(-44,137),(-73,86),(-83,85),(-81,98),(-91,100),(-96,87),(-104,76),
    (-115,70),(-110,60),(-98,65),(-93,60),(-98,55),(-97,53),(-127,26),(-170,53)]
HALL = [(-46,-26),(-30,-58),(6,-80),(20,-56),(72,-38),(24,-10),(-8,8),(-26,-8)]

def block(poly, height, shortest=9):
    extrude('slate', poly, 0, 4)
    extrude('white', poly, 4, height)
    for z in range(6, int(height) - 3, 5):
        for edge in edges(poly, shortest=shortest):
            pane('glass', edge, edge[3]/2, z, edge[3] - 2.4, 2.8, depth=0.5)
    extrude('stone', poly, height, height + 1.5)

block(OUTLINE, 19)
block(HALL, 31, shortest=12)
extrude('white', [(-18,-40),(2,-52),(30,-34),(8,-20)], 32.5, 38)
extrude('slate', [(-18,-40),(2,-52),(30,-34),(8,-20)], 38, 39)
for x, y, colour in [(-32,30,'red'),(-25,34,'blue'),(-18,38,'white')]:  # flags in front of the entrance
    cyl('slate', x, y, 0, 0.6, 24, 6)
    box(colour, x + 3.2, y, 18, 6, 0.6, 5)

export(sys.argv[1])
