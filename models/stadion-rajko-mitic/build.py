"""Cartoon Rajko Mitić stadium, the Marakana, in red and white. Outline from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.75
OUTLINE = [(-106,30),(-105,15),(-101,-5),(-97,-23),(-91,-30),(-86,-47),(-86,-56),(-78,-73),(-71,-88),(-62,-102),(-54,-113),
    (-43,-125),(-32,-114),(-17,-125),(-4,-131),(10,-136),(24,-138),(38,-138),(53,-136),(67,-132),(80,-126),(92,-118),(102,-108),
    (111,-97),(119,-85),(126,-71),(131,-55),(133,-43),(133,-29),(129,-1),(123,24),(119,40),(112,57),(105,72),(97,88),(88,101),
    (77,112),(65,122),(54,129),(40,135),(26,139),(14,140),(3,140),(-11,139),(-22,136),(-33,132),(-44,126),(-54,119),(-64,110),
    (-72,100),(-79,89),(-87,65),(-101,67),(-106,54)]
centre = np.array((13.0, 0.0))
def ring(k):
    return [tuple(centre + (np.array(p) - centre)*k) for p in OUTLINE]

loft('stone', ring(1.0), ring(1.0), 0, 17, caps=False)
loft('slate', ring(1.005), ring(1.005), 0, 4, caps=False)
loft('red', ring(1.0), ring(1.0), 14, 17, caps=False)
steps = np.linspace(0.55, 0.96, 6)
for i in range(5):  # the stands, in red and white tiers
    loft('white' if i == 2 else 'red', ring(steps[i]), ring(steps[i + 1]), 2 + i*3, 5 + i*3, caps=False)
loft('white', ring(0.96), ring(1.0), 17, 17, caps=False)
loft('white', ring(0.55), ring(0.55), 0, 2, caps=False)
extrude('leaf', ring(0.55), 0, 1)

turn = np.radians(-8)
across, along = np.array((np.cos(turn), np.sin(turn))), np.array((-np.sin(turn), np.cos(turn)))
def line(u0, v0, u1, v1):
    pts = [tuple(centre + across*u + along*v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
    prism('white', pts, 1, 1.4)
for u in (-34, 34):
    line(u - 0.7, -52, u + 0.7, 52)
for v in (-52, 0, 52):
    line(-34, v - 0.7, 34, v + 0.7)
for v in (-36, 36):
    line(-20, v - 0.7, 20, v + 0.7)

for x, y in [(-84,-88), (110,-112), (106,104), (-78,106)]:  # floodlights
    x, y = centre + (np.array((x, y)) - centre)*1.08
    cyl('slate', x, y, 0, 2.2, 48, 8)
    face = (centre - (x, y)) / np.linalg.norm(centre - (x, y))
    side = np.array((-face[1], face[0]))
    pts = [tuple((x, y) + face*u + side*v) for u, v in ((0, -9), (3, -9), (3, 9), (0, 9))]
    prism('white', pts, 46, 56)

export(sys.argv[1])
