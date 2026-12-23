"""Cartoon Victor (Pobednik) on Kalemegdan. 14 m in life; drawn 2.5 times larger so that it shows on a city map."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import toon  # noqa: E402
from toon import *  # noqa: E402,F403

toon.INK = 0.085
SCALE = 2.5

def limb(color, p, q, r0, r1=None, n=8, outline=None):
    outline = color != 'bronze' if outline is None else outline   # ink would swallow the small figure
    """A tapered rod from p to q."""
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    s = np.cross(d, (0, 1, 0) if abs(d[1]) < 0.9 else (1, 0, 0)); s /= np.linalg.norm(s)
    t = np.cross(d, s)
    ring = [np.cos(a)*s + np.sin(a)*t for a in np.linspace(0, 2*np.pi, n, endpoint=False)]
    v = [p + c*r0 for c in ring] + [q + c*(r1 or r0) for c in ring]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j), (i, n + j, n + i)]
    for i in range(1, n - 1):
        f += [(n, n + i, n + i + 1), (0, i + 1, i)]
    add(color, v, f, outline=outline)

def ball(color, at, r, outline=False):
    m = trimesh.creation.icosphere(subdivisions=2, radius=r)
    m.apply_translation(at)
    add(color, m.vertices, m.faces, outline=outline)

# the steps, the pedestal and the fluted column
cyl('stone', 0, 0, 0, 3.6, 0.35, 32)
cyl('wall', 0, 0, 0.35, 3.0, 0.35, 32)
box('stone', 0, 0, 0.7, 2.7, 2.7, 0.35)
box('wall', 0, 0, 1.05, 2.3, 2.3, 2.0)
box('trim', 0, 0, 3.05, 2.6, 2.6, 0.3)
box('wall', 0, 0, 3.35, 1.9, 1.9, 0.35)
limb('wall', (0, 0, 3.7), (0, 0, 9.3), 0.68, 0.54, 24)
for a in np.linspace(0, 2*np.pi, 10, endpoint=False):
    limb('stone', (0.66*np.cos(a), 0.66*np.sin(a), 3.75), (0.53*np.cos(a), 0.53*np.sin(a), 9.25), 0.07, 0.06, 5)
cyl('trim', 0, 0, 3.7, 0.85, 0.25, 24)
limb('wall', (0, 0, 9.3), (0, 0, 9.75), 0.55, 0.85, 24)
box('trim', 0, 0, 9.75, 1.8, 1.8, 0.3)
cyl('wall', 0, 0, 10.05, 0.55, 0.3, 16)

# the Victor, facing -y: a falcon on the left hand, a lowered sword in the right
limb('bronze', (-0.34, -0.12, 10.35), (-0.18, 0, 11.6), 0.14, 0.22)
limb('bronze', (0.36, 0.14, 10.35), (0.18, 0, 11.6), 0.14, 0.22)
limb('bronze', (0, 0, 11.45), (0, 0, 11.85), 0.34, 0.27, 10)
limb('bronze', (0, 0, 11.8), (0, -0.03, 12.75), 0.27, 0.46, 10)
ball('bronze', (0, -0.03, 12.72), 0.4)
limb('bronze', (0, -0.03, 12.9), (0, -0.04, 13.15), 0.13)
ball('bronze', (0, -0.05, 13.4), 0.29)
limb('bronze', (0.42, -0.03, 12.75), (1.05, -0.25, 12.55), 0.14, 0.11)    # left arm held out
limb('bronze', (1.05, -0.25, 12.55), (1.45, -0.75, 12.85), 0.11, 0.09)
ball('bronze', (1.45, -0.75, 13.05), 0.2)                                  # the falcon
ball('bronze', (1.45, -0.86, 13.27), 0.11)
limb('bronze', (1.45, -0.7, 13.05), (1.45, -0.35, 12.85), 0.11, 0.03)
limb('bronze', (-0.42, -0.03, 12.75), (-0.75, -0.05, 12.0), 0.14, 0.11)   # right arm down
limb('bronze', (-0.75, -0.05, 12.0), (-0.9, -0.2, 11.35), 0.11, 0.09)
limb('gold', (-0.9, -0.2, 11.4), (-1.3, -0.5, 9.95), 0.085, 0.03)          # sword
limb('gold', (-1.12, -0.12, 11.27), (-0.7, -0.35, 11.4), 0.06)

for meshes in toon.parts.values():
    for m in meshes:
        m.apply_scale(SCALE)

export(sys.argv[1], heading=-100)  # looking west, over the Sava
