"""A grove of round lime trees, placed many times by its CSV."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.25
for x, y, s in [(0,0,1.7),(-18,9,1.3),(15,14,1.4),(19,-9,1.2),(-6,-19,1.5),(-24,-10,1.0),(3,25,1.1)]:
    tree(x, y, s)
export(sys.argv[1])
