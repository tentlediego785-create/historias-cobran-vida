# modelos y utilidades 3D (Blender como módulo de Python). Unidades: metros. Los aviones y barcos miran a +X.
import bpy,math,random,os,sys,numpy as np,warnings
from mathutils import Vector as V,Matrix,Euler,noise
warnings.filterwarnings('ignore')
pi=math.pi;AQUI=os.path.dirname(os.path.abspath(__file__));SKY=os.environ.get('CIELOS','cielos')
class E:pass
G=E();G.fog=(8000,(.5,.55,.6));G.fps=12
def escena(w=540,h=960,spp=12,fps=12):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;G.s=s;G.fps=fps;s.render.fps=fps
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
    s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST'
    c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=40;c.sample_clamp_indirect=4;c.sample_clamp_direct=30;c.caustics_reflective=c.caustics_refractive=False
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.6;s.render.use_persistent_data=True;s.render.resolution_x=w;s.render.resolution_y=h
    s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    random.seed(7);_mc.clear();G.puffs=None;G.pend=[]
def link(o):G.s.collection.objects.link(o);return o
# ---------- cielo
sys.path.insert(0,AQUI)
def cielo(k,giro=0,fuerza=1,sol=4,niebla=None,exp=0,nit=1.2):
    import cielos;c=cielos.C[k];a=np.load(f'{SKY}/{k}.npy');H,W=a.shape[:2];im=bpy.data.images.new(k,W,H,float_buffer=True,alpha=False);im.colorspace_settings.name='Linear Rec.709'
    px=np.ones((H,W,4),np.float32);px[...,:3]=np.minimum(a[::-1],14);im.pixels.foreach_set(px.ravel());im.update()
    w=bpy.data.worlds.new('w');G.s.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes['Background'];t=n.nodes.new('ShaderNodeTexEnvironment');t.image=im;mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,-giro);tc=n.nodes.new('ShaderNodeTexCoord')
    n.links.new(tc.outputs['Generated'],mp.inputs[0]);n.links.new(mp.outputs[0],t.inputs[0]);n.links.new(t.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=fuerza;w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=512
    d=Matrix.Rotation(giro,3,'Z')@V(c[5]);G.sol=d;l=bpy.data.lights.new('sol','SUN');cs=c[6]/c[6].max();l.color=cs;l.energy=sol;l.angle=.012;o=link(bpy.data.objects.new('sol',l));o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y')
    fila=a[int(H*.488)]*fuerza;G.fog=(niebla or c[-1]*.5,tuple(float(x) for x in np.median(fila,0)));G.s.view_settings.exposure=exp
# ---------- materiales
def _fin(m,sh,fog=True):
    n=m.node_tree;out=next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL')
    if not fog:n.links.new(sh,out.inputs[0]);return m
    cd=n.nodes.new('ShaderNodeCameraData');a=n.nodes.new('ShaderNodeMath');a.operation='DIVIDE';a.inputs[1].default_value=-G.fog[0];e=n.nodes.new('ShaderNodeMath');e.operation='EXPONENT';r=n.nodes.new('ShaderNodeMath');r.operation='SUBTRACT';r.inputs[0].default_value=1
    n.links.new(cd.outputs['View Distance'],a.inputs[0]);n.links.new(a.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],r.inputs[1])
    em=n.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*G.fog[1],1);mx=n.nodes.new('ShaderNodeMixShader');n.links.new(r.outputs[0],mx.inputs[0]);n.links.new(sh,mx.inputs[1]);n.links.new(em.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],out.inputs[0]);return m
_mc={}
def mat(k,col,rough=.5,metal=0,var=.25,esc=1.5,bump=0,lineas=None,emi=0,under=None,coat=0):
    if k in _mc:return _mc[k][0]
    m=bpy.data.materials.new(k);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];L=n.links.new;b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat
    tc=n.nodes.new('ShaderNodeTexCoord');nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=esc;nz.inputs['Detail'].default_value=6;L(tc.outputs['Object'],nz.inputs['Vector'])
    mr=n.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=1-var;mr.inputs[4].default_value=1+var;L(nz.outputs[0],mr.inputs[0])
    def mul(c,f):
        q=n.nodes.new('ShaderNodeVectorMath');q.operation='SCALE';L(c,q.inputs[0]);L(f,q.inputs['Scale']);return q.outputs[0]
    rgb=n.nodes.new('ShaderNodeRGB');rgb.outputs[0].default_value=(*col,1);c=rgb.outputs[0]
    if under:
        se=n.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['Normal'],se.inputs[0]);mm=n.nodes.new('ShaderNodeMapRange');mm.inputs[1].default_value=-.45;mm.inputs[2].default_value=-.3;L(se.outputs[2],mm.inputs[0]);mi=n.nodes.new('ShaderNodeMix');mi.data_type='RGBA';L(mm.outputs[0],mi.inputs[0]);mi.inputs[6].default_value=(*under,1);mi.inputs[7].default_value=(*col,1);c=mi.outputs[2]
    c=mul(c,mr.outputs[0]);h=None
    if lineas:
        ax,ay,ju=lineas[:3];cx=n.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],cx.inputs[0]);cb=n.nodes.new('ShaderNodeCombineXYZ');sm=n.nodes.new('ShaderNodeMath');L(cx.outputs[1],sm.inputs[0]);L(cx.outputs[2],sm.inputs[1])
        if len(lineas)>3:L(cx.outputs[1],cb.inputs[0]);L(cx.outputs[0],cb.inputs[1])
        else:L(cx.outputs[0],cb.inputs[0]);L(sm.outputs[0],cb.inputs[1])
        br=n.nodes.new('ShaderNodeTexBrick');br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.86,.86,.86,1);br.inputs['Mortar'].default_value=(.35,.35,.35,1);br.inputs['Scale'].default_value=1;br.inputs['Mortar Size'].default_value=ju;br.inputs['Brick Width'].default_value=ax;br.inputs['Row Height'].default_value=ay;L(cb.outputs[0],br.inputs[0]);c=mul(c,br.outputs[0]);h=br.outputs[0]
    L(c,b.inputs['Base Color'])
    rr=n.nodes.new('ShaderNodeMapRange');rr.inputs[1].default_value=.3;rr.inputs[2].default_value=.7;rr.inputs[3].default_value=max(.03,rough-.1);rr.inputs[4].default_value=min(1,rough+.14);L(nz.outputs[0],rr.inputs[0]);L(rr.outputs[0],b.inputs['Roughness'])
    if bump or h:
        bp=n.nodes.new('ShaderNodeBump');bp.inputs['Distance'].default_value=bump or .01;bp.inputs['Strength'].default_value=.6;L(h if h else nz.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if emi:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=emi
    _fin(m,b.outputs[0]);_mc[k]=(m,G.s);return m
def olive():return mat('oliva',(.115,.112,.052),.5,0,.28,1.3,0,(1.35,.62,.012),under=(.30,.32,.33))
def gris(k='gris',c=(.17,.20,.23),l=(6,2.4,.05)):return mat(k,c,.55,0,.22,.35,0,l)
def vid():return mat('vidrio',(.02,.03,.035),.06,0,.1,1,coat=1)
def negro():return mat('negro',(.018,.018,.02),.6)
# ---------- constructor de mallas
class M:
    def __init__(s):s.v=[];s.f=[];s.m=[];s.sm=[];s.mats=[]
    def _m(s,m):
        if m not in s.mats:s.mats.append(m)
        return s.mats.index(m)
    def add(s,v,f,m,sm=False):
        b=len(s.v);s.v+=[tuple(p) for p in v];i=s._m(m)
        for q in f:s.f.append([b+x for x in q]);s.m.append(i);s.sm.append(sm)
    def loft(s,rings,m,cap=True,sm=True):
        n=len(rings[0]);v=[p for r in rings for p in r];f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rings)-1) for j in range(n)]
        if cap:f+=[tuple(range(n))[::-1],tuple((len(rings)-1)*n+j for j in range(n))]
        s.add(v,f,m,sm)
    def box(s,c,d,m,rz=0):
        co,si=math.cos(rz),math.sin(rz);v=[]
        for x in(-.5,.5):
            for y in(-.5,.5):
                for z in(-.5,.5):a,b=x*d[0],y*d[1];v.append((c[0]+a*co-b*si,c[1]+a*si+b*co,c[2]+z*d[2]))
        s.add(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
    def tube(s,a,b,r0,m,r1=None,n=8,sm=True):
        a,b=V(a),V(b);d=(b-a).normalized();u=d.orthogonal().normalized();w=d.cross(u);r1=r0 if r1 is None else r1
        s.loft([[p+(u*math.cos(k*2*pi/n)+w*math.sin(k*2*pi/n))*r for k in range(n)] for p,r in((a,r0),(b,r1))],m,True,sm)
    def ball(s,c,r,m,n=12,hz=0):
        r=(r,r,r) if not hasattr(r,'__len__') else r;R=[]
        for i in range(n//2+1):
            a=-pi/2+pi*i/(n//2)
            if hz and a<0:a=0
            R.append([(c[0]+r[0]*max(.001,math.cos(a))*math.cos(k*2*pi/n),c[1]+r[1]*max(.001,math.cos(a))*math.sin(k*2*pi/n),c[2]+r[2]*math.sin(a)) for k in range(n)])
        s.loft(R,m,False)
    def obj(s,name='o',col=None):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',s.sm)
        for m in s.mats:me.materials.append(m)
        me.update();return link(bpy.data.objects.new(name,me))
def ani(x,yc,zc,hw,hh,e=2.6,n=32,flat=0):
    r=[]
    for k in range(n):
        a=2*pi*k/n;c,s=math.cos(a),math.sin(a);y=abs(c)**(2/e)*hw*(1 if c>0 else -1);z=abs(s)**(2/e)*hh*(1 if s>0 else -1);r.append((x,yc+y,zc+max(z,-hh*(1-flat))))
    return r
def perfil(cx,ch,y,z,th,n=11,vert=False):# perfil alar; borde de ataque en +X
    r=[]
    T=lambda u:5*th*(.2969*u**.5-.126*u-.3516*u*u+.2843*u**3-.1015*u**4)
    us=[(1-math.cos(pi*i/(n-1)))/2 for i in range(n)]
    for u in us:r.append((u,T(u)))
    for u in us[::-1][1:-1]:r.append((u,-T(u)*.75 if not vert else -T(u)))
    return [(cx+ch*(.35-u),y+t*ch if vert else y,z if vert else z+t*ch) for u,t in r]
def copia(o,loc=(0,0,0),rot=(0,0,0),esc=1):
    e=bpy.data.objects.new('c',o.data);link(e);e.location=loc;e.rotation_euler=rot;e.scale=(esc,)*3 if not hasattr(esc,'__len__') else esc
    for h in o.children:
        c=copia(h,h.location,h.rotation_euler,h.scale);c.parent=e
        if h.animation_data:c.animation_data_create();c.animation_data.action=h.animation_data.action;c.animation_data.action_slot=h.animation_data.action_slot
    return e
def anim(o,fn,T,rot=True,pre=.2):
    n=int(T*G.fps)+2
    for f in range(-1,n+1):
        r=fn(f/G.fps);o.location=r[0];o.keyframe_insert('location',frame=f)
        if len(r)>1:
            o.rotation_euler=r[1];o.keyframe_insert('rotation_euler',frame=f)
        if len(r)>2:o.scale=r[2] if hasattr(r[2],'__len__') else (r[2],)*3;o.keyframe_insert('scale',frame=f)
def texto(s,tam,m,loc,rot,padre=None):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=tam;c.align_x='CENTER';c.align_y='CENTER';c.font=bpy.data.fonts.load(AQUI+'/../mont.ttf',check_existing=True);o=link(bpy.data.objects.new('t',c));o.data.materials.append(m);o.location=loc;o.rotation_euler=rot;o.parent=padre;return o
def camara(fn,T,lens=50,shake=.15,foco=None,fstop=2.8,roll=None):
    c=bpy.data.cameras.new('c');c.sensor_fit='HORIZONTAL';c.lens=lens;c.clip_end=90000;c.clip_start=.05;o=link(bpy.data.objects.new('cam',c));G.s.camera=o;o.rotation_mode='QUATERNION';pq=None
    if foco:c.dof.use_dof=True;c.dof.aperture_fstop=fstop;c.dof.focus_distance=foco
    for f in range(-1,int(T*G.fps)+3):
        t=f/G.fps;p,q=map(V,fn(t));q=q-p;sh=lambda k:noise.noise(V((t*1.7+k*9,k*3.3,.5)))*.7+noise.noise(V((t*6+k*9,k*3.3,4)))*.3
        a=q.to_track_quat('-Z','Y')@Euler((math.radians(shake*sh(1)*4),math.radians(shake*sh(2)*4),math.radians(shake*sh(3)*5)+(roll(t) if roll else 0))).to_quaternion()
        if pq and pq.dot(a)<0:a.negate()
        pq=a.copy();o.location=p;o.rotation_quaternion=a;o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion',frame=f)
    G.cam=o;return o
# ---------- avión B-25B
def estrella(y,c,r,eje='y',s=1,parent=None):
    a,b,k=mat('azul',(.012,.03,.10),.5),mat('blanco',(.62,.62,.58),.5),mat('rojo',(.45,.03,.03),.5);m=M()
    P=(lambda u,v,h:(c[0]+u,y+s*h,c[1]+v)) if eje=='y' else (lambda u,v,h:(c[0]+u,c[1]+v,y+s*h))
    def d(r,h,mt,st=0):
        n=40 if not st else 10;v=[P(0,0,h)]+[P(math.cos(q*2*pi/n+(pi/2 if eje=='y' else 0))*(r*(.382 if st and q%2 else 1)),math.sin(q*2*pi/n+(pi/2 if eje=='y' else 0))*(r*(.382 if st and q%2 else 1)),h) for q in range(n)];m.add(v,[(0,q+1,(q+1)%n+1) for q in range(n)],mt)
    d(r,0,a);d(r*.98,.006,b,1);d(r*.3,.012,k);o=m.obj('estrella');o.parent=parent;return o
def b25(tren=False,num='02344',helices=True,bomba=False):
    O,g,n=olive(),vid(),negro();me=mat('metal',(.35,.35,.36),.35,.9);m=M()
    S=[(-7.95,.62,.16,.18),(-7.6,.6,.3,.36),(-6.5,.5,.44,.6),(-4.5,.32,.6,.86),(-2,.14,.7,1.04),(.5,.05,.74,1.1),(3.2,.02,.74,1.1),(5,-.05,.72,1.02),(6,-.14,.68,.88)]
    m.loft([ani(x,0,z,w,h,3) for x,z,w,h in S],O)
    m.loft([ani(x,0,z,w,h,2.4) for x,z,w,h in[(6,-.14,.675,.87),(6.8,-.24,.6,.74),(7.5,-.34,.46,.55),(7.95,-.4,.28,.33),(8.12,-.42,.06,.07)]],g)
    for x,z,w,h in[(6.03,-.14,.685,.885),(6.8,-.24,.612,.752),(7.5,-.34,.472,.562)]:m.loft([ani(x+d,0,z,w,h,2.4) for d in(-.035,.035)],O,False)
    for a in range(8):
        k=a*pi/4;R=[(6,-.14,.685,.88),(6.8,-.24,.61,.75),(7.5,-.34,.47,.56),(7.95,-.4,.285,.335)]
        for p,q in zip(R,R[1:]):m.tube((p[0],p[2]*math.cos(k),p[1]+p[3]*math.sin(k)),(q[0],q[2]*math.cos(k),q[1]+q[3]*math.sin(k)),.022,O,n=5)
    # cabina
    CB=[(2.2,.86,.35,.18),(3.0,1.0,.58,.62),(4.0,1.0,.6,.64),(4.7,.86,.58,.42),(5.25,.74,.5,.12)];m.loft([ani(x,0,z,w,h,2.8) for x,z,w,h in CB],g)
    for x,z,w,h in CB[1:4]:m.loft([ani(x+d,0,z,w*1.015,h*1.02,2.8) for d in(-.04,.04)],O,False)
    for a in(.28,.5,.72):
        for p,q in zip(CB[1:],CB[2:]):m.tube((p[0],p[2]*math.cos(a*pi),p[1]+p[3]*math.sin(a*pi)),(q[0],q[2]*math.cos(a*pi),q[1]+q[3]*math.sin(a*pi)),.028,O,n=5)
    m.ball((-1.9,0,1.05),(.55,.5,.5),g,16,1);m.tube((-1.9,.18,1.3),(-.7,.18,1.42),.03,n);m.tube((-1.9,-.18,1.3),(-.7,-.18,1.42),.03,n)
    for s in(-1,1):
        W=[(.55,.6,3.9,.02,.17),(.5,3.0,3.45,.40,.16),(.42,5.2,2.8,.42,.15),(.3,8.2,2.05,.45,.13),(.22,9.7,1.6,.47,.12),(.05,10.2,.9,.48,.1),(-.02,10.32,.3,.48,.06)]
        m.loft([perfil(x,c,s*y,z,th) for x,y,c,z,th in W],O)
        N=[(-3.6,.05,.08,.1),(-2.6,.02,.42,.46),(-.6,-.12,.68,.78),(1.4,-.12,.74,.8),(2.6,-.1,.76,.78),(3.15,-.1,.74,.74),(3.4,-.1,.6,.6)]
        m.loft([ani(x,s*3.05,z,w,h,2.2) for x,z,w,h in N],O);m.loft([ani(3.36,s*3.05,-.1,.58,.58,2),ani(3.41,s*3.05,-.1,.56,.56,2)],n)
        m.loft([ani(x,s*3.05,-.1,r,r,2,16) for x,r in((3.3,.3),(3.62,.26),(3.85,.16),(4.0,.02))],me)
        for k in range(9):a=k*2*pi/9;m.tube((3.42,s*3.05+.36*math.cos(a),-.1+.36*math.sin(a)),(3.42,s*3.05+.54*math.cos(a),-.1+.54*math.sin(a)),.07,me,n=6)
        m.tube((2.3,s*3.05+s*.6,-.55),(1.7,s*3.05+s*.78,-.62),.09,n)
        m.loft([perfil(x,c,s*y,.98,th) for x,y,c,th in[(-6.9,.2,1.9,.11),(-6.95,3.4,1.65,.1)]],O)
        FI=[(-7.1,.02,.8),(-7.0,.4,1.5),(-7.0,1.1,1.75),(-7.1,1.8,1.6),(-7.25,2.25,1.1),(-7.35,2.42,.5)];m.loft([perfil(x,c,s*3.4,z,.09,vert=True) for x,z,c in FI],O)
        if tren:
            m.tube((1.0,s*3.05,-.6),(1.2,s*3.05,-2.25),.1,me);m.tube((1.2,s*2.86,-2.25),(1.2,s*3.24,-2.25),.6,n,n=20);m.tube((1.2,s*2.84,-2.25),(1.2,s*3.26,-2.25),.24,me,n=14);m.box((.2,s*3.45,-1.1),(1.6,.04,.8),O)
        for x in(-3.2,-4.9):m.box((x,s*.655 if x>-4 else s*.585,.42),(.5,.03,.36),g)
    if tren:m.tube((5.2,0,-.8),(5.35,0,-2.35),.08,me);m.tube((5.35,-.13,-2.4),(5.35,.13,-2.4),.44,n,n=20)
    if bomba:
        for s in(-1,1):m.box((.2,s*.62,-1.42),(2.6,.05,.75),O)
        m.box((.2,0,-1.085),(2.5,1.1,.05),n)
    o=m.obj('b25')
    for s in(-1,1):
        estrella(s*.665,(-3.95,.35),.0001,'y',s,o)
        q=estrella(s*.64,(-4.05,.38),.52,'y',s,o)
    estrella(.86,(.0,7.2),.72,'z',1,o);estrella(.31,(.0,-7.2),.72,'z',-1,o);am=mat('amarillo',(.62,.40,.04),.6)
    for s in(-1,1):texto(num,.36,am,(-7.15,s*3.505,1.25),(pi/2,0,0 if s<0 else pi),o)
    if helices:
        for s in(-1,1):h=helice();h.parent=o;h.location=(3.72,s*3.05,-.1)
    return o
def helice():
    m=bpy.data.materials.new('disco');m.use_nodes=True;n=m.node_tree;L=n.links.new;tc=n.nodes.new('ShaderNodeTexCoord');sp=n.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],sp.inputs[0])
    at=n.nodes.new('ShaderNodeMath');at.operation='ARCTAN2';L(sp.outputs[1],at.inputs[0]);L(sp.outputs[2],at.inputs[1]);mu=n.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=3;L(at.outputs[0],mu.inputs[0]);co=n.nodes.new('ShaderNodeMath');co.operation='COSINE';L(mu.outputs[0],co.inputs[0]);r=n.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=-1;r.inputs[2].default_value=1;r.inputs[3].default_value=.05;r.inputs[4].default_value=.42;r.interpolation_type='SMOOTHERSTEP';L(co.outputs[0],r.inputs[0])
    d=n.nodes['Principled BSDF'];d.inputs['Base Color'].default_value=(.05,.05,.05,1);d.inputs['Roughness'].default_value=.4;tr=n.nodes.new('ShaderNodeBsdfTransparent');mx=n.nodes.new('ShaderNodeMixShader');L(r.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(d.outputs[0],mx.inputs[2]);_fin(m,mx.outputs[0],False)
    q=M();n2=40;am=mat('punta',(.5,.33,.05),.5)
    q.add([(0,0,0)]+[(0,1.9*math.cos(k*2*pi/n2),1.9*math.sin(k*2*pi/n2)) for k in range(n2)],[(0,k+1,(k+1)%n2+1) for k in range(n2)],m);o=q.obj('helice');o.visible_shadow=False
    for f in(0,2000):o.rotation_euler=(f*2.3,0,0);o.keyframe_insert('rotation_euler',frame=f)
    return o
# ---------- barcos
def cascoB(m,mt,L,B,D,top,sheer=0,N=26,fino=2.2):
    R=[]
    for i in range(N):
        u=i/(N-1);x=(u-.5)*L;w=min(1,(1-u)**.62*1.9)*min(1,(u*5+.45));r=[]
        for j in range(9):
            v=j/8;hw=B/2*w*(v**(1/fino) if v>0 else 0);z=-D+(top+D+sheer*max(0,u-.6)**2*6)*v;xx=x+(v*L*.035 if u>.9 else 0)*(u-.9)*10;r.append((xx,hw,z))
        R.append(r+[(a,-b,c) for a,b,c in r[::-1]])
    m.loft(R,mt,True)
def mastil(m,mt,x,y,z,h,r=.35):
    for a in(0,2.1,4.2):m.tube((x+2.4*math.cos(a),y+2.4*math.sin(a),z),(x,y,z+h),r,mt,.12)
    m.tube((x,y-5,z+h*.8),(x,y+5,z+h*.8),.12,mt);m.tube((x,y-3,z+h*.95),(x,y+3,z+h*.95),.1,mt);m.tube((x,y,z+h),(x,y,z+h*1.25),.08,mt)
def portaaviones(aviones=15,gente=0,tren=True):
    g=gris();g2=gris('gris2',(.12,.145,.17));k=negro();d=mat('cubierta',(.155,.135,.115),.75,0,.3,.12,0,(9,.32,.018,1));w=mat('linea',(.6,.6,.56),.7);v=vid();m=M()
    cascoB(m,g,232,25,8,14,2);m.box((0,0,14.6),(236,24,1.6),g2);m.box((-2,0,16.9),(246,27,.7),d)
    m.loft([[(121+dx,y*sc,16.9+z) for y,z in((-13.4,-.35),(13.4,-.35),(13.4,.35),(-13.4,.35))] for dx,sc in((0,1),(4,.93),(6.5,.72))],d,True,False)
    for y in(-2.2,4.6):m.box((10,y,17.27),(222,.32,.02),w)
    for i in range(24):
        for s in(-1,1):
            m.box((-108+i*9.4,s*13.1,13.4),(.5,.5,6.4),g2)
            if i%3==1:m.box((-108+i*9.4,s*14.6,15.4),(6,2.6,.9),g);m.tube((-108+i*9.4,s*14.9,16),(-105.5+i*9.4,s*16.8,18),.12,k)
    for i in range(9):
        for s in(-1,1):m.box((-88+i*21,s*12.05,11.6),(11,.3,4),k)
    # isla a estribor (-Y)
    y=-11.2;m.box((8,y,20.6),(34,5.4,7),g);m.box((12,y,26),(20,4.8,4),g);m.box((17,y,29.6),(9,5.4,3.2),g);m.box((17.5,y,29.9),(8.2,5.6,.8),v);m.box((12,y,26.6),(18,5,.6),v)
    m.loft([ani(0,0,0,1,1)]*2,k) if 0 else None
    m.loft([[(x*1.0-3+px*8,y+py*2.5,z) for px,py in[(math.cos(a*pi/10),math.sin(a*pi/10)) for a in range(20)]] for x,z in((0,23),(0,34),(-.4,34.6))],g);m.loft([[(-3.4+px*7.4,y+py*2.1,34.62) for px,py in[(math.cos(a*pi/10),math.sin(a*pi/10)) for a in range(20)]]]*2,k)
    mastil(m,g,17,y,31,14);m.box((17,y,44),(3.4,.3,3),k)
    for x in(28,-14):m.box((x,y,19.2),(6,5,3.6),g);m.tube((x,y,21.6),(x+(4 if x>0 else -4),y+.6,23.2),.16,k);m.tube((x,y,21.6),(x+(4 if x>0 else -4),y-.6,23.2),.16,k)
    for i in range(60):
        for s in(-1,1):m.tube((-118+i*4,s*15.8,15.9),(-118+i*4,s*15.8,17),.04,g,n=4)
    for s in(-1,1):
        for h in(16.5,17):m.tube((-118,s*15.8,h),(118,s*15.8,h),.035,g,n=4)
    o=m.obj('porta')
    if aviones:
        a=b25(tren);a.parent=o
        P=[(-28-(i//2)*14.5+(6 if i%2 else 0),5.2 if i%2 else -4.6,.12 if i%2 else -.12) for i in range(aviones)]
        for i,(x,yy,r) in enumerate(P):
            q=a if i==0 else copia(a);q.parent=o;q.location=(x,yy,20.1);q.rotation_euler=(0,.02,r)
    if gente:
        for i in range(gente):
            p=persona(i%4,random.random()*6);p.parent=o;p.location=(random.uniform(-20,95),random.choice((-1,1))*random.uniform(7,12.4),17.26);p.rotation_euler=(0,0,random.random()*6)
    return o
def acorazado():
    g=gris();g2=gris('gris2',(.12,.145,.17));d=mat('teca',(.24,.18,.11),.8,0,.25,.2,0,(9,.35,.03,1));k=negro();m=M();cascoB(m,g,180,30,8,7,3);m.box((-10,0,7.1),(140,24,.3),d)
    def torre(x,z,s):
        m.tube((x,0,z-2),(x,0,z),5.5,g,n=20);m.box((x,0,z+1.5),(11,10,3),g)
        for y in(-2.6,0,2.6):m.tube((x+s*5,y,z+1.6),(x+s*18,y,z+2.6),.5,g2)
    torre(52,9,1);torre(36,12.5,1);torre(-52,9,-1);torre(-36,12.5,-1);m.box((6,0,10.5),(44,17,7),g);m.box((14,0,16),(20,12,5),g);m.box((17,0,20.5),(11,10,4),g);m.box((17.3,0,21.4),(11,10.4,1),vid());m.loft([ani(0,0,0,1,1)]*0 or [[( -2+4*math.cos(a*pi/8),3.2*math.sin(a*pi/8),z) for a in range(16)] for z in(13,27)],g)
    for x in(16,-15):mastil(m,g,x,0,14 if x<0 else 22,26 if x<0 else 18,.5);m.box((x,0,40),(5,5,3),g)
    for i in range(6):
        for s in(-1,1):m.box((-12+i*7,s*9.5,11),(3,2.4,2.4),g2);m.tube((-12+i*7,s*10,11.3),(-11+i*7,s*14,12.5),.18,k)
    return m.obj('acorazado')
def crucero():
    g=gris();k=negro();m=M();cascoB(m,g,178,19,6,6.5,3)
    for x,z,s in((55,8,1),(42,11,1),(-52,8,-1)):
        m.box((x,0,z+1.2),(9,7,2.6),g)
        for y in(-1.7,0,1.7):m.tube((x+s*4,y,z+1.4),(x+s*13,y,z+2),.3,k)
    m.box((14,0,10.5),(34,11,7.5),g);m.box((21,0,16.5),(12,9,5),g);m.box((21.4,0,17.6),(12,9.2,.9),vid());m.box((-18,0,9),(26,11,5),g)
    for x in(5,-12):m.loft([[(x+3.6*math.cos(a*pi/8),2.5*math.sin(a*pi/8),z) for a in range(16)] for z in(10,24)],g)
    mastil(m,g,22,0,18,17);mastil(m,g,-24,0,11,20);return m.obj('crucero')
def pesquero():
    h=mat('maderab',(.10,.13,.14),.7,0,.35,.8,0,(5,.28,.03));w=mat('caseta',(.42,.40,.34),.7,0,.3,1.4,0,(1.2,.22,.02));k=negro();d=mat('tablas',(.2,.15,.09),.8,0,.3,1,0,(4,.25,.02,1));m=M();cascoB(m,h,27,5.6,2,2.6,1.5);m.box((-1,0,2.5),(21,4.4,.15),d);m.box((-4.5,0,4),(6,3,3),w);m.box((-2.6,0,6.2),(2.6,2.6,1.6),w);m.box((-1.6,0,6.4),(.8,2.65,.7),vid());m.tube((-6,0,5.4),(-6,0,8),.4,k);m.tube((6,0,2.4),(6.2,0,11),.14,d,.07);m.tube((-9.5,0,2.4),(-9.6,0,8.5),.11,d,.06);m.tube((6.2,0,11),(-9.6,0,8.5),.025,k,n=4);m.tube((6.2,0,11),(13,0,4.6),.025,k,n=4)
    for s in(-1,1):
        for i in range(12):m.tube((-10+i*1.8,s*2.3,2.6),(-10+i*1.8,s*2.3,3.5),.035,k,n=4)
        m.tube((-10,s*2.3,3.5),(10,s*1.8,3.5),.035,k,n=4)
    b=mat('blanco',(.62,.62,.58),.6);r=mat('rojo',(.45,.03,.03),.6);m.add([(-9.6,.02,8.3),(-11.6,.25,8.2),(-11.6,.25,7),(-9.6,.02,7.1)],[(0,1,2,3)],b)
    n=20;m.add([(-10.6+.38*math.cos(a*2*pi/n),.16+s,7.65+.38*math.sin(a*2*pi/n)) for s in(-.05,.06) for a in range(n)],[tuple(range(n)),tuple(range(n,2*n))],r);return m.obj('pesquero')
# ---------- gente: tipo 0 marinero azul,1 aviador,2 chaleco,3 caqui
def persona(t=0,fase=0,pose='pie',sombrero=None):
    sk=mat('piel',(.42,.26,.18),.6);R=[((.03,.045,.09),(.03,.045,.09)),((.10,.055,.03),(.16,.14,.09)),((.42,.24,.03),(.03,.045,.09)),((.22,.19,.11),(.2,.17,.1)),((.09,.13,.18),(.06,.06,.07)),((.2,.07,.06),(.06,.06,.07))][t%6];a=mat(f'ropa{t%6}',R[0],.85,0,.3,6);b=mat(f'pant{t%6}',R[1],.85,0,.3,6);k=negro();m=M();s=math.sin(fase)*(.55 if pose=='corre' else .06);z=.92
    if pose=='sentado':
        for q in(-1,1):m.tube((0,q*.11,.5),(.42,q*.13,.62),.09,b,.075);m.tube((.42,q*.13,.62),(.55,q*.13,.1),.075,b,.055);m.box((.62,q*.13,.05),(.27,.1,.1),k)
        m.loft([ani(0,0,0,.1,.1)]*0 or [[(x+.12*w*math.cos(c*pi/8),.19*w*math.sin(c*pi/8),h) for c in range(16)] for h,w,x in((.42,.95,0),(.62,1,.02),(.88,1.12,.1),(1.02,.9,.15),(1.08,.4,.17))],a)
        for q in(-1,1):m.tube((.12,q*.22,.98),(.3,q*.27,.72),.06,a,.05);m.tube((.3,q*.27,.72),(.5,q*.08,.68),.05,a,.04)
        hx,hz=.25,1.2
    else:
        for q in(-1,1):
            x=q*s;m.tube((0,q*.1,z),(x*.55+.04,q*.11,.5),.092,b,.075);m.tube((x*.55+.04,q*.11,.5),(x,q*.11,.1),.075,b,.055);m.box((x+.05,q*.11,.05),(.27,.1,.1),k)
        l=.12 if pose=='corre' else 0;m.loft([[(l*(h-.9)+.12*w*math.cos(c*pi/8),.19*w*math.sin(c*pi/8),h) for c in range(16)] for h,w in((.86,.95),(1.05,.96),(1.3,1.13),(1.44,.95),(1.5,.42))],a)
        for q in(-1,1):
            x=-q*s;e=(x*.45,q*.29,1.16);m.tube((l*.5,q*.22,1.42),e,.06,a,.05)
            if pose=='binos':m.tube((0,q*.22,1.42),(.18,q*.3,1.3),.06,a,.05);m.tube((.18,q*.3,1.3),(.2,q*.06,1.6),.05,a,.035)
            elif pose=='brazos':m.tube((0,q*.22,1.42),(.02,q*.42,1.66),.06,a,.05);m.tube((.02,q*.42,1.66),(0,q*.36,1.95),.05,a,.035)
            else:m.tube(e,(x*.45+.14+abs(s)*.1,q*.24,.98 if pose!='corre' else 1.2),.05,a,.035)
        if pose=='binos':m.box((.26,0,1.63),(.16,.14,.07),k)
        hx,hz=l*.7,1.66
    m.tube((hx,0,hz-.2),(hx,0,hz-.05),.055,sk);m.ball((hx+.01,0,hz),(.1,.082,.125),sk,14)
    if sombrero=='paja':m.loft([[(hx+r*math.cos(c*pi/8),r*math.sin(c*pi/8),hz+h) for c in range(16)] for r,h in((.3,.02),(.12,.14),(.01,.22))],mat('paja',(.45,.32,.13),.8))
    elif t%6==1:m.ball((hx-.012,0,hz+.012),(.112,.096,.132),mat('cuero',(.07,.035,.018),.5),14,0) if 0 else m.ball((hx-.02,0,hz+.02),(.108,.094,.128),mat('cuero',(.07,.035,.018),.5),14);m.box((hx+.075,0,hz+.045),(.05,.13,.045),k) if t%6==1 else None
    elif t%6 in(0,2):m.loft([[(hx+.1*math.cos(c*pi/8),.09*math.sin(c*pi/8),hz+h) for c in range(16)] for h in(.07,.15)],mat('blanco',(.62,.62,.58),.6))
    else:m.ball((hx-.01,0,hz+.03),(.105,.09,.12),mat('pelo',(.015,.012,.01),.6),12) if t%6>3 else m.loft([[(hx+r*math.cos(c*pi/8),r*math.sin(c*pi/8)*.85,hz+h) for c in range(16)] for r,h in((.11,.06),(.16,.13),(.05,.17))],a)
    return m.obj('persona')
# ---------- mar
def mar(T,ola=1.2,viento=12,tile=160,n=9,col=(.012,.035,.045),espuma=1,centro=(0,0),res=13,corto=.4,vel=1):
    G.s.cycles.samples=min(G.s.cycles.samples,6);me=bpy.data.meshes.new('mar');src=bpy.data.objects.new('mar',me);co=bpy.data.collections.new('mar');co.objects.link(src);o=src.modifiers.new('o','OCEAN');o.geometry_mode='GENERATE';o.resolution=o.viewport_resolution=res;o.spatial_size=tile;o.size=1;o.wave_scale=ola;o.choppiness=1.1;o.wind_velocity=viento;o.wave_scale_min=.02;o.wave_alignment=.35;o.depth=300;o.random_seed=4;o.use_foam=True;o.foam_layer_name='espuma';o.foam_coverage=.05*espuma
    for f in(0,int(T*G.fps)+4):o.time=3+f/G.fps*vel;o.keyframe_insert('time',frame=f)
    m=bpy.data.materials.new('agua');m.use_nodes=True;nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.09;b.inputs['IOR'].default_value=1.33
    tc=nt.nodes.new('ShaderNodeNewGeometry');z=nt.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=corto;z.inputs['Detail'].default_value=4;z.inputs['Roughness'].default_value=.62;L(tc.outputs['Position'],z.inputs[0]);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.55;bp.inputs['Strength'].default_value=.5;L(z.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='espuma';mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.05;mr.inputs[2].default_value=.7;mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';z2=nt.nodes.new('ShaderNodeTexNoise');z2.inputs['Scale'].default_value=1.4;z2.inputs['Detail'].default_value=4;L(tc.outputs['Position'],z2.inputs[0]);r2=nt.nodes.new('ShaderNodeMapRange');r2.inputs[1].default_value=.42;r2.inputs[2].default_value=.62;L(z2.outputs[0],r2.inputs[0]);L(at.outputs['Fac'],mr.inputs[0]);L(mr.outputs[0],mu.inputs[0]);L(r2.outputs[0],mu.inputs[1])
    d=nt.nodes.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.7,.75,.77,1);mx=nt.nodes.new('ShaderNodeMixShader');L(mu.outputs[0],mx.inputs[0]);L(b.outputs[0],mx.inputs[1]);L(d.outputs[0],mx.inputs[2]);_fin(m,mx.outputs[0]);me.materials.append(m)
    # el modificador genera la malla; el material se hereda del hueco 0
    for i in range(n):
        for j in range(n):
            e=bpy.data.objects.new('t',None);e.instance_type='COLLECTION';e.instance_collection=co;link(e);e.location=(centro[0]+(i-(n-1)/2)*tile,centro[1]+(j-(n-1)/2)*tile,0)
    q=M();R=60000;r=n*tile/2-8;cx,cy=centro;v=[(cx-R,cy-R,-ola*.6),(cx+R,cy-R,-ola*.6),(cx+R,cy+R,-ola*.6),(cx-R,cy+R,-ola*.6),(cx-r,cy-r,-ola*.6),(cx+r,cy-r,-ola*.6),(cx+r,cy+r,-ola*.6),(cx-r,cy+r,-ola*.6)];q.add(v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m);q.obj('lejos');G.agua=m;return m
# ---------- humo, fuego, espuma: láminas que miran a la cámara
def _puffs():
    if G.puffs:return G.puffs
    p=SKY+'/puffs.npy'
    if not os.path.exists(p):
        import cielos;N=192;A=np.zeros((6,N,N,4),np.float32)
        for k in range(6):
            H=np.zeros((N,N))
            for j in range(N):
                for i in range(N):
                    x,y=(i/N-.5)*2,(j/N-.5)*2;r=math.hypot(x,y);f=0;a=.55;q=2.1
                    for o in range(5):f+=a*(1-cielos.wor(x*q+k*9,y*q,k*3.7+o));a*=.5;q*=2.05
                    H[j,i]=(1-r**1.6)*.95+(f-.52)*1.05
            al=np.clip(H*1.7-.12,0,1);al=al*al*(3-2*al);gy,gx=np.gradient(H*N*.12);l=np.clip(.58+(-gx*.35+gy*-.55)*.16+H*.18,.12,1.3);A[k,...,0]=l;A[k,...,1]=np.clip(H,0,1.5);A[k,...,3]=al
        np.save(p,A)
    A=np.load(p);G.puffs=[]
    for k in range(6):
        im=bpy.data.images.new(f'p{k}',A.shape[2],A.shape[1],float_buffer=True,alpha=True);im.colorspace_settings.name='Non-Color';im.alpha_mode='CHANNEL_PACKED';im.pixels.foreach_set(A[k].ravel());im.pack();G.puffs.append(im)
    return G.puffs
def lam(k,tipo,col,fuerza=1):
    key=f'l{k}{tipo}{col}{fuerza}'
    if key in _mc:return _mc[key][0]
    m=bpy.data.materials.new(key[:50]);m.use_nodes=True;n=m.node_tree;L=n.links.new;t=n.nodes.new('ShaderNodeTexImage');t.image=_puffs()[k];oi=n.nodes.new('ShaderNodeObjectInfo');s=n.nodes.new('ShaderNodeSeparateColor');L(t.outputs[0],s.inputs[0]);em=n.nodes.new('ShaderNodeEmission')
    if tipo=='fuego':
        r=n.nodes.new('ShaderNodeValToRGB');c=r.color_ramp;c.elements[0].position=.12;c.elements[0].color=(.25,.02,.0,1);c.elements[1].position=.95;c.elements[1].color=(1,.75,.3,1);e=c.elements.new(.45);e.color=(1,.22,.02,1);L(s.outputs[1],r.inputs[0]);L(r.outputs[0],em.inputs[0]);q=n.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=9*fuerza;L(s.outputs[1],q.inputs[0]);L(q.outputs[0],em.inputs[1])
    else:
        q=n.nodes.new('ShaderNodeVectorMath');q.operation='SCALE';q.inputs[0].default_value=col;L(s.outputs[0],q.inputs['Scale']);L(q.outputs[0],em.inputs[0]);em.inputs[1].default_value=fuerza
    a=n.nodes.new('ShaderNodeMath');a.operation='MULTIPLY';L(t.outputs[1],a.inputs[0]);L(oi.outputs['Alpha'],a.inputs[1]);tr=n.nodes.new('ShaderNodeBsdfTransparent');mx=n.nodes.new('ShaderNodeMixShader');L(a.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(em.outputs[0],mx.inputs[2]);_fin(m,mx.outputs[0],False);_mc[key]=(m,G.s);return m
def puff(T,fn,tipo='humo',col=(.05,.05,.055),fuerza=1,k=None):
    """fn(t)->(pos,tamaño,alfa)"""
    k=random.randrange(6) if k is None else k;a=random.random()*6.28;c,s=math.cos(a)*.5,math.sin(a)*.5;me=bpy.data.meshes.new('p');Q=[(-c+s,-s-c),(c+s,s-c),(c-s,s+c),(-c-s,-s+c)];me.from_pydata([(x*1.0,y*1.0,0) for x,y in Q],[],[(0,1,2,3)]);uv=me.uv_layers.new();uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]);me.materials.append(lam(k,tipo,col,fuerza));o=link(bpy.data.objects.new('p',me));q=o.constraints.new('COPY_ROTATION');G.pend.append(q)
    o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=tipo=='fuego'
    for f in range(-1,int(T*G.fps)+3):
        p,z,al=fn(f/G.fps);o.location=p;o.scale=(z,z,z);o.color=(1,1,1,max(0,min(1,al)))
        for d in('location','scale','color'):o.keyframe_insert(d,frame=f)
    return o
def columna(T,base,alto=120,ancho=14,n=16,vel=.12,viento=(.35,.1),col=(.05,.05,.055),alfa=.95,fuego=0,mueve=None):
    b=V(base)
    for i in range(n):
        r=[random.uniform(-1,1) for _ in range(3)];p0=i/n
        def fn(t,p0=p0,r=r):
            k=(p0+t*vel)%1;w=ancho*(.45+2.2*k**.8);q=b+(mueve(t) if mueve else V())
            return q+V((viento[0]*alto*k**1.4+r[0]*w*.35,viento[1]*alto*k**1.4+r[1]*w*.35,alto*k+r[2]*w*.15)),w*(1.5+.3*r[2]),alfa*min(1,k*9)*min(1,(1-k)*2.2)
        puff(T,fn,col=col)
    for i in range(fuego):
        r=[random.uniform(-1,1) for _ in range(3)];ph=random.random()
        def ff(t,r=r,ph=ph):
            k=(ph+t*1.1)%1;return b+(mueve(t) if mueve else V())+V((r[0]*ancho*.6+ancho*.2*k,r[1]*ancho*.6,ancho*(.1+1.1*k))),ancho*(1.1-.6*k),(1-k)**.8*min(1,k*8)
        puff(T,ff,'fuego')
def explosion(T,t0,p,r=10,humo=True,n=11):
    p=V(p)
    for i in range(n):
        d=V((random.gauss(0,1),random.gauss(0,1),abs(random.gauss(0,1))+.25)).normalized()*random.uniform(.3,1);z=random.uniform(.6,1.1)
        puff(T,lambda t,d=d,z=z:(p+d*r*1.1*(1-math.exp(-max(0,t-t0)*4)),r*z*(.35+1.5*(1-math.exp(-max(0,t-t0)*6))),0 if t<t0 else math.exp(-(t-t0)*3.2)),'fuego')
    if humo:
        for i in range(10):
            d=V((random.gauss(0,1),random.gauss(0,1),abs(random.gauss(0,1))+.3)).normalized()*random.uniform(.3,1)
            puff(T,lambda t,d=d:(p+d*r*(1-math.exp(-max(0,t-t0)*2.4))*1.6+V((0,0,r*.7*max(0,t-t0))),r*(.5+1.9*(1-math.exp(-max(0,t-t0)*2))),0 if t<t0+.08 else .9*min(1,(t-t0)*4)*math.exp(-(t-t0)*.35)),col=(.05,.045,.045))
    l=bpy.data.lights.new('e','POINT');l.color=(1,.5,.2);l.shadow_soft_size=r*.3;o=link(bpy.data.objects.new('e',l));o.location=p+V((0,0,r*.7))
    for f in range(-1,int(T*G.fps)+3):t=f/G.fps;l.energy=0 if t<t0 else r*r*2600*math.exp(-(t-t0)*4);l.keyframe_insert('energy',frame=f)
def rocio(T,p,n=16,r=5,alto=7,col=(.75,.8,.84),mueve=None,dirx=-1,vel=1.):
    p=V(p);n=int(n*1.8)
    for i in range(n):
        a=random.random();s=random.choice((-1,1));h=random.uniform(.5,1.1)
        def fn(t,a=a,s=s,h=h):
            k=(a+t*vel*.9)%1;return p+(mueve(t) if mueve else V())+V((dirx*r*1.8*k,s*r*(.25+k),alto*h*4*k*(1-k)*.8)),r*(.16+.75*k)*(.6+.8*a),.5*(1-k)**.8*min(1,k*8)
        puff(T,fn,'espuma',col)
def nubecitas(T,n,area,tam=(60,160),col=(.85,.88,.92),alfa=.7,vel=V((0,0,0))):
    for i in range(n):
        q=V([random.uniform(a,b) for a,b in area]);z=random.uniform(*tam);puff(T,lambda t,q=q,z=z:(q+vel*t,z,alfa),'nube',col)
def estela(largo,ancho,x0=0,mueve=None,T=1):
    m=bpy.data.materials.new('estela');m.use_nodes=True;n=m.node_tree;L=n.links.new;tc=n.nodes.new('ShaderNodeTexCoord');z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=.35;z.inputs['Detail'].default_value=9;z.inputs['Roughness'].default_value=.7;L(tc.outputs['Object'],z.inputs[0]);uv=n.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['UV'],uv.inputs[0])
    ms=n.nodes.new('ShaderNodeMath');ms.operation='MULTIPLY_ADD';ms.inputs[1].default_value=-.55;ms.inputs[2].default_value=.62;L(uv.outputs[0],ms.inputs[0]);r=n.nodes.new('ShaderNodeMath');r.operation='SUBTRACT';L(ms.outputs[0],r.inputs[0]);iv=n.nodes.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1.02;L(z.outputs[0],iv.inputs[1]);L(iv.outputs[0],r.inputs[1]);g=n.nodes.new('ShaderNodeMapRange');g.inputs[1].default_value=-.03;g.inputs[2].default_value=.14;L(r.outputs[0],g.inputs[0])
    d=n.nodes['Principled BSDF'];d.inputs['Base Color'].default_value=(.75,.8,.82,1);d.inputs['Roughness'].default_value=.9;tr=n.nodes.new('ShaderNodeBsdfTransparent');mx=n.nodes.new('ShaderNodeMixShader');L(g.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(d.outputs[0],mx.inputs[2]);_fin(m,mx.outputs[0])
    me=bpy.data.meshes.new('e');N=24;v=[];f=[];u=[]
    for i in range(N+1):
        k=i/N;w=ancho*(.5+.9*k)
        for s in(-1,1):v.append((x0-largo*k,s*w,1.1))
    f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N)];me.from_pydata(v,[],f);uvl=me.uv_layers.new()
    for q in me.polygons:
        for li,vi in zip(q.loop_indices,q.vertices):uvl.data[li].uv=((vi//2)/N,vi%2)
    me.materials.append(m);return link(bpy.data.objects.new('estela',me))
# ---------- tierra
def terreno(fn,ext,n,m):
    xs=np.linspace(ext[0],ext[1],n);ys=np.linspace(ext[2],ext[3],n);v=[(x,y,fn(x,y)) for x in xs for y in ys];f=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)];me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(m);me.update();return link(bpy.data.objects.new('t',me))
def monte(x,y,s=1,h=1):
    p=V((x*s,y*s,3.1));return h*(noise.ridged_multi_fractal(p,1.15,2.1,5,1,2.,noise_basis='PERLIN_ORIGINAL')*.55+noise.noise(p*.35)*.7)
def casa(kind=0,k=0):
    m=M();P=[(.42,.36,.26),(.30,.23,.16),(.36,.34,.30)][k%3];w=mat(f'pared{k%3}',P,.85,0,.3,1.2,0,(1.8,2.6,.05));r=mat(f'teja{k%2}',[(.075,.085,.10),(.10,.085,.08)][k%2],.7,0,.3,2,0,(.6,.35,.05));v=mat('venta',(.05,.06,.07),.2)
    a,b,h=random.uniform(5,8),random.uniform(4,6),random.choice((3,3,5.6));m.box((0,0,h/2),(a*2,b*2,h),w);t=h+b*.62;e=.9;m.add([(-a-e,-b-e,h-.4),(a+e,-b-e,h-.4),(a+e,b+e,h-.4),(-a-e,b+e,h-.4),(-a,0,t),(a,0,t)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],r)
    for s in(-1,1):
        for x in(-.55,0,.55):m.box((x*a*1.1,s*(b+.02),1.6),(a*.4,.1,1.5),v)
    return m.obj('casa')
def edificio(k):
    m=M();w=mat(f'conc{k%3}',[(.36,.33,.29),(.28,.25,.22),(.40,.36,.30)][k%3],.8,0,.25,.4);v=mat('venta',(.05,.06,.07),.2);a,b,n=random.uniform(9,17),random.uniform(8,14),random.randint(3,8);h=n*3.7;m.box((0,0,h/2),(a*2,b*2,h),w);m.box((0,0,h+.5),(a*2+.8,b*2+.8,1),w);m.box((a*.3,0,h+2),(5,5,3),w)
    for i in range(n):
        for s in(-1,1):
            for q in range(int(a/2)):m.box((-a+2+q*4,s*b,i*3.7+2.1),(2.2,.2,1.9),v)
            for q in range(int(b/2)):m.box((s*a,-b+2+q*4,i*3.7+2.1),(.2,2.2,1.9),v)
    return m.obj('ed')
def fabrica():
    m=M();w=mat('ladri',(.21,.11,.08),.85,0,.3,.5);r=mat('techof',(.12,.12,.13),.6,0,.3,.6);v=mat('venta',(.05,.06,.07),.2);m.box((0,0,5),(70,34,10),w)
    for i in range(7):x=-35+i*10;m.add([(x,-17,10),(x+10,-17,10),(x+10,17,10),(x,17,10),(x,-17,14.5),(x,17,14.5)],[(4,1,2,5),(0,1,4),(3,5,2),(0,4,5,3)],r)
    for i in range(9):m.box((-31+i*7.7,-17,5),(4,.3,4.5),v)
    for x,y in((-20,22),(12,24)):m.tube((x,y,0),(x,y,46),2.4,w,1.5,18)
    return m.obj('fab')
def paracaidas(p=1):
    m=M();c=mat('seda',(.62,.58,.48),.8,0,.12,2);R=[];N=48
    for i in range(9):
        a=i/8*pi*.52;R.append([((2.9-.16*(j%4==0))*math.sin(a+.02)*math.cos(j*2*pi/N),(2.9-.16*(j%4==0))*math.sin(a+.02)*math.sin(j*2*pi/N),6+2.1*math.cos(a)) for j in range(N)])
    m.loft(R,c,False);k=negro()
    for j in range(12):a=j*pi/6;m.tube((2.85*math.cos(a),2.85*math.sin(a),5.9),(.12*math.cos(a),.2*math.sin(a),1.55),.012,k,n=3)
    o=m.obj('para');h=persona(1,1,'brazos');h.parent=o;return o
def interp(a,b,k):k=max(0,min(1,k));k=k*k*(3-2*k);return V(a).lerp(V(b),k)
def render(carpeta,T,solo=None):
    for q in G.pend:q.target=G.cam
    n=int(round(T*G.fps));os.makedirs(carpeta,exist_ok=True);G.s.frame_start=0;G.s.frame_end=n
    for f in(solo if solo is not None else range(n+1)):
        p=f'{carpeta}/{f:04d}.jpg'
        if os.path.exists(p) and solo is None:continue
        G.s.frame_set(f);G.s.render.filepath=p;bpy.ops.render.render(write_still=True)
