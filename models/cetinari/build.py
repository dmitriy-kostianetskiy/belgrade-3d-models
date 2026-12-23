"""A grove of conifers, placed many times by its CSV."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.25
for x, y, s in [(0,0,1.5),(-15,10,1.1),(14,12,1.2),(17,-10,1.0),(-8,-16,1.3),(-23,-6,0.9),(3,22,0.9),(28,4,0.8)]:
    rod('trunk', (x, y, 0), (x, y, 5*s), 1.2*s)
    for k, (z, r, h) in enumerate([(4, 6.5, 9), (9, 5.2, 8), (14, 3.8, 7)]):
        loft('greend' if k % 2 == 0 else 'green', circle(x, y, r*s, 9), circle(x, y, 0.15, 9), z*s, (z + h)*s, outline=False)
export(sys.argv[1])
