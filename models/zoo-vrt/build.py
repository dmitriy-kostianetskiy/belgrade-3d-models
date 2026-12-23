"""Beo zoo: gate, fence and oversized cartoon animals. Fence outline from OpenStreetMap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.3
FENCE = [(-151,-45),(-99,-103),(-116,-132),(146,-105),(145,-22),(-8,96),(-42,79),(-66,88),(-81,132),(-151,109),(-136,72),(-109,71),(-102,53),(-110,32),(-138,37),(-136,-19)]
for a, d, out, length in edges(FENCE):
    n = max(int(length // 9), 1)
    for k in range(n):
        p = a + d*k*length/n
        rod('door', (*p, 0), (*p, 5), 0.9)
    for z in (2, 4):
        rod('door', (*a, z), (*(a + d*length), z), 0.45)

def mark():
    return {k: len(v) for k, v in parts.items()}

def grow(start, k, x, y):
    """Enlarges everything added since `start` about the ground point x, y."""
    for name, meshes in parts.items():
        for m in meshes[start[name]:]:
            m.vertices = (m.vertices - (x, y, 0))*k + (x, y, 0)

# elephant
X, Y = -40, 4
start = mark()
ball('slate', X, Y, 15, 13, 9, 9)
for x, y in [(-7,-4.5),(-7,4.5),(7,-4.5),(7,4.5)]:
    rod('slate', (X + x, Y + y, 11), (X + x, Y + y, 0), 3.2, 10, outline=True)
ball('slate', X + 14, Y, 20, 7)
for s in (-1, 1):
    ball('slate', X + 11, Y + s*7.5, 20.5, 1.8, 5.5, 6.5)
    ball('white', X + 19.4, Y + s*3, 22, 1.3)
    ball('ink', X + 20.5, Y + s*3, 22, 0.7)
    rod('white', (X + 18, Y + s*3, 16.5), (X + 24, Y + s*4, 14), 0.9, r1=0.2)
p = (X + 20, Y, 18.5)
for q, r in [((X+24, Y, 13), 2.4), ((X+25, Y, 7), 1.9), ((X+28, Y, 5), 1.4), ((X+31, Y, 8), 1.0)]:
    rod('slate', p, q, r, r1=r*0.8); ball('slate', *q, r*0.82); p = q
rod('slate', (X - 12, Y, 17), (X - 17, Y, 9), 0.8, r1=0.4)

grow(start, 1.6, X, Y)

# giraffe
X, Y = 45, 24
start = mark()
ball('yellow', X, Y, 18, 8, 4.5, 5)
for x, y in [(-5,-2.5),(-5,2.5),(5,-2.5),(5,2.5)]:
    rod('yellow', (X + x, Y + y, 16), (X + x*1.1, Y + y, 0), 1.5, r1=1.1)
    ball('dark', X + x*1.1, Y + y, 0.8, 1.5, rz=1.1)
rod('yellow', (X + 5, Y, 20), (X + 12, Y, 38), 3.0, 10, r1=1.7)
ball('yellow', X + 14, Y, 40, 4.6, 2.8, 2.8)
for s in (-1, 1):
    rod('door', (X + 12.5, Y + s*1.3, 42), (X + 12, Y + s*1.6, 46), 0.5)
    ball('door', X + 12, Y + s*1.6, 46.3, 0.9)
    ball('ink', X + 15.5, Y + s*2.6, 40.8, 0.6)
    ball('yellow', X + 11, Y + s*3, 41.5, 0.8, 1.8, 1.2)
for x, y, z, r in [(-3,-4.1,20,1.8),(2,-4.3,17,2),(5,-3.4,21,1.3),(-6,-3.2,17,1.3),(7.5,-2.4,27,1.3),(9.5,-2,32,1.1),(-1,4.2,19,1.9),(4,4.0,18,1.6)]:
    ball('door', X + x, Y + y, z, r, 0.8, r)
rod('yellow', (X - 7, Y, 20), (X - 10, Y, 11), 0.5)
ball('door', X - 10, Y, 10.5, 1.1)

grow(start, 1.5, X, Y)

# flamingos on a pond
start = mark()
cyl('glass', -4, -44, 0, 17, 0.8, 32)
for x, y, s in [(-10,-42,1.0),(-1,-48,1.15),(5,-39,0.9)]:
    for dy in (-0.7, 0.7):
        rod('red', (x, y + dy*s, 0), (x, y + dy*s, 6*s), 0.3*s)
    ball('red', x, y, 7.5*s, 3*s, 1.8*s, 1.8*s)
    rod('red', (x + 2*s, y, 8*s), (x + 3.6*s, y, 13*s), 0.6*s)
    ball('red', x + 4*s, y, 13.3*s, 1.1*s)
    rod('dark', (x + 4.6*s, y, 13.2*s), (x + 6.2*s, y, 11.8*s), 0.5*s, r1=0.1)

grow(start, 1.5, -4, -44)

# lion
X, Y = 45, -42
start = mark()
ball('trim', X, Y, 7, 8, 4.5, 4.5)
for x, y in [(-5,-2.5),(-5,2.5),(4,-2.5),(4,2.5)]:
    rod('trim', (X + x, Y + y, 6), (X + x, Y + y, 0), 1.6)
ball('door', X + 8, Y, 11, 3.5, 6, 6)
ball('trim', X + 10, Y, 11, 4, 4, 4)
for s in (-1, 1):
    ball('ink', X + 13.6, Y + s*1.6, 12, 0.6)
    ball('trim', X + 9, Y + s*3.6, 16, 1.2)
ball('dark', X + 14, Y, 10.4, 0.8)
rod('trim', (X - 7, Y, 8), (X - 13, Y, 11), 0.6)
ball('door', X - 13.4, Y, 11.2, 1.5)

grow(start, 1.6, X, Y)

# entrance gate on the south-west side
for s in (-1, 1):
    box('stone', s*12, -86, 0, 6, 6, 17)
    dome('red', s*12, -86, 17, 4, 3.5, 16, 6)
box('wall', 0, -86, 14, 30, 3, 6)
for k, c in enumerate(['red','yellow','green','blue','red','yellow','green']):
    ball(c, -10.5 + 3.5*k, -87.8, 17, 1.4, 0.6, 1.8)
for x, y, s in [(-70,30,1.3),(-55,-50,1.1),(90,-5,1.2),(70,-60,1.0),(0,55,1.4),(-20,62,1.0),(-95,-20,1.2),(100,-50,1.1),(-110,100,1.1),(20,50,1.0)]:
    tree(x, y, s)
export(sys.argv[1])
