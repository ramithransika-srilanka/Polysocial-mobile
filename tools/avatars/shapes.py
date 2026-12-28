import numpy as np, bpy, math
from skimage.measure import marching_cubes
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def ell(P,c,r):
    x,y,z=P; a=(x-c[0])/r[0];b=(y-c[1])/r[1];d=(z-c[2])/r[2]
    k0=np.sqrt(a*a+b*b+d*d); k1=np.sqrt((a/r[0])**2+(b/r[1])**2+(d/r[2])**2)+1e-9
    return k0*(k0-1)/k1
def sph(P,c,r): x,y,z=P; return np.sqrt((x-c[0])**2+(y-c[1])**2+(z-c[2])**2)-r
def cap(P,a,b,r,r2=None):
    a=np.array(a,float);b=np.array(b,float);x,y,z=P;ba=b-a
    h=np.clip(((x-a[0])*ba[0]+(y-a[1])*ba[1]+(z-a[2])*ba[2])/(ba@ba),0,1)
    rr=r if r2 is None else r+(r2-r)*h
    return np.sqrt((x-a[0]-ba[0]*h)**2+(y-a[1]-ba[1]*h)**2+(z-a[2]-ba[2]*h)**2)-rr
def rbox2(x,z,cx,cz,w,h,r):
    qx=np.abs(x-cx)-w+r;qz=np.abs(z-cz)-h+r
    return np.sqrt(np.maximum(qx,0)**2+np.maximum(qz,0)**2)+np.minimum(np.maximum(qx,qz),0)-r
def ext(d,y,cy,h,r):
    qx=d+r;qy=np.abs(y-cy)-h+r
    return np.sqrt(np.maximum(qx,0)**2+np.maximum(qy,0)**2)+np.minimum(np.maximum(qx,qy),0)-r
def head(P):
    x,y,z=P
    d=ell(P,(0,.02,.22),(.98,.98,.96))
    d=smin(d,ell(P,(0,-.10,-.32),(.86,.80,.74)),.38)
    d=smin(d,ell(P,(0,-.40,-.72),(.36,.36,.26)),.30)
    return d
def front(x,z,f=head):
    x=np.atleast_1d(np.asarray(x,float));z=np.atleast_1d(np.asarray(z,float));y=np.full(x.shape,-1.6)
    for _ in range(60): y=y+f((x,y,z))*.8
    return y
def rgb(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return [a/12.92 if a<=.04045 else ((a+.055)/1.055)**2.4 for a in c]+[1]
_m={}
def mat(name,col,rough=.4,sss=0,coat=0,emit=0,vc=False,sheen=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    c=rgb(col);b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=rough
    if sss:
        b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.12
    b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    if emit:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=emit
    if vc:
        n=m.node_tree.nodes.new('ShaderNodeVertexColor');n.layer_name='C';m.node_tree.links.new(n.outputs[0],b.inputs['Base Color'])
    return m
def add(name,v,f,m,col=None):
    me=bpy.data.meshes.new(name);me.from_pydata(v.tolist(),[],f.tolist());me.update()
    me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if col is not None:
        a=me.color_attributes.new('C','FLOAT_COLOR','POINT');a.data.foreach_set('color',col.astype(np.float32).ravel())
    me.materials.append(m);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);return o
def sdf(name,fn,m,lo=(-1.5,-1.5,-1.5),hi=(1.5,1.5,1.7),s=.02,colf=None):
    ax=[np.arange(l,h,s,dtype=np.float32) for l,h in zip(lo,hi)]
    P=np.meshgrid(*ax,indexing='ij');d=fn(P)
    v,f,_,_=marching_cubes(d,0,spacing=(s,)*3);v=v+np.array(lo)
    f=f[:,::-1]
    return add(name,v,f,m,None if colf is None else colf(v))
def scene(res,samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=samples;s.cycles.use_denoising=True
    s.render.resolution_x=s.render.resolution_y=res;s.render.film_transparent=True
    s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=(.92,.87,.86,1);w.node_tree.nodes['Background'].inputs[1].default_value=.45
    c=bpy.data.cameras.new('c');c.lens=85;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o)
    from mathutils import Vector
    o.location=(0,-8.3,.35);o.rotation_euler=(Vector((0,0,.1))-o.location).to_track_quat('-Z','Y').to_euler();s.camera=o
    def area(loc,size,e,col=(1,1,1)):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=size;l.color=col
        q=bpy.data.objects.new('l',l);q.location=loc;q.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(q)
    area((-3,-4.5,4.5),3,260,(1,.97,.93));area((4,-4,1),4,60);area((3.2,3,3),2.5,110);area((-3.5,3,1.5),2.5,85)
    return s
