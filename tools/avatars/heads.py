import math, os, sys
from shapes import *

HERE = os.path.dirname(os.path.abspath(__file__))

def mouth2(x,z,w,h,zt):
    top=z-(zt+.42*x*x); e=(np.sqrt((x/w)**2+((z-zt-.02)/h)**2)-1)*min(w,h)
    return smax(top,e,.06)
def hair(fn,col,s=.0135,lo=(-1.5,-1.5,-1.5),hi=(1.5,1.6,1.75),rough=.38):
    sdf('hair',fn,mat('h',col,rough,coat=.35),lo,hi,s)
def hairline(P,zf,side,back=-.6):
    """>0 outside the scalp area. zf front height, side height of sideburns"""
    x,y,z=P;ax=np.abs(x);t=np.clip((y+.72)/.62,0,1);t=t*t*(3-2*t)
    zz=zf+(side-zf)*t; t2=np.clip((y-.05)/.3,0,1);zz=zz+(back-side)*t2; return (zz-z)*.75
EX,EZ,ER=.36,.10,.25
def seg(P,d,a,b,ra,rb,k):
    st=P[0][1,0,0]-P[0][0,0,0];R=max(ra,rb)+k+.05
    i=tuple(slice(max(0,int((min(p,q)-R-A.flat[0])/st)),max(0,int((max(p,q)+R-A.flat[0])/st)+2)) for p,q,A in zip(a,b,P))
    Q=[A[i] for A in P]
    if Q[0].size: d[i]=smin(d[i],cap(Q,a,b,ra,rb).astype(np.float32),k)
def spline(p,n):
    p=np.array(p,float);p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,e=p[i-1:i+3];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-a-3*c+e)*t**3))
    o.append(p[-2]);return np.array(o)
def locks(P,L,k):
    """each lock is its own rounded strand; k keeps the crease between strands"""
    d=np.full(P[0].shape,9.,np.float32);st=P[0][1,0,0]-P[0][0,0,0]
    for pts,r in L:
        R=np.max(r)+k+.05;lo=pts.min(0)-R;hi=pts.max(0)+R
        i=tuple(slice(max(0,int((l-A.flat[0])/st)),max(0,int((h-A.flat[0])/st)+2)) for l,h,A in zip(lo,hi,P));Q=[A[i] for A in P]
        if not Q[0].size: continue
        e=np.full(Q[0].shape,9.,np.float32)
        for j in range(len(pts)-1): seg(Q,e,pts[j],pts[j+1],r[j],r[j+1],1e-4)
        d[i]=smin(d[i],e,k)
    return d
def onhead(u,off):
    u=np.array(u,float);u/=np.linalg.norm(u);p=u*.3
    for _ in range(40):p=p-u*float(head([np.array(a) for a in p]))*.9
    return p+u*off
def fall(d0,d1,zend,off,r,r1,flare=0,n=7):
    d0=np.array(d0,float);d1=np.array(d1,float);d0/=np.linalg.norm(d0);d1/=np.linalg.norm(d1)
    p=[onhead(d0*(1-t)+d1*t,off) for t in np.linspace(0,1,n)];q=p[-1]
    for t in (.33,.66,1.): p.append(np.array([q[0]*(1+flare*t),q[1]*(1+flare*t),q[2]+(zend-q[2])*t]))
    s=spline(p,3);t=np.linspace(0,1,len(s));rr=(r+(r1-r)*np.clip((t-.6)/.4,0,1)**2)*(.75+.25*np.clip(t/.2,0,1));return s,rr
def human(skin,iris='#5a3418',brow='#2a1a12',up=(.155,.155),lo=(.135,.135),wink=0,look=(0,0),braise=(0,0),btilt=(0,0),bthick=.034,
          mouth='closed',mw=.24,mh=.2,mt=-.46,bend=.25,slant=0,lip=None,lipr=.04,lash=.012,cheek=0,nose=1.,freckles=False,squint=0,earring=None):
    ey=float(front(EX,EZ)[0])+ER*.70;ny=float(front(0,-.12)[0]);my=float(front(0,mt)[0]);SK=np.array(rgb(skin)[:3])
    me=mat('eye','#ffffff',.12,coat=.8,vc=True)
    for i,s in enumerate((-1,1)):
        if wink==s: continue
        n=160;t=np.linspace(0,np.pi,n);p=np.linspace(0,2*np.pi,n,endpoint=False);T,Q=np.meshgrid(t,p,indexing='ij')
        u=np.stack([np.sin(T)*np.cos(Q),-np.cos(T),np.sin(T)*np.sin(Q)],-1).reshape(-1,3)
        g=np.array([-s*.05+look[0],-1,look[1]]);g/=np.linalg.norm(g);a=np.degrees(np.arccos(np.clip(u@g,-1,1)))
        st=lambda e:np.clip((a-e)/2.2+.5,0,1)[:,None];I=np.array(rgb(iris)[:3]);k=np.clip((u-g)[:,2]*1.5+.5,0,1)[:,None]
        c=np.zeros_like(u)+.004;c=c*(1-st(16))+I*(2.0-1.5*k)*st(16);c=c*(1-st(30))+I*.2*st(30);c=c*(1-st(34))+.9*st(34)
        sh=np.clip((u[:,2]*ER-(up[i]-.07))/.07,0,1)[:,None]*.45;c=c*(1-sh)
        q=np.arange((n-1)*n).reshape(n-1,n);j=np.roll(q,-1,1);F=np.stack([q,q+n,j+n,j],-1).reshape(-1,4);ctr=np.array([s*EX,ey,EZ])
        add('eye',u*ER+ctr,F,me,np.c_[c,np.ones(len(c))])
        h=g+np.array([-.17,0,.20]);h/=np.linalg.norm(h);hp=ctr+h*ER
        sdf('hl',lambda P:sph(P,hp,.030),mat('hl','#ffffff',.3,emit=1.0),hp-.05,hp+.05,.005)
    def openz(x,z,i):
        s=(-1,1)[i];X=(x-s*EX);t=X*s  # t>0 is the outer corner
        zz=z-EZ-.10*t;a=X/.225;b=np.where(zz>0,zz/up[i],zz/lo[i]);return (np.sqrt(a*a+np.abs(b)**2.0)-1)*min(up[i],lo[i])
    def mo(x,z):
        if mouth=='o': return (np.sqrt((x/mw)**2+((z-mt)/mh)**2)-1)*min(mw,mh)
        if mouth=='closed': return np.full(np.shape(x),9.)
        return mouth2(x-slant*.0,z,mw,mh,mt+.1)
    cl=lambda x:mt+bend*x*x/.24+slant*x
    lx=np.linspace(-mw,mw,15);lz=cl(lx);ly=front(lx,lz)
    L=[(1,.022+lipr*.45,lipr),(-1,-.025-lipr*.55,lipr*1.25)]
    LP=[]
    if mouth=='closed':
        for sg,off,r in L:
            ta=np.sqrt(np.clip(1-(lx/mw)**2,0,1));LP.append((np.c_[lx,ly+.018,lz+off*ta],r*(.25+.75*ta)))
    def f(P):
        x,y,z=P;ax=np.abs(x);d=head(P)
        d=smin(d,ell((ax,y,z),(.50,-.60,-.26+squint),(.30,.26,.24)),.24)
        ear=ell((ax,y,z),(1.0,.10,-.06),(.13,.16,.25));ear=smax(ear,-ell((ax,y,z),(1.07,-.05,-.03),(.07,.11,.15)),.06);d=smin(d,ear,.06)
        d=smin(d,sph((ax,y,z),(EX,ey,EZ),ER+.022),.14)
        for i,s in enumerate((-1,1)):
            if wink!=s: d=smax(d,-np.maximum(np.maximum(openz(x,z,i),y-(ey+.02)),-s*x),.016)
        n=ell(P,(0,ny-.07,-.17),(.15*nose,.17,.125));n=smin(n,ell((ax,y,z),(.115*nose,ny-.0,-.19),(.08,.11,.075)),.05)
        n=smin(n,cap(P,(0,ny+.06,.12),(0,ny+.0,-.12),.055),.12);d=smin(d,n,.06)
        if mouth=='closed':
            e=locks(P,LP[:1],.01);e2=locks(P,LP[1:],.01);d=smin(d,np.minimum(e,e2),.035)
        else:
            m=mo(x,z);d=smin(d,np.maximum(np.abs(m-.02)-.03,np.abs(head(P))-(.045 if lip else .03)),.05);d=smax(d,-np.maximum(m,y-(my+.40)),.03)
        return d
    LC=np.array(rgb(lip)[:3]) if lip else SK*np.array([.80,.52,.48])
    def col(v):
        x,y,z=v.T;ax=np.abs(x);c=np.tile(SK,(len(v),1));b=np.exp(-(((ax-.56)/.22)**2+((z+.24)/.17)**2))*(y<-.3)*(.32+cheek)
        b=np.maximum(b,.28*np.exp(-((x/.14)**2+((z+.19)/.1)**2))*(y<ny));b=np.maximum(b,.35*(ax>.96)*(np.abs(z)<.3));c=c*(1-b[:,None])+SK*np.array([1.0,.55,.48])*b[:,None]
        # soft shade above the eyes and along the jaw, painted like a Memoji-style sticker
        if freckles:
            rs=np.random.RandomState(4)
            for _ in range(34):
                fx=rs.choice([-1,1])*rs.uniform(.12,.72);fz=rs.uniform(-.34,-.08);r=rs.uniform(.012,.021);k=(np.clip(1.4-np.hypot(x-fx,z-fz)/r,0,1)*(y<-.2)*.55)[:,None];c=c*(1-k)+SK*np.array([.45,.28,.22])*k
        if mouth=='closed':
            t=np.sqrt(np.clip(1-(x/mw)**2,0,1));dz=z-cl(x);hi=(.03+lipr*1.35)*t;lw=(.035+lipr*1.8)*t
            k=np.clip(np.minimum(hi-dz,dz+lw)/.014+.4,0,1)*(np.abs(x)<mw)*(y<-.4);k=k[:,None]*(.95 if lip else .65);c=c*(1-k)+LC*k
            k=(np.clip(1-np.abs(dz)/.016,0,1)*(np.abs(x)<mw*1.02)*(y<-.4)*.75)[:,None];c=c*(1-k)+LC*.18*k
        else:
            m=mo(x,z);k=(np.clip(1.5-np.abs(m-.012)/.03,0,1)*(y<-.3)*(.95 if lip else .5))[:,None];c=c*(1-k)+LC*k
            k=((m<-.004)&(y>front(x,z)+.06)&(y<0))[:,None];c=np.where(k,np.array(rgb('#4a0e14')[:3]),c)
        return np.c_[c,np.ones(len(c))]
    sdf('skin',f,mat('skin',skin,.5,sss=.18,coat=.04,vc=True),s=.0125,colf=col)
    if mouth!='closed':
        def teeth(P):
            x,y,z=P;m=mo(x,z);t=smax(m,np.abs(y-(my+.45*x*x+.09))-.05,.03)
            if mouth=='grin': return t
            cut=(mt+mh*.35) if mouth=='o' else mt+.1-.12+.42*x*x;return smax(t,cut-z,.03)
        sdf('teeth',teeth,mat('t','#fbfaf6',.25,coat=.4),(-.6,-1.3,-1),(.6,-.3,-.1),.009)
        if mouth!='grin': sdf('tongue',lambda P:smax(ell(P,(0,my+.17,mt+(-mh*.8 if mouth=='o' else .1-mh*.86)),(mw*.62,.17,mh*.38)),mo(P[0],P[2]),.02),mat('to','#d8505f',.35,sss=.2,coat=.3),(-.6,-1.3,-1),(.6,-.3,-.1),.01)
    def lf(P):
        x,y,z=P;d=np.full(x.shape,9.,np.float32)
        for i,s in enumerate((-1,1)):
            t=(x-s*EX)*s;sh=np.abs(sph(P,(s*EX,ey,EZ),ER+.026))-.016
            if wink==s:
                e=np.maximum(np.abs(z-(EZ-.07+.9*(x-s*EX)**2*1.0))*.9-(.018+lash*.4),np.abs(t)-.2)
            else:
                e=np.abs(openz(x,z,i)-.003)-(.005+lash)*np.clip((z-EZ-.10*t)/.06,0,1)*np.clip(1+1.6*t/.22,.35,2.6)
            d=np.minimum(d,smax(e,sh,.01))
        return d
    sdf('lash',lf,mat('la','#1a110d',.45),(-.8,-1.4,-.25),(.8,-.4,.5),.0075)
    bx=np.linspace(-1,1,12);LB=[]
    for i,s in enumerate((-1,1)):
        px=EX+.02+bx*.20;pz=EZ+.30+braise[i]+.045*(1-bx**2)+btilt[i]*bx;py=front(px,pz)-.004
        LB.append((np.c_[s*px,py,pz],bthick*(1-.55*np.clip(bx,0,1)**2)*(1-.25*np.clip(-bx,0,1)**3)))
    sdf('brow',lambda P:locks(P,LB,.015),mat('b',brow,.6),(-.9,-1.5,.15),(.9,-.4,.95),.0125)
    if earring: sdf('er',lambda P:sph((np.abs(P[0]),P[1],P[2]),(1.06,.02,-.33),.05),mat('er',earring,.2,coat=1),(-1.2,-.2,-.5),(1.2,.2,-.2),.0125)
def glasses(col,cx=.385,cz=.07,w=.30,h=.25,r=.2,t=.030,dep=.045,cat=0,gap=.17):
    gy=float(front(0,.1)[0])-gap
    def f(P):
        x,y,z=P;ax=np.abs(x);y2=y-.5*np.maximum(ax-.25,0)**2;z2=z-cat*np.maximum(ax-.3,0)*(z>cz-.1)
        d=ext(np.abs(rbox2(ax,z2,cx,cz,w,h,r))-t,y2,gy,dep,.028);d=smin(d,cap((ax,y2,z),(0,gy,cz+.08),(.1,gy,cz+.06),t*1.0),.04)
        return smin(d,cap((ax,y,z),(cx+w-.0,gy+.10,cz+.07),(1.03,.02,.07),.034),.04)
    sdf('gl',f,mat('g',col,.2,coat=.8),(-1.4,-1.7,-.5),(1.4,.3,.7),.0115)
    M=bpy.data.materials.new('lens');M.use_nodes=True;nt=M.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.035
    a=nt.nodes.new('ShaderNodeBsdfTransparent');b=nt.nodes.new('ShaderNodeBsdfDiffuse');nt.links.new(a.outputs[0],mx.inputs[1]);nt.links.new(b.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0])
    sdf('lens',lambda P:np.maximum(rbox2(np.abs(P[0]),P[2],cx,cz,w,h,r),np.abs(P[1]-.5*np.maximum(np.abs(P[0])-.25,0)**2-gy)-.012),M,(-.9,-1.6,-.4),(.9,-.5,.6),.0115)
def scalp(P,off,zf,side,back=-.6): return smax(head(P)-off,hairline(P,zf,side,back),.05)
H=lambda fn,c,hi=(1.5,1.6,1.8),lo=(-1.5,-1.6,-1.5),s=.0135,ro=.5:sdf('hair',fn,mat('h',c,ro,coat=.12),lo,hi,s)
def P_beard():  # laughing
    c='#2a1c16';human('#c98a62',brow=c,mouth='open',mw=.34,mh=.32,mt=-.52,up=(.135,.135),lo=(.12,.12),squint=.03,braise=(.02,.02))
    def f(P):
        x,y,z=P;ax=np.abs(x);d=smin(head(P),ell((ax,y,z),(.50,-.60,-.26),(.30,.26,.24)),.24)-.055-.05*np.clip(-z-.5,0,.5)
        up=np.where(ax<.40,-.325,-.325-.10*np.clip((ax-.40)/.1,0,1)+.75*np.maximum(ax-.50,0));d=smax(d,(z-up)*.8,.05);d=smax(d,(y-.05)*.9,.08)
        return smax(d,-(mouth2(x,z,.40,.37,-.415)),.04)
    sdf('beard',f,mat('bd',c,.6,coat=.08),(-1.3,-1.5,-1.35),(1.3,.4,.5),.012);H(lambda P:smax(scalp(P,.05,.6,-.12,-.45),P[2]-.6,.05),c)
    def bn(P):
        x,y,z=P;w=.006*np.sin(np.arctan2(x,y-.05)*3+z*5);q=ell(P,(0,.08,.42),(1.09,1.10,1.12))+w;t=.40+.12*np.clip(-y,-1,1)+.05*x
        q=smax(q,t-z,.05);c=ell(P,(0,.08,.42),(1.16,1.17,1.18));c=smax(c,np.abs(z-(t+.15))-.17,.10);return smin(q,c,.015)
    sdf('bn',bn,mat('bn','#5d6238',.85,sheen=.25),(-1.4,-1.4,0),(1.4,1.4,1.75),.012);glasses('#f4f2ec',r=.17,w=.30,h=.235,t=.036)
def P_quiff():  # sceptical, one brow up
    c='#3a251a';human('#f0c3a0',iris='#6b4423',brow=c,mouth='closed',mw=.21,bend=.0,slant=.16,mt=-.50,up=(.125,.165),lo=(.115,.135),look=(.22,.02),braise=(-.03,.09),btilt=(.03,-.01),lipr=.036)
    L=[]
    for x0,h in zip([.58,.36,.12,-.14,-.40,-.62],[.80,.90,1.0,1.06,1.02,.86]):
        q=x0*x0;p=spline([(x0+.10,-.66+.5*q,.68-.25*q),(x0-.02,-.90+.45*q,.72+.24*h-.2*q),(x0+.04,-.62+.3*q,.90+.36*h-.25*q),(x0*.9+.16,-.05,.94+.33*h-.35*q),(x0*.85+.22,.5,.78+.2*h-.3*q),(x0*.8+.14,.86,.45)],6)
        L.append((p,np.interp(np.linspace(0,1,len(p)),[0,.18,.5,1],[.10,.21,.25,.15])*(.8+.2*h)))
    H(lambda P:smin(locks(P,L,.045),scalp(P,.055,.72,-.12,-.5),.05),c,hi=(1.5,1.6,1.85));glasses('#2b2c30',r=.13,w=.295,h=.235,t=.038)
def ring(a,b,n): return np.radians(np.linspace(a,b,n))
def P_locs():  # wink and a smile
    human('#744932',iris='#2e1a10',brow='#14100e',mouth='closed',mw=.25,bend=.13,mt=-.47,wink=1,up=(.15,.15),braise=(.04,-.03),lip='#8f4650',lipr=.05,lash=.014,nose=1.15,earring='#d9a441')
    rs=np.random.RandomState(2);L=[]
    for ph in ring(48,312,27):
        s=(np.sin(ph),-np.cos(ph));L.append(fall((.10*s[0],-.35+.3*(1-np.cos(ph))/2,1),(s[0],s[1],.05),-.95+rs.uniform(-.14,.10),.13,.085,.07,rs.uniform(-.03,.05)))
    for ph in ring(62,298,20):
        s=(np.sin(ph),-np.cos(ph));L.append(fall((.05*s[0],-.2,1),(s[0],s[1],.3),-.45+rs.uniform(-.12,.12),.20,.08,.065,.02))
    H(lambda P:smin(locks(P,L,.012),scalp(P,.045,.90,.16,-.6),.03),'#2b1d18',lo=(-1.6,-1.6,-1.35),hi=(1.6,1.6,1.75))
def P_long():  # surprised
    c='#a8431c';human('#f3cbb0',iris='#4d7a4f',brow='#8a3d1c',mouth='o',mw=.13,mh=.13,mt=-.55,up=(.185,.185),lo=(.165,.165),braise=(.10,.10),lip='#cf6a70',cheek=.12,lash=.014,freckles=True,bthick=.03)
    L=[]
    for ph in ring(50,310,17):
        s=(np.sin(ph),-np.cos(ph));k=(1-np.cos(ph))/2;L.append(fall((.22,-.62+.9*k,.95),(s[0]*1.0,s[1],.12),-1.12,.09,.19,.13,.03))
    H(lambda P:smin(locks(P,L,.025),scalp(P,.06,.80,.12,-.8),.05),c,lo=(-1.6,-1.6,-1.45),hi=(1.6,1.6,1.7))
def P_bald():  # big grin
    human('#8a5638',iris='#3a2012',brow='#1d130d',mouth='grin',mw=.36,mh=.20,mt=-.50,up=(.135,.135),lo=(.105,.105),squint=.05,nose=1.15,look=(-.10,0),bthick=.04)
    glasses('#ff6b4a',r=.245,w=.27,h=.245,t=.026)
def P_bun():  # calm smirk, looking away
    c='#1f1718';human('#e8b68c',iris='#2f1b10',brow=c,mouth='closed',mw=.22,bend=.09,slant=.09,mt=-.49,up=(.115,.115),lo=(.125,.125),look=(.30,.02),braise=(.01,.05),lip='#c2474f',lipr=.052,lash=.018,cheek=.1,nose=.9,earring='#e8c46a',bthick=.028)
    B=[];t=np.linspace(0,1,34);B.append((np.c_[.24*(1-t*.75)*np.cos(t*13),.2+.24*(1-t*.75)*np.sin(t*13),1.28+.33*t],np.full(34,.15)))
    H(lambda P:smin(locks(P,B,.012),smax(head(P)-.10+.007*np.sin(np.arctan2(P[0],1.35-P[2])*34),hairline(P,.70,.04,-.5),.07),.04),c,hi=(1.5,1.6,2.0))
def P_cap():  # worried, brows pinched
    c='#33211a';human('#d79b70',iris='#3f6f9a',brow=c,mouth='closed',mw=.20,bend=-.16,slant=0,mt=-.52,up=(.15,.15),lo=(.135,.135),look=(-.16,.14),braise=(.03,.03),btilt=(-.07,-.07),freckles=True,lipr=.036)
    H(lambda P:smax(scalp(P,.06,.55,-.16,-.5),P[2]-.6,.05),c)
    def f(P):
        x,y,z=P;q=ell(P,(0,.08,.42),(1.09,1.10,1.02));q=smax(q,(.54+.05*x-z),.05);q=q+.010*np.exp(-(x/.02)**2)*(y<0)
        b=ell((x,y,z+.30*x*x+.10*(y+1)),(0,-1.0,.71),(.80,.72,.085));b=smax(b,y+.55,.05);return np.minimum(q,b)
    sdf('cap',f,mat('cp','#d9583a',.75,sheen=.2),(-1.4,-1.9,.1),(1.4,1.4,1.7),.012)
    sdf('btn',lambda P:ell(P,(0,.08,1.44),(.09,.09,.045)),mat('cb','#d9583a',.7),(-.2,-.2,1.3),(.2,.3,1.6),.01)
def bot(shell,face,glow,mood):
    B=lambda P:smin(ell(P,(0,0,.18),(1.06,1.0,.98)),ell(P,(0,-.02,-.32),(1.0,.93,.72)),.35);pl=lambda x,z:rbox2(x,z,0,-.04,.80,.60,.44)
    sdf('shell',lambda P:smax(B(P),-np.maximum(pl(P[0],P[2]),np.maximum(P[1],-(B(P)+.075))),.045),mat('s',shell,.38,sss=.08,coat=.3),s=.0135)
    sdf('face',lambda P:smax(smax(B(P)+.035,pl(P[0],P[2])-.03,.02),P[1]+.1,.02),mat('f',face,.14,coat=.7),(-1.2,-1.4,-1.1),(1.2,.1,1),.0135)
    E=mat('e',glow,.3,emit=1.2);S=lambda P:np.abs(B(P)+.03)-.03
    def g(P):
        x,y,z=P;ax=np.abs(x)
        arc=lambda X,Z,w,h,t:np.maximum(np.abs(np.sqrt((X/w)**2+(Z/h)**2)-1)*min(w,h)-t,-Z)
        if mood=='happy':e=np.minimum(arc(ax-.33,z-.02,.15,.17,.045),arc(x,-(z+.27),.17,.13,.036))
        elif mood=='curious':e=np.minimum(rbox2(ax,z,.33,0,9,9,1)*0+np.minimum(rbox2(x,z,-.21,.12,.105,.20,.105),rbox2(x,z,.45,.12,.105,.145,.105)),np.abs(np.hypot(x-.12,z+.34)-.075)-.032)
        else:
            e=np.minimum(rbox2(x,z,-.33,.10,.105,.20,.105),rbox2(x,z,.33,.09,.15,.042,.042));e=np.minimum(e,arc(x-.03,-(z+.27),.18,.12,.036))
        return smax(e,S(P),.025)
    sdf('eyes',g,E,(-.8,-1.3,-.6),(.8,-.3,.5),.008)
C=dict(curls=P_quiff,coils=P_locs,beard=P_beard,red=P_long,bald=P_bald,bun=P_bun,fringe=P_cap,**{'bot':lambda:bot('#f1efeb','#17181c','#ffffff','wink'),'bot-blue':lambda:bot('#7db4ea','#14203a','#d9f0ff','happy'),'bot-green':lambda:bot('#8fd0ae','#10291f','#dcffec','curious')})
POSE={'beard':(-10,7),'curls':(14,-8),'coils':(-14,8),'red':(8,-5),'bald':(-12,-7),'bun':(16,6),'fringe':(-10,8),'bot':(-12,6),'bot-blue':(10,-7),'bot-green':(14,8)}
if __name__=='__main__':
    res,smp=int(sys.argv[1]),int(sys.argv[2])
    for n in sys.argv[3:]:
        s=scene(res,smp);s.render.threads_mode='FIXED';s.render.threads=2
        for o in bpy.data.objects:
            if o.type=='LIGHT':o.data.size*=1.6
        C[n]();r=bpy.data.objects.new('r',None);bpy.context.collection.objects.link(r)
        for o in list(bpy.context.collection.objects):
            if o.type=='MESH':o.parent=r
        y,t=POSE[n];r.rotation_euler=(math.radians(2),math.radians(t),math.radians(y));r.scale=(1.03,1.03,1.03) if n[:3]=='bot' else (.95,.95,1.0)
        s.render.filepath=f'{HERE}/out/{n}.png';bpy.ops.render.render(write_still=True);print('OK',n,flush=True)
