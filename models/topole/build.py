"""A row of tall poplars, placed many times by its CSV."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.25
for i, s in enumerate([1.0, 1.25, 1.1, 1.35, 0.95, 1.15]):
    x, y = (i - 2.5)*9, 3*(i % 2)
    rod('trunk', (x, y, 0), (x, y, 6*s), 1.0*s)
    ball('leaf' if i % 3 else 'green', x, y, 16*s, 3.4*s, rz=12*s)
export(sys.argv[1])
