"""Weeping willows, placed many times by its CSV."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.25
for x, y, s in [(0,0,1.4),(-20,7,1.0),(17,-8,1.15),(6,19,0.9)]:
    rod('trunk', (x, y, 0), (x + 1.5*s, y, 8*s), 1.8*s, r1=1.0*s)
    ball('leaf', x + 1.5*s, y, 11*s, 6.5*s, rz=4.5*s)
    for k, t in enumerate(np.linspace(0, 2*np.pi, 13, endpoint=False)):
        u = np.array([np.cos(t), np.sin(t)])
        top = (x + 1.5*s + u[0]*4*s, y + u[1]*4*s, 13*s)
        mid = (x + 1.5*s + u[0]*7.4*s, y + u[1]*7.4*s, 11*s)
        end = (x + 1.5*s + u[0]*8*s, y + u[1]*8*s, (3.5 + k % 3)*s)
        rod('green' if k % 3 == 0 else 'leaf', top, mid, 1.3*s, 6, r1=1.2*s)
        rod('green' if k % 3 == 0 else 'leaf', mid, end, 1.2*s, 6, r1=0.3*s)
export(sys.argv[1])
