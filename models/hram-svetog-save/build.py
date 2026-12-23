"""Cartoon Church of Saint Sava. Metres, x = east, y = north, z = up; exported as Y-up GLB."""
import sys
import numpy as np, trimesh
from trimesh.visual.material import PBRMaterial

COLORS = {'wall':'#fff0cf','trim':'#f6a65f','green':'#4cc49d','greend':'#2f9c7c',
          'gold':'#ffb81f','glass':'#62bde8','door':'#c2603f','stone':'#fbd9a6',
          'ink':'#6d3f55','grass':'#c98f66','leaf':'#86c255','trunk':'#8d4f3d'}
parts = {k: [] for k in COLORS}

INK = 0.44

def add(color, v, f, outline=True):
    mesh = trimesh.Trimesh(np.array(v, float), np.array(f), process=False)
    parts[color].append(mesh)
    if not outline or color in ('greend', 'gold'):
        return
    m = mesh.copy()
    m.merge_vertices()
    sharp = m.face_adjacency_edges[m.face_adjacency_angles > np.radians(40)]
    edges, count = np.unique(m.edges_sorted, axis=0, return_counts=True)
    for a, b in np.vstack([sharp, edges[count == 1]]):
        p, q = m.vertices[a], m.vertices[b]
        d = q - p
        length = np.linalg.norm(d)
        if length < 0.05:
            continue
        d /= length
        s1 = np.cross(d, (0, 0, 1) if abs(d[2]) < 0.9 else (1, 0, 0))
        s1 /= np.linalg.norm(s1)
        s2 = np.cross(d, s1)
        ring = [INK*(np.cos(t)*s1 + np.sin(t)*s2) for t in (0, 2.094, 4.189)]
        bar = [p - d*INK*0.6 + r for r in ring] + [q + d*INK*0.6 + r for r in ring]
        parts['ink'].append(trimesh.Trimesh(bar, [(0,1,4),(0,4,3),(1,2,5),(1,5,4),(2,0,3),(2,3,5)], process=False))

def prism(color, poly, z0, z1):
    """Extrudes a convex CCW polygon."""
    n = len(poly)
    v = [(x, y, z0) for x, y in poly] + [(x, y, z1) for x, y in poly]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j), (i, n + j, n + i)]
    for i in range(1, n - 1):
        f += [(n, n + i, n + i + 1), (0, i + 1, i)]
    add(color, v, f)

def box(color, x, y, z0, w, d, h):
    prism(color, [(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)], z0, z0+h)

def circle(x, y, r, n, a0=0.0, a1=2*np.pi, end=False):
    a = np.linspace(a0, a1, n + 1 if end else n, endpoint=end)
    return [(x + r*np.cos(t), y + r*np.sin(t)) for t in a]

def cyl(color, x, y, z0, r, h, n=32):
    prism(color, circle(x, y, r, n), z0, z0+h)

def dome(color, x, y, z0, r, h, n=32, rings=8, a0=0.0, a1=2*np.pi):
    """Dome surface; a0..a1 limits it to a sector (half dome over an apse)."""
    full = abs(a1 - a0 - 2*np.pi) < 1e-6
    cols = n if full else n + 1
    v = []
    for i in range(rings + 1):
        t = i / rings * np.pi / 2
        belly = 1 + 0.13*np.sin(2.2*t) if t < 1.42 else 1
        v += [(px, py, z0 + h*1.15*np.sin(t)) for px, py in circle(x, y, max(r*np.cos(t)*belly, 0.01), n, a0, a1, not full)]
    f = []
    for i in range(rings):
        for j in range(n):
            a, b = i*cols + j, i*cols + (j+1) % cols
            f += [(a, b, b+cols), (a, b+cols, a+cols)]
    add(color, v, f)

def cross(x, y, z, h):
    h *= 1.15
    t = h * 0.19
    dome('gold', x, y, z, h*0.2, h*0.2, 12, 4)
    box('gold', x, y, z, t, t, h)
    box('gold', x, y, z + h*0.62, t, h*0.55, t)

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
def rounded_square(half, r):
    pts = []
    for k, (sx, sy) in enumerate([(1, 1), (-1, 1), (-1, -1), (1, -1)]):
        pts += circle(sx*(half-r), sy*(half-r), r, 8, k*np.pi/2, (k+1)*np.pi/2, True)
    return pts

prism('grass', rounded_square(52, 16), 0, 0.9)
prism('stone', rounded_square(49.5, 15), 0.9, 2.4)
for sx in (-1, 1):
    for sy in (-1, 1):
        for x, y, r in [(42*sx, 42*sy, 4.6), (43*sx, 31*sy, 3.2), (31*sx, 43*sy, 3.2)]:
            cyl('trunk', x, y, 2.4, 0.9, r, 8)
            ball = trimesh.creation.icosphere(subdivisions=2, radius=r)
            ball.apply_translation((x, y, 2.4 + r*1.7))
            add('leaf', ball.vertices, ball.faces, outline=False)
base = 2.4
box('wall', 0, 0, base, 46, 46, 28)
box('trim', 0, 0, base+28, 48, 48, 1.4)

for angle in np.arange(4) * np.pi / 2:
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

# corner bell towers
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = 27*sx, 27*sy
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
        cyl('wall', 16*sx, 16*sy, base+29, 6, 7, 16)
        cyl('trim', 16*sx, 16*sy, base+36, 6.6, 0.8, 16)
        dome('green', 16*sx, 16*sy, base+36.8, 6.2, 6, 24, 7)
        cross(16*sx, 16*sy, base+42.4, 4)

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

HEADING = np.radians(-37.2)          # the church's axis, clockwise from east
FOOTPRINT = 0.89                     # the real building is about 80 m square
LIGHT = np.array([-0.45, 0.35, 0.82]); LIGHT /= np.linalg.norm(LIGHT)  # north-west, like the map's shadows
SHADOW = np.array([150, 90, 105])    # shade towards plum rather than grey
TONES = [0.0, 0.14, 0.29]

place = trimesh.transformations.rotation_matrix(HEADING, (0, 0, 1)) @ np.diag([FOOTPRINT, FOOTPRINT, 1, 1])
to_y_up = trimesh.transformations.rotation_matrix(-np.pi/2, (1, 0, 0))
scene = trimesh.Scene()
for name, meshes in parts.items():
    if not meshes:
        continue
    m = trimesh.util.concatenate(meshes)
    m.apply_transform(place)
    lit = m.face_normals @ LIGHT
    tone = np.zeros(len(m.faces), int) if name == 'ink' else np.where(lit > 0.55, 0, np.where(lit > 0.05, 1, 2))
    rgb = np.array([int(COLORS[name][i:i+2], 16) for i in (1, 3, 5)])
    for level, mix in enumerate(TONES):
        faces = np.flatnonzero(tone == level)
        if not len(faces):
            continue
        piece = m.submesh([faces], append=True)
        piece.unmerge_vertices()
        piece.apply_transform(to_y_up)
        colour = [*np.round(rgb*(1-mix) + rgb*SHADOW/255*mix).astype(int), 255]
        key = f'{name}-{level}'
        piece.visual = trimesh.visual.TextureVisuals(material=PBRMaterial(name=key, baseColorFactor=colour,
            metallicFactor=0.0, roughnessFactor=1.0, doubleSided=True))
        scene.add_geometry(piece, geom_name=key)

def unlit(tree):
    tree['extensionsUsed'] = ['KHR_materials_unlit']
    for material in tree['materials']:
        # glTF colour factors are linear; the colours above are the sRGB ones seen on screen
        pbr = material['pbrMetallicRoughness']
        pbr['baseColorFactor'] = [round(c ** 2.2, 5) for c in pbr['baseColorFactor'][:3]] + [1.0]
        material['extensions'] = {'KHR_materials_unlit': {}}

with open(sys.argv[1], 'wb') as fh:
    fh.write(trimesh.exchange.gltf.export_glb(scene, tree_postprocessor=unlit))
print('triangles', sum(len(g.faces) for g in scene.geometry.values()), 'size m', scene.extents.round(1))
