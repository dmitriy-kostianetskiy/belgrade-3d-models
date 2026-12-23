"""The shared cartoon style of the models. Metres, x = east, y = north, z = up; exported as Y-up GLB."""
import numpy as np, trimesh
from trimesh.visual.material import PBRMaterial

COLORS = {'wall':'#fff0cf','trim':'#f6a65f','green':'#4cc49d','greend':'#2f9c7c',
          'gold':'#ffb81f','glass':'#62bde8','door':'#c2603f','stone':'#fbd9a6',
          'ink':'#6d3f55','grass':'#c98f66','leaf':'#86c255','trunk':'#8d4f3d',
          'white':'#fffaf0','slate':'#66608f','slated':'#4d4870','bronze':'#7d8c78','red':'#e4604e','blue':'#5b78c9'}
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

def extrude(color, poly, z0, z1):
    """Extrudes any simple polygon, such as a building outline from OpenStreetMap."""
    pts = [np.array(p, float) for p in poly]
    if np.allclose(pts[0], pts[-1]):
        pts = pts[:-1]
    area = lambda a, b, c: (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    if sum(p[0]*q[1] - q[0]*p[1] for p, q in zip(pts, pts[1:] + pts[:1])) < 0:
        pts.reverse()
    n = len(pts)
    left, triangles = list(range(n)), []
    while len(left) > 2:  # ear clipping
        for k in range(len(left)):
            i, j, m = left[k-1], left[k], left[(k+1) % len(left)]
            a, b, c = pts[i], pts[j], pts[m]
            if area(a, b, c) <= 1e-9:
                continue
            if any(area(a, b, pts[p]) >= 0 and area(b, c, pts[p]) >= 0 and area(c, a, pts[p]) >= 0
                   for p in left if p not in (i, j, m)):
                continue
            triangles.append((i, j, m))
            left.pop(k)
            break
        else:
            left.pop(0)  # only straight or repeated points remain
    v = [(*p, z0) for p in pts] + [(*p, z1) for p in pts]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j), (i, n + j, n + i)]
    for i, j, m in triangles:
        f += [(n + i, n + j, n + m), (i, m, j)]
    add(color, v, f)

def loft(color, lower, upper, z0, z1, caps=True, outline=True):
    """Joins two outlines of the same number of points. Caps need convex outlines."""
    n = len(lower)
    v = [(x, y, z0) for x, y in lower] + [(x, y, z1) for x, y in upper]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j), (i, n + j, n + i)]
    if caps:
        for i in range(1, n - 1):
            f += [(n, n + i, n + i + 1), (0, i + 1, i)]
    add(color, v, f, outline)

def edges(poly, shortest=0.0):
    """(start, direction, outward normal, length) of each wall of a counter-clockwise outline."""
    for a, b in zip(poly, poly[1:] + poly[:1]):
        a, d = np.array(a, float), np.array(b, float) - a
        length = np.linalg.norm(d)
        if length > max(shortest, 0.01):
            d /= length
            yield a, d, np.array([d[1], -d[0]]), length

def pane(color, edge, s, z0, w, h, depth=0.4, arched=False):
    """A window, door or strip standing out from a wall, `s` metres along it."""
    a, d, out, _ = edge
    r = w / 2
    pts = [(-r, z0), (r, z0)]
    if arched:
        pts += [(r*np.cos(t), z0 + h - r + r*np.sin(t)) for t in np.linspace(0, np.pi, 9)]
    else:
        pts += [(r, z0 + h), (-r, z0 + h)]
    n = len(pts)
    verts = [(*(a + d*(s + x) - out*0.1), z) for x, z in pts] + [(*(a + d*(s + x) + out*depth), z) for x, z in pts]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j), (i, n + j, n + i)]
    for i in range(1, n - 1):
        f += [(n, n + i, n + i + 1), (0, i + 1, i)]
    add(color, verts, f)

def export(path, heading=0.0):
    """Paints the shading in and writes unlit glTF, turned `heading` degrees counter-clockwise."""
    HEADING = np.radians(heading)
    LIGHT = np.array([-0.45, 0.35, 0.82]); LIGHT /= np.linalg.norm(LIGHT)  # north-west, like the map's shadows
    SHADOW = np.array([150, 90, 105])    # shade towards plum rather than grey
    TONES = [0.0, 0.14, 0.29]

    place = trimesh.transformations.rotation_matrix(HEADING, (0, 0, 1))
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

    with open(path, 'wb') as fh:
        fh.write(trimesh.exchange.gltf.export_glb(scene, tree_postprocessor=unlit))
    print('triangles', sum(len(g.faces) for g in scene.geometry.values()), 'size m', scene.extents.round(1))

COLORS.update({'yellow': '#ffd36a', 'dark': '#4a4060'})
parts.update({'yellow': [], 'dark': []})

def ball(color, x, y, z, rx, ry=None, rz=None):
    m = trimesh.creation.icosphere(subdivisions=2)
    add(color, m.vertices * (rx, ry or rx, rz or rx) + (x, y, z), m.faces, outline=False)

def rod(color, p, q, r, n=8, r1=None, outline=False):
    """A round bar from p to q, its radius going from r to r1."""
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p)/np.linalg.norm(q - p)
    s1 = np.cross(d, (0, 0, 1) if abs(d[2]) < 0.9 else (1, 0, 0))
    s1 /= np.linalg.norm(s1)
    s2 = np.cross(d, s1)
    ring = [np.cos(t)*s1 + np.sin(t)*s2 for t in np.linspace(0, 2*np.pi, n, endpoint=False)]
    v = [p + r*u for u in ring] + [q + (r if r1 is None else r1)*u for u in ring]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j), (i, n + j, n + i)]
    for i in range(1, n - 1):
        f += [(n, n + i, n + i + 1), (0, i + 1, i)]
    add(color, v, f, outline)

def tree(x, y, s=1.0, z=0.0):
    rod('trunk', (x, y, z), (x, y, z + 5*s), 1.0*s)
    ball('leaf', x, y, z + 8*s, 4.2*s, rz=4.6*s)
    ball('leaf', x + 2.2*s, y - 1.2*s, z + 6.6*s, 2.6*s)
    ball('green', x - 2.0*s, y + 1.0*s, z + 9.6*s, 2.5*s)

def rect(x, y, w, d, deg=0.0):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return [(x + u*c - v*s, y + u*s + v*c) for u, v in ((-w/2, -d/2), (w/2, -d/2), (w/2, d/2), (-w/2, d/2))]

def ccw(poly):
    a = sum(p[0]*q[1] - q[0]*p[1] for p, q in zip(poly, poly[1:] + poly[:1]))
    return list(poly) if a > 0 else list(poly)[::-1]

def shrink(poly, k, ky=None):
    c = np.mean(poly, axis=0)
    return [tuple(c + (np.array(p) - c)*(k, ky or k)) for p in poly]
