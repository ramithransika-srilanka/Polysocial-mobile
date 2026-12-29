"""The essay's picture: a person and an agent talking. python thumbnail.py 1600 64 (width, samples)"""
import math, os, sys
from shapes import *
import heads

HERE = os.path.dirname(os.path.abspath(__file__))

def group(make, at, size, turn, tilt):
    before = set(bpy.data.objects)
    make()
    root = bpy.data.objects.new('root', None)
    bpy.context.collection.objects.link(root)
    for o in set(bpy.data.objects) - before - {root}:
        if o.type == 'MESH': o.parent = root
    root.location, root.scale = at, (size,) * 3
    root.rotation_euler = (math.radians(3), math.radians(tilt), math.radians(turn))

def bubble(color, ink, side, dots):
    """A speech bubble whose tail points left (-1) or right (1)."""
    def body(P):
        x, y, z = P
        d = rbox2(x, z, 0, .1, 1.35, .72, .62)
        return ext(smin(d, cap((x, y * 0, z), (side * .75, 0, -.4), (side * 1.12, 0, -.98), .30, .05), .14), y, 0, .40, .29)
    def marks(P):
        x, y, z = P
        if dots: return np.minimum.reduce([ell(P, (i, -.40, .1), (.17, .13, .17)) for i in (-.55, 0, .55)])
        lines = np.minimum(cap((x, y * 0, z), (-.78, 0, .32), (.78, 0, .32), .115), cap((x, y * 0, z), (-.78, 0, -.12), (.25, 0, -.12), .115))
        return ext(lines, y, -.38, .12, .09)
    sdf('bubble', body, mat('bubble', color, .32, sss=.06, coat=.4), (-1.6, -.7, -1.2), (1.6, .7, 1.1), .014)
    sdf('marks', marks, mat('marks', ink, .3, coat=.4), (-1.1, -.8, -.4), (1.1, 0, .6), .01)

if __name__ == '__main__':
    width, samples = int(sys.argv[1]), int(sys.argv[2])
    s = scene(width, samples)
    s.render.resolution_y = width * 5 // 8
    s.camera.location = (0, -15, .5)
    s.camera.rotation_euler = (math.radians(90), 0, 0)
    s.camera.data.lens = 72
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.data.size *= 2.2; o.data.energy *= 2.3
    group(heads.C['beard'], (-1.85, 0, -.62), 1.06, 34, 5)
    group(heads.C['bot-blue'], (1.75, 0, -.72), 1.06, -32, -6)
    group(lambda: bubble('#ffffff', '#ff6b4a', -1, False), (-.35, .5, 1.62), .64, 8, -4)
    group(lambda: bubble('#ff6b4a', '#ffffff', -1, True), (2.75, .5, 1.12), .52, -10, 5)
    s.render.filepath = f'{HERE}/out/essay.png'
    bpy.ops.render.render(write_still=True)
