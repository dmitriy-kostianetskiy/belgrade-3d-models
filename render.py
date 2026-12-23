"""Minimal z-buffer preview of a GLB: isometric views with flat shading."""
import sys
import numpy as np, trimesh
from PIL import Image
scene = trimesh.load(sys.argv[1])
tris, cols = [], []
for g in scene.geometry.values():
    tris.append(g.triangles)
    srgb = 255 * (g.visual.material.baseColorFactor[:3] / 255) ** (1 / 2.2)  # stored linear
    cols.append(np.tile(srgb, (len(g.faces), 1)))
tris, cols = np.vstack(tris), np.vstack(cols).astype(float)
def view(az, el, W=1600):
    a, e = np.radians(az), np.radians(el)
    fwd = -np.array([np.cos(e)*np.sin(a), np.sin(e), np.cos(e)*np.cos(a)])
    right = np.cross(fwd, (0, 1, 0)); right /= np.linalg.norm(right); up = np.cross(right, fwd)
    p = np.stack([tris @ right, tris @ up, tris @ fwd], axis=-1)
    lo, hi = p[..., :2].reshape(-1, 2).min(0), p[..., :2].reshape(-1, 2).max(0)
    s = W*0.94 / (hi-lo).max()
    p[..., 0] = (p[..., 0] - (lo[0]+hi[0])/2)*s + W/2
    p[..., 1] = W/2 - (p[..., 1] - (lo[1]+hi[1])/2)*s
    n = np.cross(tris[:, 1]-tris[:, 0], tris[:, 2]-tris[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-9
    n[(n @ fwd) > 0] *= -1
    light = np.array([0.35, 0.8, 0.5]); light /= np.linalg.norm(light)
    shade = np.ones(len(tris))  # the models are unlit: their shading is in the colours
    img = np.zeros((W, W, 3)); img[:] = (252, 230, 197); z = np.full((W, W), np.inf)
    for t, c, k in zip(p, cols, shade):
        x0, y0 = np.floor(t[:, :2].min(0)).astype(int).clip(0, W-1); x1, y1 = np.ceil(t[:, :2].max(0)).astype(int).clip(0, W-1)
        (ax, ay, az_), (bx, by, bz), (cx, cy, cz) = t
        d = (by-cy)*(ax-cx) + (cx-bx)*(ay-cy)
        if abs(d) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1+1)+0.5, np.arange(y0, y1+1)+0.5)
        w0 = ((by-cy)*(X-cx) + (cx-bx)*(Y-cy))/d; w1 = ((cy-ay)*(X-cx) + (ax-cx)*(Y-cy))/d; w2 = 1-w0-w1
        inside = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
        depth = w0*az_ + w1*bz + w2*cz
        sub = z[y0:y1+1, x0:x1+1]; m = inside & (depth < sub)
        sub[m] = depth[m]; img[y0:y1+1, x0:x1+1][m] = c*k
    return Image.fromarray(img.astype(np.uint8)).resize((W//2, W//2), Image.LANCZOS)
out = Image.new('RGB', (1600, 800))
out.paste(view(-55, 24), (0, 0)); out.paste(view(-90, 4), (800, 0))
out.save(sys.argv[2])
