"""The small 3D icons in the Polysocial paragraph, lit and rendered like the heads: python icons.py 512 48 chat twins verified mask"""
import math, os, sys
from shapes import *

HERE = os.path.dirname(os.path.abspath(__file__))

def puff(d, y, cy, h, r):
    """A flat outline d given depth h and pillowy edges of radius r."""
    return ext(d, y, cy, h, r)

def heart(x, z, s):
    x = np.abs(x) / s; z = z / s + .55
    far = np.sqrt((x - .25) ** 2 + (z - .75) ** 2) - math.sqrt(2) / 4
    k = .5 * np.maximum(x + z, 0)
    near = np.sqrt(np.minimum(x ** 2 + (z - 1) ** 2, (x - k) ** 2 + (z - k) ** 2)) * np.sign(x - z)
    return np.where(x + z > 1, far, near) * s

def chat():
    m = mat('chat', '#4a93f0', .32, sss=.06, coat=.4)
    def f(P):
        x, y, z = P
        d = rbox2(x, z, 0, .14, 1.12, .84, .62)
        tail = cap((x, y * 0, z), (-.55, 0, -.45), (-.86, 0, -.98), .30, .05)
        return puff(smin(d, tail, .14), y, 0, .42, .30)
    sdf('bubble', f, m, s=.014)
    w = mat('dots', '#ffffff', .3, coat=.4)
    sdf('dots', lambda P: np.minimum.reduce([ell(P, (x, -.42, .16), (.17, .13, .17)) for x in (-.52, 0, .52)]), w, (-.9, -.8, -.3), (.9, 0, .6), .01)

def twins():
    def one(name, col, cx, cy, cz, s, turn):
        c, q = math.cos(turn), math.sin(turn)
        def f(P):
            x, y, z = P; a, b = x - cx, z - cz
            return puff(heart(a * c + b * q, -a * q + b * c, s), y, cy, .34, .29)
        sdf(name, f, mat(name, col, .3, sss=.06, coat=.45), s=.014)
    one('back', '#f7a8b4', .46, .34, .38, 1.38, -.30)
    one('front', '#ff5a4d', -.34, -.30, -.20, 1.62, .20)

def verified():
    def f(P):
        x, y, z = P; t = np.arctan2(z, x)
        return puff((np.sqrt(x * x + z * z) - 1.14 - .085 * np.cos(9 * t)) * .8, y, 0, .36, .27)
    sdf('badge', f, mat('badge', '#35b978', .32, sss=.06, coat=.4), s=.014)
    pts = [(-.50, .0), (-.13, -.38), (.54, .40)]
    def tick(P):
        x, y, z = P
        d = np.minimum(*[cap((x, y * 0, z), (a[0], 0, a[1]), (b[0], 0, b[1]), .15) for a, b in zip(pts, pts[1:])])
        return puff(d, y, -.38, .12, .10)
    sdf('tick', tick, mat('tick', '#ffffff', .3, coat=.4), (-.9, -.8, -.8), (.9, 0, .8), .01)

def mask():
    def f(P):
        x, y, z = P; ax = np.abs(x); y = y - .42 * ax ** 2          # wraps round a face
        d = smin(ell((ax, y * 0, z - .22 * ax), (.62, 0, -.02), (.74, 9, .56)), cap((ax, y * 0, z), (0, 0, .10), (.4, 0, .06), .30), .16)
        d = smin(d, cap((ax, y * 0, z), (.95, 0, .40), (1.34, 0, .72), .24, .05), .16)
        eye = ell((ax, y * 0, z - .30 * (ax - .6)), (.60, 0, .06), (.36, 9, .20))
        return puff(smax(d, -eye, .06), y, -.25, .17, .13)
    sdf('mask', f, mat('mask', '#ffc247', .32, sss=.06, coat=.45), (-1.6, -1.2, -1.2), (1.6, 1.4, 1.2), .0125)

ICONS = {'chat': (chat, 12, -6), 'twins': (twins, 10, 0), 'verified': (verified, -14, 6), 'mask': (mask, 12, -8)}

if __name__ == '__main__':
    size, samples = int(sys.argv[1]), int(sys.argv[2])
    for name in sys.argv[3:]:
        s = scene(size, samples)
        make, turn, tilt = ICONS[name]
        make()
        root = bpy.data.objects.new('root', None); bpy.context.collection.objects.link(root)
        for o in list(bpy.context.collection.objects):
            if o.type == 'MESH': o.parent = root
        root.rotation_euler = (math.radians(6), math.radians(tilt), math.radians(turn))
        s.render.filepath = f'{HERE}/out/{name}.png'
        bpy.ops.render.render(write_still=True)
        print('OK', name, flush=True)
