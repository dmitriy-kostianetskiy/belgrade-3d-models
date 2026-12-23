"""Cartoon Church of Saint Sava."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from toon import *  # noqa: E402,F403

def placed(angle, u, v):
    """Local (u = outwards from the centre, v = sideways) to world, for one of the four sides."""
    c, s = np.cos(angle), np.sin(angle)
    return (u*c - v*s, u*s + v*c)

def arch_slab(color, angle, u0, u1, v, z0, w, h):
    """A round-headed slab (window, door, gable) on a facade, from u0 to u1 outwards."""
    r = w / 2
    pts = [(v - r, z0), (v + r, z0)]
    pts += [(v + r*np.cos(t), z0 + h - r + r*np.sin(t)) for t in np.linspace(0, np.pi, 13)]
    n = len(pts)
    verts = [(*placed(angle, u0, pv), pz) for pv, pz in pts] + [(*placed(angle, u1, pv), pz) for pv, pz in pts]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j), (i, n + j, n + i)]
    for i in range(1, n - 1):
        f += [(n, n + i, n + i + 1), (0, i + 1, i)]
    add(color, verts, f)

# plinth and steps
for a in np.radians([38, 52, 128, 142, 218, 232, 308, 322]):
    x, y = 48*np.cos(a), 44*np.sin(a)
    cyl('trunk', x, y, 0, 0.9, 4, 8)
    ball = trimesh.creation.icosphere(subdivisions=2, radius=3.6)
    ball.apply_translation((x, y, 6))
    add('leaf', ball.vertices, ball.faces, outline=False)
base = 0.0
box('wall', 0, 0, base, 46, 46, 28)
box('trim', 0, 0, base+28, 48, 48, 1.4)

NORTH_SOUTH = 0.85   # the real footprint is about 91 m east to west and 77 m north to south
for angle in np.arange(4) * np.pi / 2:
    built = {name: len(meshes) for name, meshes in parts.items()}
    def q(u0, u1, v0, v1): return [placed(angle, u, v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
    # arm of the cross and its great arched gable under a copper barrel vault
    prism('wall', q(22, 33, -16, 16), base, base+24)
    prism('trim', q(22, 33.6, -16.6, 16.6), base+23.2, base+24.4)
    arch_slab('green', angle, 20, 33.8, 0, base+24.4, 32, 16)
    arch_slab('wall', angle, 33.4, 34.2, 0, base+24.4, 29, 14.5)
    for dv, wh in [(-7, 7), (0, 10), (7, 7)]:
        arch_slab('glass', angle, 34.0, 34.5, dv, base+26, 4.6, wh)
    # apse with a half dome
    ax, ay = placed(angle, 33, 0)
    half = circle(ax, ay, 11.5, 20, angle - np.pi/2, angle + np.pi/2, True)
    prism('wall', half, base, base+16)
    prism('trim', circle(ax, ay, 12.1, 20, angle - np.pi/2, angle + np.pi/2, True), base+15.2, base+16.6)
    dome('green', ax, ay, base+16.6, 11.5, 7.5, 20, 6, angle - np.pi/2, angle + np.pi/2)
    for t in np.radians([-60, -30, 30, 60]):
        c = placed(angle, 33, 0)
        for r0, r1 in [(11.2, 11.7)]:
            n_, s_ = np.array([np.cos(angle+t), np.sin(angle+t)]), np.array([-np.sin(angle+t), np.cos(angle+t)])
            prism('glass', [tuple(np.array(c)+n_*r+s_*v) for r, v in ((r0,-1.1),(r1,-1.1),(r1,1.1),(r0,1.1))], base+6, base+12)
    # portal (none on the east side, where the altar is)
    if angle == 0:
        pass
    else:
        arch_slab('trim', angle, 44, 45.2, 0, base, 10, 13)
        arch_slab('door', angle, 45.0, 45.5, 0, base, 7, 11)
    # windows beside the arm
    for v in (-20, -13, 13, 20):
        u = 23 if abs(v) > 16 else 33
        for z in (6, 16):
            arch_slab('glass', angle, u-0.2, u+0.25, v, base+z, 3.6, 7)

    if abs(np.sin(angle)) > 0.5:
        for name, meshes in parts.items():
            for mesh in meshes[built[name]:]:
                mesh.vertices = mesh.vertices * (1, NORTH_SOUTH, 1)

# corner bell towers
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = 22*sx, 19*sy
        box('wall', x, y, base, 12, 12, 32)
        for z in (15, 30.8):
            box('trim', x, y, base+z, 13.2, 13.2, 1.2)
        for angle in np.arange(4) * np.pi / 2:
            n_, s_ = np.array([np.cos(angle), np.sin(angle)]), np.array([-np.sin(angle), np.cos(angle)])
            for z, h, w in [(5, 7, 4.2), (19, 10, 5)]:
                for off, wdt in [(0, w)]:
                    u0 = 6.0
                    pts = [tuple(np.array((x, y)) + n_*u + s_*v) for u, v in ((u0,-wdt/2),(u0+0.25,-wdt/2),(u0+0.25,wdt/2),(u0,wdt/2))]
                    prism('glass', pts, base+z, base+z+h)
        cyl('wall', x, y, base+32, 5.2, 8, 8)
        for a in np.arange(8) * np.pi/4 + np.pi/8:
            box('glass', x + 4.85*np.cos(a), y + 4.85*np.sin(a), base+33.5, 1.3, 1.3, 4.5)
        cyl('trim', x, y, base+40, 5.9, 1, 16)
        dome('green', x, y, base+41, 5.6, 6.5, 24, 7)
        cross(x, y, base+47, 6)
        # small dome between tower and main drum
        cyl('wall', 14*sx, 12.5*sy, base+29, 6, 7, 16)
        cyl('trim', 14*sx, 12.5*sy, base+36, 6.6, 0.8, 16)
        dome('green', 14*sx, 12.5*sy, base+36.8, 6.2, 6, 24, 7)
        cross(14*sx, 12.5*sy, base+42.4, 4)

# main drum, dome, lantern, cross
cyl('wall', 0, 0, base+29, 18.5, 17, 48)
cyl('trim', 0, 0, base+32, 19.3, 1, 48)
for i in range(14):
    a = i * 2*np.pi/14
    arch_slab('glass', a, 18.2, 18.8, 0, base+34.5, 4.2, 9)
    arch_slab('trim', a + np.pi/14, 18.2, 19.4, 0, base+33, 0.9, 12)
cyl('trim', 0, 0, base+46, 20, 1.6, 48)
dome('green', 0, 0, base+47.6, 18.6, 18, 48, 12)
for i in range(16):  # ribs
    a = i * 2*np.pi/16
    for t0, t1 in zip(np.linspace(0, 1.35, 10)[:-1], np.linspace(0, 1.35, 10)[1:]):
        p = lambda t, da: ((R:=18.9*np.cos(t)*(1+0.13*np.sin(2.2*t)))*np.cos(a+da), R*np.sin(a+da), base+47.6+18*1.15*np.sin(t)+0.2)
        add('greend', [p(t0,-.012), p(t0,.012), p(t1,.012), p(t1,-.012)], [(0,1,2),(0,2,3)])
cyl('wall', 0, 0, base+64.8, 4, 4, 16)
dome('green', 0, 0, base+68.8, 4.4, 3.2, 24, 6)
cross(0, 0, base+71.5, 8.6)

export(sys.argv[1], heading=9.4)  # the walls in OpenStreetMap, counter-clockwise from east
