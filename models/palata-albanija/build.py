"""Cartoon Palata Albanija, 53 m, the first tall building of Belgrade. Outline from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.34
BASE = [(-21.7,19.8),(-17,22.5),(-15.8,20.4),(-13.5,21.8),(-1.1,0.4),(5.1,1.1),(6.9,7.3),(16.8,4.5),(15.4,-0.5),
        (14.1,-5.1),(11.9,-13),(10.3,-14.4),(8.1,-15.2),(5.4,-15.4),(2.9,-15.4),(0.3,-15.2),(-1.7,-14.6),(-4.9,-9)]
TOWER = [(-4.9,-9),(-1.7,-14.6),(0.3,-15.2),(2.9,-15.4),(5.4,-15.4),(8.1,-15.2),(10.3,-14.4),(11.9,-13),(14.1,-5.1),
         (16.8,4.5),(6.9,7.3),(5.1,1.1),(-1.1,0.4)]

def floors(poly, z0, count, step):
    for k in range(count):
        for edge in edges(poly, shortest=1.8):
            length = edge[3]
            n = max(int(length // 3.2), 1)
            for i in range(n):
                pane('slated', edge, (i + 0.5)*length/n, z0 + k*step, min(length/n*0.68, 2.1), 2.2, depth=0.3)

extrude('slate', BASE, 0, 5.5)
extrude('white', BASE, 5.5, 6.3)
extrude('wall', BASE, 6.3, 24)
floors(BASE, 7.6, 5, 3.3)
extrude('trim', BASE, 24, 25)
extrude('wall', TOWER, 25, 50)
floors(TOWER, 26.4, 7, 3.3)
extrude('white', TOWER, 50, 51)
crown = [(x*0.8 + 1.0, y*0.8 - 1.0) for x, y in TOWER]
extrude('stone', crown, 51, 54)
extrude('trim', crown, 54, 55)
cyl('slate', 5, -5, 55, 0.3, 7, 6)

export(sys.argv[1])
