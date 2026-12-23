"""Cartoon Kula Beograd on the waterfront, 168 m: a glass tower that narrows at the waist and turns as it climbs."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.55
OSM = [(20.7,36.9),(26.5,33),(31.4,28.7),(32,23.8),(27.8,12.8),(20,-1.2),(14.2,-4.5),(10.2,-7.2),(9.9,-13),(4.9,-24.9),
       (-0.1,-32.9),(-6.1,-41.5),(-11.4,-43.4),(-16.5,-41.7),(-25.2,-36.9),(-35.8,-28.7),(-37.7,-23.6),(-32.6,-12.6),
       (-23.6,1.2),(-18.6,4.7),(-13.2,7),(-12.4,10.9),(-13.6,15.8),(-9.8,22.8),(-2,33.6),(4.8,41),(9.4,42.1),(15,39.9)]
middle = np.mean(OSM, axis=0)

def floor(z):
    k = np.interp(z, [0, 20, 75, 135, 168], [0.82, 0.8, 0.64, 0.76, 0.7])
    a = np.radians(np.interp(z, [0, 168], [0, 40]))
    r = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    return [tuple(r @ (np.array(p) - middle)*k) for p in OSM]

extrude('stone', floor(0), 0, 9)
z = 9.0
while z < 156:
    loft('glass', floor(z), floor(z + 6), z, z + 6, caps=False)
    loft('white', floor(z + 6), floor(z + 7), z + 6, z + 7, caps=False, outline=False)
    z += 7
extrude('white', floor(z), z - 0.2, z + 1)
loft('glass', floor(z), [(x*0.9, y*0.9) for x, y in floor(z + 10)], z + 1, z + 9, caps=False)
extrude('white', [(x*0.9, y*0.9) for x, y in floor(z + 10)], z + 8.8, z + 10)
cyl('white', 0, 0, z + 10, 0.8, 12, 8)

export(sys.argv[1])
