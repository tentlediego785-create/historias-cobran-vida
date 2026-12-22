import bpy,math
from frutas import *
def preparar(mu=8,W=1080,H=1920):
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    if 'cycles' not in bpy.context.preferences.addons:bpy.ops.preferences.addon_enable(module='cycles')
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=mu;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=1;c.transmission_bounces=1;c.transparent_max_bounces=6;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=3;c.sample_clamp_direct=12;c.seed=1
    s.render.use_persistent_data=True;s.render.resolution_x=W;s.render.resolution_y=H;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.image_settings.compression=5
    s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.exposure=.1
    d=bpy.data.cameras.new('cam');o=bpy.data.objects.new('cam',d);s.collection.objects.link(o);s.camera=o
    w=bpy.data.worlds.new('w');s.world=w
    if not w.node_tree:w.use_nodes=True
    return s
_l={}
def luz(n,loc,mira,tam,e,col):
    if n not in _l:
        d=bpy.data.lights.new(n,'AREA');o=bpy.data.objects.new(n,d);bpy.context.scene.collection.objects.link(o);_l[n]=o
    o=_l[n];o.data.size=tam;o.data.energy=e;o.data.color=lin(col);o.location=loc;o.rotation_euler=(Vector(mira)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def luces(modo,c=(0,0,1.4)):
    x,y,z=c;b=next(n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND')
    M=dict(boda=('#ffe6cf',.42,'#fff0dc',330,'#ffc78a',420,'#ffd0de',80),puerta=('#d8c0ff',.32,'#ffd9b0',300,'#bcd4ff',800,'#c9a0ff',110),refri=('#a8d4ff',.6,'#d9efff',330,'#7fc4ff',500,'#9fd0ff',110),misterio=('#a0a4ff',.24,'#ffdcc0',290,'#9fb0ff',650,'#8a78ff',70))[modo]
    b.inputs[0].default_value=(*lin(M[0]),1);b.inputs[1].default_value=M[1]
    luz('k',(x-3.2,y-4.2,z+3),(x,y,z),2.6,M[3],M[2]);luz('r',(x+3,y+3.4,z+2.8),(x,y,z),1.8,M[5],M[4]);luz('f',(x+4,y-3.5,z+.2),(x,y,z),3.5,M[7],M[6])

# ---------- decorados: cada uno mira hacia +Y, el centro esta en (0,0)
def caja(n,tam,loc,m,par,rot=(0,0,0),b=.02):
    a,c,d=[k/2 for k in tam];V=[(x,y,z) for x in(-a,a) for y in(-c,c) for z in(-d,d)];F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=malla(n,V,F,m,par,loc=loc,smooth=False);o.rotation_euler=rot
    if b:q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=2
    return o
def madera(n,col,esc=6):
    m=mat(n,col,.55,bump=.25,bs=esc)
    if 'x' not in m:
        m['x']=1;nt=m.node_tree;b=nt.nodes['Principled BSDF'];c=nt.nodes.new('ShaderNodeTexCoord');p=nt.nodes.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(1,14,14);t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2;t.inputs['Detail'].default_value=6;r=nt.nodes.new('ShaderNodeValToRGB');k=lin(col);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(*[v*.45 for v in k],1);r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=(*[min(1,v*1.25) for v in k],1)
        nt.links.new(c.outputs['Object'],p.inputs[0]);nt.links.new(p.outputs[0],t.inputs[0]);nt.links.new(t.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return m
def grupo(n):
    o=bpy.data.objects.new(n,None);bpy.context.scene.collection.objects.link(o);return o
FR=[('#ff8a14',.24),('#a4cf2c',.19),('#e02828',.23),('#ffd42a',.2),('#6d2a86',.17),('#ff6a3c',.22)]
def frutita(k,loc,g,r=None):
    c,q=FR[k%len(FR)];r=r or q;return bola('fr',(r,r,r*.95),mat('fr%d'%(k%len(FR)),c,.35,coat=.4,bump=.15,bs=60),g,loc)
def cajon(loc,g,rd,w=1.3,h=.6,d=.8,rot=0,lleno=True):
    e=grupo('cj');e.parent=g;e.location=loc;e.rotation_euler=(0,0,rot);m=madera('mad%d'%rd.randint(0,2),['#c98f52','#b67a40','#d9a565'][rd.randint(0,2)]) if 0 else madera('mad','#c98f52')
    for i in range(3):
        for y in(-d/2,d/2):caja('t',(w,.04,h*.27),(0,y,h*(.17+.33*i)),m,e)
        for x in(-w/2,w/2):caja('t',(.04,d,h*.27),(x,0,h*(.17+.33*i)),m,e)
    for x in(-w/2+.05,w/2-.05):
        for y in(-d/2+.05,d/2-.05):caja('t',(.08,.08,h),(x,y,h/2),m,e)
    if lleno:
        k=rd.randint(0,5);r=FR[k][1]*.8
        for i in range(int(w/r/1.9)):
            for j in range(max(1,int(d/r/1.9))):frutita(k,(-w/2+r*1.15+i*r*1.9,-d/2+r*1.15+j*r*1.9,h-.02+rd.uniform(-.03,.06)),e,r)
    return e
def invitado(k,loc,g,rot=pi):
    # publico: fruta redonda con ojos
    e=grupo('inv');e.parent=g;e.location=loc;e.rotation_euler=(0,0,rot);r=[.5,.44,.52,.46,.42,.5][k%6];frutita(k,(0,0,r),e,r)
    for sg in(-1,1):
        bola('oj',.13,mat('ojb','#ffffff',.1,coat=1),e,(sg*.17,-r*.84,r*1.2));bola('pu',(.07,.04,.07),mat('ojn','#0a0808',.1,coat=1),e,(sg*.17,-r*.84-.105,r*1.2))
    bola('bo',(.09,.04,.1),mat('bint','#3a0508',.6),e,(0,-r*.95,r*.72));bola('rm',(.02,.02,.09),mat('ramaM','#5a3b1c',.7),e,(0,0,r*2));V,F=hoja(.3,.09,(0,0,r*1.95),k,1.2,.8);malla('h',V,F,mat('hojaM','#2f7f2d',.35,coat=.3),e);return e
def vela(loc,g,h=.5):
    bola('v',(.06,.06,h/2),mat('cera','#fff1d6',.5,sss=0),g,(loc[0],loc[1],loc[2]+h/2));bola('ll',(.035,.035,.09),mat('llama','#ffb347',emit=16),g,(loc[0],loc[1],loc[2]+h+.09))
def flor(loc,g,k,r=.13):
    L=[esfera((r*.55,r*.55,r*.4),8,10)]
    for i in range(6):
        a=2*pi*i/6;v,f=esfera((r*.5,r*.42,r*.5),7,9);L.append(([Vector(p)+Vector((r*.75*math.cos(a),0,r*.75*math.sin(a))) for p in v],f))
    junta('flor',L,mat('fl%d'%(k%4),['#ffffff','#ff9dbb','#ff4f7d','#ffe0a0'][k%4],.6),g).location=loc
def guirnalda(P,g,rd,n=26,r=.13):
    P=np.array(P,float)
    for i in range(n):
        t=i/(n-1)*(len(P)-1);k=min(int(t),len(P)-2);p=P[k]+(P[k+1]-P[k])*(t-k);V,F=hoja(.34,.1,(0,0,0),rd.random()*6,.8,rd.uniform(-.5,.9));malla('h',V,F,mat('hojaF','#3f9a2b',.45,coat=.2),g,loc=p);flor((p[0]+rd.uniform(-.05,.05),p[1]-.08,p[2]+rd.uniform(-.05,.05)),g,i,r*rd.uniform(.8,1.25))
def foquitos(P0,P1,cae,g,n=14):
    for i in range(n):
        t=i/(n-1);p=[P0[j]+(P1[j]-P0[j])*t for j in range(3)];p[2]-=cae*4*t*(1-t);bola('fq',.05,mat('foco','#ffcf80',emit=11),g,p)
    tubo('cab',[[P0[j]+(P1[j]-P0[j])*t-(cae*4*t*(1-t) if j==2 else 0) for j in range(3)] for t in np.linspace(0,1,20)],.012,mat('negro','#0a0708',.4),g,6)
def vitral(loc,g,R=1.5):
    # ventana redonda: rodaja de naranja que brilla
    e=grupo('vit');e.parent=g;e.location=loc
    tubo('aro',[(R*1.06*math.cos(a),0,R*1.06*math.sin(a)) for a in np.arange(60)*2*pi/60],.11,madera('mad2','#7a4a24'),e,10,True)
    def disco(r0,r1,a0,a1,m,y):
        A=np.linspace(a0,a1,24);V=[(r0*math.cos((a0+a1)/2),y,r0*math.sin((a0+a1)/2))]+[(r1*math.cos(a),y,r1*math.sin(a)) for a in A];malla('d',V,[(0,i,i+1) for i in range(1,24)],m,e,smooth=False)
    bola('ds',(R,.02,R),mat('vA','#ff7a10',emit=1.1),e,(0,.06,0));bola('ds2',(R*.9,.02,R*.9),mat('vB','#fff0cc',emit=1.3),e,(0,.03,0))
    for i in range(10):a=2*pi*i/10;disco(R*.1,R*.83,a+.05,a+2*pi/10-.05,mat('vC%d'%(i%2),['#ff9a1e','#ffb53a'][i%2],emit=1.5),-.02)
def suelo(g,col='#a86c3c',n=16,L=16):
    m=madera('piso',col,8)
    for i in range(n):
        o=caja('s',(L,.62,.1),((i-n/2)*.64,-1,-.05),m,g,(0,0,pi/2),.012)
def boda():
    g=grupo('boda');rd=random.Random(1);suelo(g);mu=mat('muro','#d9b48c',.8,bump=.35,bs=5);caja('m',(14,.2,9),(0,4.2,4.4),mu,g,b=0)
    caja('alf',(1.9,9,.03),(0,-1.2,.02),mat('alfombra','#b3122e',.9,sheen=.6,bump=.3,bs=60),g);caja('tar',(5.4,2.6,.22),(0,2.2,.11),madera('mad2','#7a4a24'),g)
    vitral((0,4.0,4.5),g,1.45)
    for sg in(-1,1):
        for i in range(6):cajon((sg*2.75,3.2,i*.74),g,rd,1.35,.68,.9,rd.uniform(-.1,.1))
        for i in range(3):cajon((sg*4.2,2.9,i*.74),g,rd,1.35,.68,.9,rd.uniform(-.1,.1))
        guirnalda([(sg*2.1,2.65,.5),(sg*2.15,2.65,3),(sg*2.0,2.75,4.6),(sg*1.2,2.8,5.9),(0,2.8,6.45)],g,rd,30,.14)
        for i in range(4):vela((sg*(1.55+.22*i),2.55,.22),g,.55+.28*((i*7)%3))
        for f in range(3):
            y=-1.7-f*1.5;caja('ban',(2.3,.35,.1),(sg*2.45,y,.5),madera('mad2','#7a4a24'),g);caja('ban',(2.3,.08,.5),(sg*2.45,y-.25,.8),madera('mad2','#7a4a24'),g)
            for i in range(3):invitado(rd.randint(0,5),(sg*(2.05+.78*i),y,.4),g,pi+sg*.35)
    for z,c in((6.3,.7),(5.6,.9)):foquitos((-5,1.5,z),(5,1.5,z),c,g,22)
    return g
def puerta(ab=1):
    g=grupo('puerta');rd=random.Random(2);suelo(g);mu=mat('muro2','#c79a78',.85,bump=.35,bs=5)
    for sg in(-1,1):
        caja('m',(5,.3,9),(sg*4.05,3.2,4.4),mu,g,b=0);e=grupo('hoja');e.parent=g;e.location=(sg*1.55,3.05,0);e.rotation_euler=(0,0,sg*-1.25*ab if ab else 0)
        for i in range(4):caja('tb',(.38,.09,4.2),(-sg*(.2+.385*i),0,2.1),madera('mad2','#7a4a24'),e)
        for z in(.7,3.4):caja('tb',(1.5,.13,.16),(-sg*.78,-.03,z),mat('hierro','#22201f',.4,metal=.8),e)
        for i in range(4):cajon((sg*2.9,2.3,i*.74),g,rd,1.35,.68,.9,rd.uniform(-.1,.1))
        guirnalda([(sg*1.75,2.9,.6),(sg*1.8,2.9,3.6),(sg*1.2,2.9,4.6),(0,2.9,4.9)],g,rd,20,.13)
        for f in range(2):
            y=-.6-f*1.7
            for i in range(3):invitado(rd.randint(0,5),(sg*(1.95+.8*i),y,.35),g,sg*-.5+(0 if 1 else pi))
    caja('m',(3.1,.3,4.5),(0,3.2,6.45),mu,g,b=0);caja('luz',(9,.05,9),(0,6.5,3),mat('cielo','#ffe9c8',emit=2.6),g,b=0)
    caja('alf',(1.9,9,.03),(0,-1.0,.02),mat('alfombra','#b3122e',.9,sheen=.6,bump=.3,bs=60),g);foquitos((-4,1.6,5.6),(4,1.6,5.6),.7,g,18);return g
def refri():
    g=grupo('refri');w=mat('refriB','#eef6fb',.25,coat=.5);caja('f',(6,.1,7),(0,2.6,3),w,g)
    for sg in(-1,1):caja('l',(.1,5,7),(sg*2.9,.4,3),w,g)
    caja('piso',(9,16,.1),(0,-4,-.05),w,g);v=mat('vidrio','#cfeaf5',.05,alpha=.45,coat=1);rd=random.Random(4)
    for z in(2.95,4.35):
        caja('es',(5.7,1.5,.05),(0,1.8,z),v,g);caja('bo',(5.7,.06,.09),(0,1.05,z),mat('metal','#c9d6de',.2,metal=1),g)
    x=-2.4
    while x<2.5:
        for z in(2.98,4.38,.02):
            k=rd.randint(0,4)
            if k==0:
                caja('leche',(.42,.42,.8),(x,1.7,z+.4),mat('leche','#ffffff',.4),g);caja('fra',(.43,.43,.26),(x,1.7,z+.36),mat('azulL','#2b7de0',.4),g);caja('tp',(.42,.06,.18),(x,1.7,z+.88),mat('leche','#ffffff',.4),g)
            elif k==1:
                for i in range(2):
                    for j in range(2):bola('huevo',(.12,.12,.16),mat('huevo%d'%(i%2),['#f3d9bd','#ffffff'][i%2],.5),g,(x-.13+.27*i,1.4+.27*j,z+.16))
            elif k==2:bola('fras',(.21,.21,.3),mat('merm','#c2183c',.1,coat=1),g,(x,1.7,z+.3));bola('tap',(.2,.2,.05),mat('oro','#ffc23d',.25,metal=1),g,(x,1.7,z+.6))
            elif k==3:
                V=[(0,0,0),(.55,-.2,0),(.55,.2,0),(0,0,.4),(.55,-.2,.4),(.55,.2,.4)];malla('queso',V,[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],mat('queso','#ffc83a',.5),g,loc=(x-.25,1.5,z),smooth=False)
            else:frutita(rd.randint(0,5),(x,1.6,z+.24),g,.25)
        x+=.62
    for sg in(-1,1):
        for i in range(3):caja('hielo',(.4,.4,.4),(sg*(1.5+.45*(i%2)),.6-.45*(i//2),.2+.4*(i==2)),mat('hielo','#d5f0ff',.06,alpha=.6,coat=1),g,(0,0,rd.random()))
    caja('foco',(2.4,.6,.06),(0,1,6.1),mat('focoR','#e6f6ff',emit=7),g);return g
DEC=dict(boda=boda,puerta=puerta,refri=refri)
