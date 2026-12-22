# modelos del corto 2: submarino, corbeta, hidroavión, botellas, calzoncillos, gente con chaleco
from lib3d import *
import lib3d as B
from cuerpo import persona,tela
TI=[None]
_puff0=B.puff
def puff(T,fn,tipo='humo',col=(.05,.05,.055),fuerza=1,k=None): # de noche la espuma va más oscura y azul
    if tipo=='espuma' and TI[0]:col=tuple(round(a*b,3) for a,b in zip(col,TI[0]))
    return _puff0(T,fn,tipo,col,fuerza,k)
B.puff=puff
def noche(T,giro=0,ola=1.3,exp=1.7,n=9,esp=.7,sol=2.2,niebla=2600,centro=(0,0),vel=1,viento=12):
    TI[0]=(.36,.46,.60);cielo('noche',giro,1.25,sol,niebla=niebla,exp=exp);mar(T,ola,viento,n=n,espuma=esp,col=(.006,.018,.028),centro=centro,vel=vel)
def submarino():
    g=gris('sub',(.105,.12,.13),(4,.9,.03));k=negro();d=mat('cubsub',(.06,.058,.052),.8,0,.3,.6,0,(9,.16,.025,1));m=M();R=[]
    for i in range(30):
        u=i/29;x=-33+66*u;w=max(.03,math.sin(pi*min(1,max(0,u*1.02)))**.55);w=w*(1 if u<.8 else 1-(u-.8)*1.6);h=2.5+(u>.75)*(u-.75)*3.2;R.append([(x,3.05*w*(abs(math.cos(a))**.8)*(1 if math.cos(a)>0 else -1),-1.3+h*math.sin(a)*(1 if math.sin(a)>0 else 1.05)) for a in[q*2*pi/22 for q in range(22)]])
    m.loft(R,g)
    D=[(-32.5,.3,1.15),(-27,1.1,1.25),(-15,1.75,1.35),(0,1.95,1.4),(14,1.8,1.45),(24,1.2,1.8),(31,.5,2.35),(33.3,.08,2.55)]
    m.loft([[(x,-w,z-1.1),(x,w,z-1.1),(x,w,z),(x,-w,z)] for x,w,z in D],g,True,False);m.loft([[(x,-w*.94,z),(x,w*.94,z),(x,w*.94,z+.05),(x,-w*.94,z+.05)] for x,w,z in D],d,True,False)
    for i in range(26):
        for s in(-1,1):m.box((-20+i*1.6,s*1.86,.95),(.8,.12,.28),k)
    ov=lambda rx,ry,z,x0=0:[(x0+rx*math.cos(a*2*pi/24)*(1 if math.cos(a*2*pi/24)>0 else 1.15),ry*math.sin(a*2*pi/24),z) for a in range(24)]
    m.loft([ov(2.3,1.25,1.3),ov(2.2,1.2,3.0),ov(2.35,1.35,3.15),ov(2.2,1.2,3.3),ov(2.25,1.25,4.5),ov(2.4,1.4,4.62),ov(2.2,1.2,4.62),ov(2.15,1.15,3.7)],g,True);m.tube((.7,0,3.6),(.7,0,6.6),.16,g);m.tube((-.2,0,3.6),(-.2,0,7.3),.12,g,.07);m.tube((.7,0,6.6),(.95,0,6.6),.13,k)
    m.box((-4.2,0,3.05),(3.4,2.3,.12),d);m.tube((-4.4,0,3.1),(-4.4,0,4.2),.13,k);m.tube((-4.4,0,4.2),(-6.4,0,4.6),.06,k)
    for a in range(9):an=pi/2+a*pi/8;x,y=-4.6+1.6*math.cos(an),1.15*math.sin(an);m.tube((x,y,3.1),(x,y,4.1),.03,g,n=5)
    for a in range(8):
        p,q=pi/2+a*pi/8,pi/2+(a+1)*pi/8
        for z in(3.6,4.1):m.tube((-4.6+1.6*math.cos(p),1.15*math.sin(p),z),(-4.6+1.6*math.cos(q),1.15*math.sin(q),z),.028,g,n=5)
    for i in range(9):m.tube((2.62,-.22,1.6+i*.34),(2.62,.22,1.6+i*.34),.025,k,n=5)
    for y in(-.22,.22):m.tube((2.62,y,1.4),(2.62,y,4.5),.025,k,n=5)
    m.tube((8.5,0,1.4),(8.5,0,2.3),.42,g,.3);m.box((8.6,0,2.6),(1.2,.7,.55),g);m.tube((9,0,2.7),(12.6,0,3.0),.12,k,.08)
    for y in(-1,1):m.tube((0,y*1.1,4.6),(33,y*.05,2.6),.018,k,n=4);m.tube((-6,y*1.1,4.1),(-32,y*.1,1.3),.018,k,n=4)
    return m.obj('sub')
def corbeta(num='K178'):
    g=mat('corb',(.33,.37,.39),.55,0,.22,.4,0,(4.5,1.5,.03));g2=mat('corb2',(.17,.23,.29),.55,0,.22,.4,0,(4.5,1.5,.03));k=negro();d=mat('cubc',(.12,.11,.10),.8,0,.3,.6,0,(5,.25,.02,1));m=M();cascoB(m,g,62,10,4,3.6,3.4,30,2.4);m.loft([[(x,-w,z),(x,w,z),(x,w,z+.12),(x,-w,z+.12)] for x,w,z in((-29.5,2.6,3.35),(-20,4.4,3.4),(6,4.75,3.45),(14,4.2,4.3),(22,2.6,5.6),(28,.9,6.9))],d,True,False)
    m.box((-2,0,5),(20,6.4,2.8),g);m.box((4,0,7.4),(7,6,2.2),g);m.box((4.6,0,9.4),(5,5.2,1.7),g2);m.box((4.9,0,9.6),(5,5.3,.6),vid());m.box((4.2,0,10.6),(5.6,6.6,.9),g)
    m.loft([[(-3+px*1.25,py*1.05,z) for px,py in[(math.cos(a*pi/9),math.sin(a*pi/9)) for a in range(18)]] for z in(6,12.6)],g2);m.loft([[(-3+px*1.3,py*1.1,z) for px,py in[(math.cos(a*pi/9),math.sin(a*pi/9)) for a in range(18)]] for z in(12,12.7)],k)
    m.tube((8.6,0,5),(8.8,0,19),.22,g,.1);m.tube((8.8,-1.8,16),(8.8,1.8,16),.06,k);m.tube((8.8,0,18.5),(-28,0,5),.02,k,n=4);m.tube((8.8,0,18.5),(29,0,7.4),.02,k,n=4)
    m.tube((16.5,0,4.6),(16.5,0,6.2),1.9,g,2.1,18);m.box((16.9,0,7.2),(2.4,2.4,1.7),g);m.tube((17.8,0,7.3),(22,0,8),.16,k,.11)
    for i in range(6):
        for y in(-2.4,2.4):m.tube((-27+i*1.5,y-.4,4),(-27+i*1.5,y+.4,4),.4,k,n=12)
    for s in(-1,1):
        for i in range(30):x=-29+i*1.9;z=3.5+max(0,(x-6)/62)*13.5*max(0,(x-6)/25)**.6;w=min(4.8,4.8*(1-max(0,(x-10))/21)**.7) if x<31 else .1;m.tube((x,s*w,z),(x,s*w,z+1.05),.03,g,n=4)
    o=m.obj('corb');n=mat('num',(.03,.04,.06),.6)
    for s in(-1,1):texto(num,1.9,n,(15.6,s*4.72,2.4),(pi/2-.12*0,0,(-.2 if s<0 else pi+.2)),o)
    b=mat('blanco',(.62,.62,.58),.6);q=M();q.add([(-28.5,0,8.8),(-31.5,.3,8.7),(-31.5,.3,7.1),(-28.5,0,7.1)],[(0,1,2,3)],b);q.tube((-28.5,0,4),(-28.4,0,9),.05,k);f=q.obj();f.parent=o;return o
def carguero():
    g=mat('carg',(.06,.065,.07),.6,0,.25,.3,0,(6,2,.05));b=mat('sup',(.22,.21,.19),.6,0,.2,.4);k=negro();m=M();cascoB(m,g,125,17,7,6,3);m.box((0,0,10),(20,14,8),b);m.box((3,0,15.4),(9,12,3),b);m.loft([[(-5+2*math.cos(a*pi/8),2*math.sin(a*pi/8),z) for a in range(16)] for z in(13,24)],k)
    for x in(-38,36):
        m.tube((x,0,6),(x,0,25),.4,b)
        for s in(-1,1):m.tube((x,0,8),(x+s*13,3,17),.2,b)
    return m.obj('carg')
def hidro():
    c=mat('pby',(.20,.25,.29),.5,0,.22,1,0,(1.5,.8,.015),under=(.45,.47,.48));k=negro();g=vid();m=M();m.loft([ani(x,0,z,w,h,2.5) for x,z,w,h in((-9.6,.9,.1,.15),(-8,.75,.45,.5),(-4,.2,1.1,1.05),(-1,-.1,1.5,1.45),(3,-.1,1.55,1.45),(6,0,1.35,1.3),(7.6,.1,.95,.95),(8.6,.15,.4,.45),(8.75,.15,.05,.05))],c);m.loft([ani(x,0,z,w,h,2.4) for x,z,w,h in((3.4,1.1,.7,.3),(4.2,1.3,.95,.65),(5.6,1.2,.85,.5),(6.2,1,.5,.2))],g)
    for s in(-1,1):m.ball((-3.6,s*.95,.65),(1.1,.75,.75),g,14)
    m.loft([ani(x,0,2.2,.5,1.3,2) for x in(-.9,1.4)],c)
    for s in(-1,1):
        m.loft([perfil(1.1,ch,s*y,3.45,.13) for y,ch in((0,4.6),(5.5,4.4),(12,3.2),(15.6,1.9),(15.85,.6))],c);m.loft([ani(x,s*2.9,3.35,w,w,2) for x,w in((-.6,.3),(1.4,.75),(3.2,.78),(3.6,.6))],c);h=helice();h.location=(3.95,s*2.9,3.35);h.parent=None;G.hs=getattr(G,'hs',[])+[h]
        for x in(-.4,1.6):m.tube((x,s*1.3,.7),(x,s*5.4,3.2),.09,c)
        m.loft([perfil(-8.2,ch,s*y,2.0,.1) for y,ch in((0,2.6),(4.2,1.5),(4.4,.6))],c)
    m.loft([perfil(-8.3,ch,0,z,.1,vert=True) for z,ch in((.7,4),(2.4,2.8),(4.2,2.1),(4.6,.9))],c);o=m.obj('pby')
    for h in G.hs:h.parent=o
    G.hs=[]
    for s in(-1,1):estrella(s*1.33,(-2.9,-.1),.0001,'y',s,o)
    return o
def calzones(esc=1):
    m=bpy.data.materials.new('calz');m.use_nodes=True;n=m.node_tree;L=n.links.new;b=n.nodes['Principled BSDF'];tc=n.nodes.new('ShaderNodeTexCoord');v=n.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=9.5;v.inputs['Randomness'].default_value=.45;L(tc.outputs['Object'],v.inputs['Vector']);c=n.nodes.new('ShaderNodeMath');c.operation='LESS_THAN';c.inputs[1].default_value=.27;L(v.outputs['Distance'],c.inputs[0]);x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';L(c.outputs[0],x.inputs[0]);x.inputs[6].default_value=(.82,.81,.77,1);x.inputs[7].default_value=(.62,.03,.03,1);L(x.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;B._fin(m,b.outputs[0]);q=M();N=36
    w=lambda a,z:.02*math.sin(a*5+z*20)+.012*math.sin(a*11-z*31)
    r=lambda rx,ry,z,y0=0,f=1:[((rx+f*w(a*2*pi/N,z))*math.cos(a*2*pi/N),y0+(ry+f*w(a*2*pi/N,z))*math.sin(a*2*pi/N),z) for a in range(N)]
    q.loft([r(.125,.19,.17,0,.25),r(.128,.193,.135,0,.25),r(.14,.215,.11),r(.155,.235,.02),r(.15,.24,-.06)],m,False)
    for s in(-1,1):q.loft([r(.145,.125,-.03,s*.115),r(.15,.135,-.14,s*.13),r(.165,.15,-.27,s*.145)],m,False)
    o=q.obj('calz');o.scale=(esc,)*3;return o
def botella():
    v=mat('vbot',(.05,.20,.13),.08,0,.1,1,coat=1);q=M();q.loft([[(r*math.cos(a*pi/8),r*math.sin(a*pi/8),z) for a in range(16)] for r,z in((.028,0),(.031,.02),(.029,.06),(.031,.11),(.02,.16),(.012,.2),(.014,.215))],v);q.loft([[(.0318*math.cos(a*pi/8),.0318*math.sin(a*pi/8),z) for a in range(16)] for z in(.085,.115)],mat('etiq',(.6,.05,.04),.6),False);q.tube((0,0,.212),(0,0,.224),.016,mat('metal',(.35,.35,.36),.35,.9));return q.obj('bot')
def gente(tipo,fase=0,pose='pie'):
    """hal (con calzones), hal2 (sin), art, marino, ale (submarinista), cap"""
    base={'hal':1,'hal2':1,'art':0,'marino':0,'ale':4,'cap':4}[tipo];p=persona(base,fase,pose,civil=tipo[:3]=='hal');me=p.data;sk=mat('piel',(.42,.26,.18),.6)
    if tipo in('hal','hal2'):
        me.materials[[i for i,x in enumerate(me.materials) if x.name.startswith('pant')][0]]=sk
        for i,x in enumerate(me.materials):
            if x.name.startswith('ropa'):me.materials[i]=tela('camisa',(.42,.41,.37))
    if tipo=='ale':me.materials[[i for i,x in enumerate(me.materials) if x.name.startswith('ropa')][0]]=tela('gris_al',(.10,.11,.115))
    q=M();l=.12 if pose=='corre' else 0;N=20;an=lambda w,h,rx=.135,ry=.2:[(l*(h-.9)+rx*w*math.cos(c*2*pi/N),ry*w*math.sin(c*2*pi/N),h) for c in range(N)]
    if tipo in('hal','hal2','art'):
        o=tela('chal',(.62,.27,.03),1.5)
        for h in(1.0,1.12,1.24,1.36):q.loft([an(1.02,h-.055),an(1.17,h-.03),an(1.17,h+.03),an(1.02,h+.055)],o,False)
        for s in(-1,1):[q.tube(u,v,.024,o,.024,10) for u,v in(((l*.45+.155,s*.10,1.36),(l*.6+.06,s*.105,1.515)),((l*.6+.06,s*.105,1.515),(l*.6-.05,s*.105,1.515)),((l*.6-.05,s*.105,1.515),(l*.45-.15,s*.10,1.36)))]
    if tipo=='hal2':q.loft([[(x+.010*math.sin(i*1.9+f),y+.010*math.cos(i*2.3),z-(.03*math.cos(i*4*pi/N) if e==3 else 0)) for i,(x,y,z) in enumerate(an(w,h))] for e,(w,h,f) in enumerate(((1.0,.98,0),(1.08,.90,0),(1.13,.80,1),(1.17,.70,1)))],tela('camisa',(.42,.41,.37)),False)
    if tipo=='hal':
        c=calzones();c.parent=p;c.location=(0,0,.835);c.scale=(1.06,1.06,1.05)
    if tipo=='cap':q.loft([[(.0+r*math.cos(c*pi/8),r*math.sin(c*pi/8),1.66+h) for c in range(16)] for r,h in((.11,.06),(.17,.13),(.05,.17))],mat('blanco',(.62,.62,.58),.6))
    if q.v:
        c=q.obj();c.parent=p
    return p
def reflector(p,hacia,T,e=60000,ang=.09,largo=160,fn=None,col=(.85,.92,1)):
    l=bpy.data.lights.new('ref','SPOT');l.energy=e;l.spot_size=ang*2;l.spot_blend=.5;l.color=col;l.shadow_soft_size=.3;o=link(bpy.data.objects.new('ref',l));m=bpy.data.materials.new('haz');m.use_nodes=True;n=m.node_tree;L=n.links.new;uv=n.nodes.new('ShaderNodeTexCoord');s=n.nodes.new('ShaderNodeSeparateXYZ');L(uv.outputs['Object'],s.inputs[0]);r=n.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=-largo;r.inputs[3].default_value=.065;r.inputs[4].default_value=0;L(s.outputs[2],r.inputs[0]);em=n.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*col,1);em.inputs[1].default_value=.55;tr=n.nodes.new('ShaderNodeBsdfTransparent');x=n.nodes.new('ShaderNodeMixShader');L(r.outputs[0],x.inputs[0]);L(tr.outputs[0],x.inputs[1]);L(em.outputs[0],x.inputs[2]);L(x.outputs[0],n.nodes['Material Output'].inputs[0])
    for k in(.45,.8):
        q=M();q.loft([[(R*math.cos(a*pi/12),R*math.sin(a*pi/12),-d) for a in range(24)] for R,d in((.35,0),(largo*math.tan(ang)*k,largo))],m,False);c=q.obj();c.parent=o;c.visible_shadow=False;c.visible_diffuse=False;c.visible_glossy=False
    q=M();q.ball((0,0,.1),.42,mat('foco',(1,1,1),.5,emi=25),12);c=q.obj();c.parent=o;c.visible_shadow=False
    F=fn or(lambda t:(V(p),V(hacia)))
    o.rotation_mode='QUATERNION'
    for f in range(-1,int(T*G.fps)+3):a,b=F(f/G.fps);o.location=a;o.rotation_quaternion=(V(b)-V(a)).to_track_quat('-Z','Y');o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion',frame=f)
    return o
def fogonazo(T,t0,p):
    p=V(p)
    for i in range(3):puff(T,lambda t,i=i:(p+V((.15*i,0,0)),.35-.08*i,1 if t0<=t<t0+.09 else 0),'fuego',fuerza=2.5)
    l=bpy.data.lights.new('fg','POINT');l.color=(1,.65,.3);l.shadow_soft_size=.15;o=link(bpy.data.objects.new('fg',l));o.location=p+V((0,0,.2))
    for f in range(-1,int(T*G.fps)+3):t=f/G.fps;l.energy=1500 if t0<=t<t0+.09 else 0;l.keyframe_insert('energy',frame=f)
def tromba(T,t0,p,h=26,r=6,col=(.32,.37,.42)):
    p=V(p)
    for i in range(20):
        a=random.random()*6.28;q=random.random();s=random.uniform(.5,1.1)
        def fn(t,a=a,q=q,s=s):
            u=max(0,t-t0);z=h*(.25+.75*q)*max(0,1-(1-min(2.2,u*1.7))**2);R=r*(.25+.5*u+.5*(1-q));return p+V((math.cos(a)*R*.6,math.sin(a)*R*.6,z)),r*s*(.55+.8*min(1,u)),0 if t<t0 else .85*min(1,u*9)*max(0,1-u/2.2)
        puff(T,fn,'espuma',col)
def bajo_agua(col=(.012,.075,.12),d=16,exp=.6):
    w=bpy.data.worlds.new('w');G.s.world=w;w.use_nodes=True;n=w.node_tree;L=n.links.new;tc=n.nodes.new('ShaderNodeTexCoord');s=n.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],s.inputs[0]);r=n.nodes.new('ShaderNodeValToRGB');e=r.color_ramp;e.elements[0].position=.25;e.elements[0].color=(col[0]*.25,col[1]*.25,col[2]*.35,1);e.elements[1].position=1;e.elements[1].color=(col[0]*9,col[1]*6,col[2]*5,1);k=e.elements.new(.52);k.color=(*col,1);a=n.nodes.new('ShaderNodeMapRange');a.inputs[1].default_value=-1;L(s.outputs[2],a.inputs[0]);L(a.outputs[0],r.inputs[0]);L(r.outputs[0],n.nodes['Background'].inputs[0]);G.fog=(d,col);G.s.view_settings.exposure=exp
    l=bpy.data.lights.new('sol','SUN');l.energy=2.2;l.color=(.55,.85,1);l.angle=.1;o=link(bpy.data.objects.new('sol',l));o.rotation_euler=(.25,.2,0)
def burbujas(T,p,n=30,r=.6,vel=1.2,tam=(.03,.12),alto=5,mueve=None):
    p=V(p)
    for i in range(n):
        a=random.random();x,y=random.uniform(-r,r),random.uniform(-r,r);z=random.uniform(*tam);puff(T,lambda t,a=a,x=x,y=y,z=z:(p+(mueve(t) if mueve else V())+V((x*(1+a)+.06*math.sin(t*5+x*9),y,((a+t*vel/alto)%1)*alto)),z,.75*min(1,(1-(a+t*vel/alto)%1)*5)),'espuma',(.35,.6,.7))
def sala(roja=1):
    w=bpy.data.worlds.new('w');G.s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.004,.006,.008,1);G.fog=(60,(.01,.015,.018));c=mat('mamparo',(.20,.215,.20),.55,0,.35,1.2,0,(1.4,.9,.02));k=negro();me=mat('metal',(.35,.35,.36),.35,.9);la=mat('laton',(.45,.28,.09),.35,.9,.3,4);r=mat('rojoV',(.42,.03,.02),.45);es=mat('esfera',(.62,.59,.48),.5);m=M();N=28
    m.loft([[(x,2.45*math.cos(a*2*pi/N),1.35+2.35*math.sin(a*2*pi/N)) for a in range(N)] for x in(-3,9)],c,False);m.box((3,0,-.05),(12,3.6,.1),mat('piso',(.08,.085,.085),.5,.6,.3,3,0,(.5,.5,.03,1)))
    for i in range(9):x=-2.6+i*1.4;m.loft([[(x+d,q*math.cos(a*2*pi/N),1.35+q*.96*math.sin(a*2*pi/N)) for a in range(N)] for d,q in((-.05,2.45),(-.05,2.3),(.05,2.3),(.05,2.45))],c,False)
    rr=random.Random(8)
    for i in range(16):a=rr.uniform(.1,.9)*pi;q=rr.uniform(2.05,2.25);m.tube((-3,q*math.cos(a),1.35+q*math.sin(a)*.95),(9,q*math.cos(a),1.35+q*math.sin(a)*.95),rr.uniform(.025,.075),rr.choice((la,me,c,k)))
    for s in(-1,1):
        for i in range(14):
            x,z=.5+(i%7)*.8,1.15+(i//7)*.62+rr.uniform(-.08,.08);q=rr.uniform(.13,.24);m.tube((x,s*2.0,z),(x,s*1.86,z),q,la,n=22);m.tube((x,s*1.87,z),(x,s*1.85,z),q*.86,es,n=22);an=rr.random()*6;m.tube((x,s*1.84,z),(x+q*.7*math.cos(an),s*1.84,z+q*.7*math.sin(an)),.008,k,n=4)
        for x in(1,2.7,4.6):
            for a in range(18):
                p,q=a*pi/9,(a+1)*pi/9;m.tube((x+.32*math.cos(p),s*1.6,.72+.32*math.sin(p)),(x+.32*math.cos(q),s*1.6,.72+.32*math.sin(q)),.028,r,n=6)
            for a in range(3):p=a*pi/3;m.tube((x-.32*math.cos(p),s*1.6,.72-.32*math.sin(p)),(x+.32*math.cos(p),s*1.6,.72+.32*math.sin(p)),.018,r,n=5)
            m.tube((x,s*1.6,.72),(x,s*2.1,.72),.03,me)
    m.tube((4.2,0,0),(4.2,0,3.6),.17,me,n=18)
    for y in(-.24,.24):m.tube((2.6,y,0),(2.6,y,3.8),.028,me)
    for i in range(12):m.tube((2.6,-.24,.25+i*.3),(2.6,.24,.25+i*.3),.02,me)
    m.box((8.4,0,1.4),(.1,5,5),c);m.obj('sala')
    for x,y,e,co in((1,0,26,(1,.62,.32)),(5.6,.4,40,(1,.12,.05) if roja else (1,.7,.4)),(7.6,-.6,18,(1,.62,.32))):l=bpy.data.lights.new('l','POINT');l.energy=e;l.color=co;l.shadow_soft_size=.08;o=link(bpy.data.objects.new('l',l));o.location=(x,y,2.95);q=M();q.ball((x,y,3.05),.07,mat('bomb%.2f'%co[1],co,.5,emi=12),10);b=q.obj();b.visible_shadow=False
def lamina(T,fz,L0=(-3,9,-2.6,2.6)):
    m=bpy.data.materials.new('inun');m.use_nodes=True;nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.012,.05,.06,1);b.inputs['Roughness'].default_value=.06;n=nt.nodes.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=2.4;n.inputs['Detail'].default_value=3;g=nt.nodes.new('ShaderNodeNewGeometry');L(g.outputs['Position'],n.inputs['Vector']);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.14;L(n.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);w=n.inputs['W']
    for f in(0,int(T*G.fps)+3):w.default_value=f/G.fps*1.6;w.keyframe_insert('default_value',frame=f)
    G.s.cycles.samples=min(G.s.cycles.samples,10);q=M();x0,x1,y0,y1=L0;q.add([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[(0,1,2,3)],m);o=q.obj();anim(o,lambda t:((0,0,fz(t)),),T);return o
