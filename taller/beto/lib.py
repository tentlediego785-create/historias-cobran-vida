import bpy,bmesh,math,random,os
from mathutils import Vector as V,Matrix,Quaternion,Euler
bpy.ops.wm.read_factory_settings(use_empty=True)
SC=bpy.context.scene;FONT=bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'negra.ttf'))
COL={};CUR=[None]
def coleccion(n):
    if n not in COL:
        COL[n]=bpy.data.collections.new(n);SC.collection.children.link(COL[n])
    CUR[0]=COL[n]
def rgb(h):
    f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
MAT={}
def mat(h,ro=.42,me=0,em=0,al=1,coat=.0,tex=None,esc=8,h2=None,bump=0,sub=0):
    k=(h,ro,me,em,al,coat,tex,esc,h2,bump)
    if k in MAT:return MAT[k]
    m=bpy.data.materials.new(h);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=rgb(h);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me
    b.inputs['Coat Weight'].default_value=coat
    if em:b.inputs['Emission Color'].default_value=rgb(h);b.inputs['Emission Strength'].default_value=em
    if al<1:b.inputs['Alpha'].default_value=al;m.surface_render_method='BLENDED'
    if tex:
        co=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');l.new(co.outputs['Object'],mp.inputs[0])
        ra=n.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].color=rgb(h);ra.color_ramp.elements[1].color=rgb(h2 or h)
        if tex=='ruido':
            t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=esc;t.inputs['Detail'].default_value=5;ra.color_ramp.elements[0].position=.35;ra.color_ramp.elements[1].position=.65
        if tex=='madera':
            t=n.new('ShaderNodeTexNoise');mp.inputs['Scale'].default_value=(1,.06,1) if esc>0 else (1,1,.06);t.inputs['Scale'].default_value=abs(esc);t.inputs['Detail'].default_value=3;ra.color_ramp.elements[0].position=.35;ra.color_ramp.elements[1].position=.65
        if tex=='ajedrez':
            t=n.new('ShaderNodeTexChecker');t.inputs['Scale'].default_value=esc;ra.color_ramp.interpolation='CONSTANT';ra.color_ramp.elements[1].position=.5
        if tex=='rayas':
            t=n.new('ShaderNodeTexWave');t.inputs['Scale'].default_value=esc;t.bands_direction='DIAGONAL' if h2 is None else 'X';ra.color_ramp.elements[0].position=.45;ra.color_ramp.elements[1].position=.55
        if tex=='ladrillo':
            t=n.new('ShaderNodeTexBrick');t.inputs['Scale'].default_value=esc;t.inputs['Color1'].default_value=rgb(h);t.inputs['Color2'].default_value=rgb(h2);t.inputs['Mortar'].default_value=rgb('2b211f');mp.inputs['Rotation'].default_value=(math.pi/2,0,0)
        l.new(mp.outputs[0],t.inputs['Vector'])
        if tex=='ladrillo':l.new(t.outputs['Color'],b.inputs['Base Color'])
        else:
            l.new(t.outputs['Fac' if tex!='ajedrez' and 'Fac' in t.outputs else 1],ra.inputs[0]);l.new(ra.outputs[0],b.inputs['Base Color'])
        if bump:
            bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;l.new(t.outputs['Fac'] if 'Fac' in t.outputs else t.outputs[1],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    MAT[k]=m;return m
def obj(n,data,loc=(0,0,0),rot=(0,0,0),pa=None,m=None):
    o=bpy.data.objects.new(n,data);CUR[0].objects.link(o);o.location=loc;o.rotation_euler=rot
    if pa:o.parent=pa
    if m and data is not None:data.materials.append(m)
    return o
def vacio(loc=(0,0,0),pa=None,rot=(0,0,0)):return obj('v',None,loc,rot,pa)
def malla(bm,n='m',liso=True):
    me=bpy.data.meshes.new(n);bm.normal_update();bm.to_mesh(me);bm.free()
    if liso:me.shade_smooth()
    return me
def caja(sz,loc=(0,0,0),m=None,bev=.02,pa=None,rot=(0,0,0),seg=3,top=1.,topy=None):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    ty=top if topy is None else topy
    for v in bm.verts:
        k=v.co.z>0;v.co=V((v.co.x*sz[0]*(top if k else 1),v.co.y*sz[1]*(ty if k else 1),v.co.z*sz[2]))
    if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(sz)*.49),segments=seg,profile=.5,affect='EDGES')
    me=malla(bm)
    if bev:
        o=obj('c',me,loc,rot,pa,m);q=o.modifiers.new('n','WEIGHTED_NORMAL');q.keep_sharp=False;return o
    me.shade_flat();return obj('c',me,loc,rot,pa,m)
def torno(prof,loc=(0,0,0),m=None,pa=None,rot=(0,0,0),seg=28,esc=(1,1,1),ondas=0):
    bm=bmesh.new();R=[]
    for r,z in prof:
        if r<1e-5:R.append([bm.verts.new((0,0,z))])
        else:R.append([bm.verts.new((r*math.cos(a)*esc[0]*(1+ondas*math.cos(a*9)),r*math.sin(a)*esc[1]*(1+ondas*math.cos(a*9)),z*esc[2])) for a in[2*math.pi*i/seg for i in range(seg)]])
    for A,B in zip(R,R[1:]):
        for i in range(seg):
            j=(i+1)%seg
            f=[A[i%len(A)],A[j%len(A)],B[j%len(B)],B[i%len(B)]];g=[]
            for v in f:
                if v not in g:g.append(v)
            if len(g)>2:bm.faces.new(g)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);return obj('t',malla(bm),loc,rot,pa,m)
def capsula(r,l,m=None,r2=None,loc=(0,0,0),pa=None,rot=(0,0,0),anillos=0,seg=20):
    r2=r2 or r;p=[(r*math.sin(a),-r*math.cos(a)) for a in[math.pi/2*i/6 for i in range(6)]]
    if anillos:
        for i in range(anillos*6+1):
            u=i/(anillos*6);p.append(((r+(r2-r)*u)*(1+.09*abs(math.sin(math.pi*anillos*u))),l*u))
    else:p+=[(r,0),(r2,l)]
    p+=[(r2*math.cos(a),l+r2*math.sin(a)) for a in[math.pi/2*i/6 for i in range(1,7)]];p[-1]=(0,l+r2);p[0]=(0,-r)
    return torno(p,loc,m,pa,rot,seg)
def esfera(r,loc=(0,0,0),m=None,pa=None,esc=(1,1,1),rot=(0,0,0)):
    return torno([(r*math.sin(math.pi*i/16),-r*math.cos(math.pi*i/16)) for i in range(17)],loc,m,pa,rot,28,esc)
def cil(r,h,loc=(0,0,0),m=None,pa=None,rot=(0,0,0),r2=None,b=.01,seg=28):
    r2=r if r2 is None else r2;b=min(b,r*.4,h*.4);return torno([(0,-h/2),(r-b,-h/2),(r,-h/2+b),(r2,h/2-b),(max(r2-b,0.0001),h/2),(0,h/2)],loc,m,pa,rot,seg)
def dona(R,r,loc=(0,0,0),m=None,pa=None,rot=(0,0,0),seg=32):
    return torno([(R+r*math.cos(a),r*math.sin(a)) for a in[2*math.pi*i/12 for i in range(13)]],loc,m,pa,rot,seg)
def tubo(pts,r,m=None,pa=None,loc=(0,0,0),rot=(0,0,0),rs=None):
    c=bpy.data.curves.new('k','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;c.use_fill_caps=True
    s=c.splines.new('POLY' if len(pts)<3 else 'NURBS');s.points.add(len(pts)-1)
    for i,(q,p) in enumerate(zip(s.points,pts)):q.co=(*p,1);q.radius=rs[i] if rs else 1
    if len(pts)>2:s.use_endpoint_u=True;s.order_u=3;s.resolution_u=4
    return obj('k',c,loc,rot,pa,m)
def texto(t,tam,loc,m,rot=(math.pi/2,0,0),pa=None,ex=.01,al='CENTER'):
    c=bpy.data.curves.new('x','FONT');c.body=t;c.size=tam;c.font=FONT;c.extrude=ex;c.align_x=al;c.align_y='CENTER';c.resolution_u=4
    return obj('x',c,loc,rot,pa,m)
def luz(tipo,loc,e,h='ffffff',tam=1,mira=None,ang=60,sombra=True,pa=None):
    d=bpy.data.lights.new('l',tipo);d.energy=e;d.color=rgb(h)[:3]
    if tipo=='AREA':d.size=tam;d.shape='DISK'
    elif tipo in('POINT','SPOT'):d.shadow_soft_size=tam
    if tipo=='SPOT':d.spot_size=math.radians(ang);d.spot_blend=.6
    d.use_shadow=sombra;o=obj('l',d,loc,(0,0,0),pa)
    if mira:o.rotation_euler=(V(mira)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def mano(m,pose,lado):
    "dedos hacia +Z"
    h=vacio();caja((.13,.075,.13),(0,0,.045),m,.035,h)
    for i in range(4):
        x=-.048+i*.032;largo=[.05,.062,.058,.045][i]
        if pose=='punta' and i==(0 if lado>0 else 3):capsula(.018,.12,m,loc=(x,0,.1),pa=h)
        elif pose in('puno','punta'):capsula(.018,.04,m,loc=(x,-.03,.105),pa=h,rot=(math.pi*.62,0,0))
        else:
            capsula(.0175,largo*.8,m,loc=(x,0,.1),pa=h,rot=(.25,0,0));capsula(.0165,largo*.6,m,loc=(x,-.25*largo*.8,.1+largo*.8),pa=h,rot=(.75,0,0))
    capsula(.02,.055,m,loc=(-lado*.062,-.012,.04),pa=h,rot=(.35,-lado*.55,0));return h
def visible(o,v):
    o.hide_render=not v
    for c in o.children:visible(c,v)
def ik(a,b,l1,l2,polo):
    d=b-a;L=min(d.length,(l1+l2)*.999);d.normalize();b=a+d*L;x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(l1*l1-x*x,0))
    p=(polo-d*polo.dot(d)).normalized();return a+d*x+p*h,b
