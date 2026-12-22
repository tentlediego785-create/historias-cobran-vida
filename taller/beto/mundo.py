from gente import *
R=random.Random(7);N=mat
LU={}
def mundo():
    w=bpy.data.worlds.new('w');SC.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;b=n['Background']
    co=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');ra=n.new('ShaderNodeValToRGB');l.new(co.outputs['Generated'],sp.inputs[0]);l.new(sp.outputs[2],ra.inputs[0]);l.new(ra.outputs[0],b.inputs[0])
    e=ra.color_ramp.elements;e[0].position=0;e[0].color=rgb('6a4a8c');e[1].position=.75;e[1].color=rgb('0a1238');x=ra.color_ramp.elements.new(.22);x.color=rgb('28337a');return b
def arbol(loc,h,semilla,m):
    r=random.Random(semilla)
    def rama(p,d,l,g,n):
        q=p+d*l;mid=p+d*l*.5+V((r.uniform(-.1,.1),r.uniform(-.1,.1),0))*l;tubo([p,mid,q],g,m,rs=[1,.85,.62])
        if n:
            for _ in range(3 if n>1 else 2):
                e=(d+V((r.uniform(-.9,.9),r.uniform(-.6,.6),r.uniform(-.1,.6)))).normalized();rama(q,e,l*r.uniform(.55,.75),g*.6,n-1)
    rama(V(loc),V((.05,0,1)),h,.16*h/2,3)
def farol(x,y,m,on):
    cil(.14,.3,(x,y,.15),m);cil(.05,3.6,(x,y,1.8),m);tubo([(x,y,3.5),(x,y,3.9),(x,y+.35,4.05),(x,y+.75,3.95)],.04,m);cil(.2,.16,(x,y+.8,3.92),m,r2=.08);esfera(.12,(x,y+.8,3.82),on)
def hacer():
    A={}
    # ---------------- PIZZERIA
    coleccion('pizzeria')
    caja((9,8,.1),(0,0,-.05),N('e8dcc4',.35,tex='ajedrez',esc=1.6,h2='a83226'),0)
    caja((9,.2,4.4),(0,3,2.1),N('a8503a',.75,tex='ladrillo',esc=2.6,h2='8c3d2c'),0);caja((.2,8,4.4),(-3.4,0,2.1),N('2f5d57',.6),0);caja((.2,8,4.4),(3.4,0,2.1),N('2f5d57',.6),0)
    cr=N('e9e2d2',.4);ma=N('8a5a34',.45,tex='madera',esc=9,h2='6b4022')
    ho=N('9c8f80',.8);torno([(1.15,0),(1.12,.5),(.95,.95),(.6,1.3),(0,1.42)],(-1.55,2.6,1.0),ho,esc=(1,.8,1));caja((2.5,1.5,1.0),(-1.55,2.5,.5),N('7a3a2a',.75,tex='ladrillo',esc=4,h2='94503a'),.03)
    fu=N('ff8a2a',em=9);torno([(0,-.03),(.46,-.03),(.46,.03),(0,.03)],(-1.55,1.74,1.42),fu,rot=(math.pi/2,0,0),esc=(1,.72,1));dona(.5,.09,(-1.55,1.72,1.42),N('5c4a40',.8),rot=(math.pi/2,0,0)).scale=(1,.76,1)
    caja((7,.7,1.05),(0,1.0,.5),N('d8c7a4',.5),.04);caja((7.1,.85,.08),(0,1.0,1.06),ma,.03)
    for i in range(5):caja((.62,.62,.07),(2.1+.02*(i%2),1.0,1.14+i*.075),N('e6d3ac' if i%2 else 'ded0b0',.7),.012,rot=(0,0,.06*(i%3-1)))
    for i in range(3):cil(.1,.32,(-.45+i*.27,1.05,1.26),[N('c9241c',.3),N('e8b52e',.3),N('5b8c3a',.3)][i],r2=.07);
    caja((2.3,.08,1.2),(1.35,2.86,2.65),N('1c1a1a',.7),.03);caja((2.4,.06,1.3),(1.35,2.89,2.65),ma,.03)
    wt=N('fff3dc',em=.8);texto('MENÚ',.24,(1.35,2.80,3.05),N('ffb52e',em=1.5))
    for i,x in enumerate(['PEPERONI  $120','HAWAIANA  $130','SIN QUESO  ???']):texto(x,.14,(1.35,2.80,2.75-i*.22),wt)
    texto('PIZZA',.62,(-1.5,2.84,3.35),N('ff3a4a',em=7),ex=.02);tubo([(-2.7,2.82,2.98),(-1.5,2.82,2.88),(-.3,2.82,2.98)],.022,N('2ee6ff',em=6))
    for x in(-1.6,.4,2.3):
        cil(.012,1.3,(x,.9,3.65),N('1a1a1a',.6));torno([(.04,.2),(.12,.15),(.28,-.02),(.27,-.03),(.1,.1),(0,.12)],(x,.9,2.95),N('2a7a6a',.3,coat=.5));esfera(.075,(x,.9,2.95),N('ffdf9a',em=14))
    caja((9,8,.1),(0,0,4.2),N('4a3a34',.8),0)
    LU['pizzeria']=[luz('AREA',(-1.7,-4.2,2.15),130,'ffe0b8',.35,(0,-.5,1.5)),luz('AREA',(2.8,1.6,2.6),75,'2ad8e6',1,(0,-.4,1.5),sombra=False),luz('AREA',(-2.4,1.5,2.0),90,'ff6a2a',1,(0,-.4,1.5),sombra=False),luz('POINT',(0,2,2.7),70,'ffc07a',.5,sombra=False)]
    # ---------------- CALLE Y CASA
    coleccion('calle')
    pa=N('2c3a34',.9,tex='ruido',esc=2.5,h2='42543f',bump=.6);caja((80,17,.1),(0,4.6,-.05),pa,0);caja((80,14,.1),(0,-22,-.05),pa,0)
    caja((80,8,.1),(0,-11,-.09),N('30323f',.55,tex='ruido',esc=3,h2='3c3f50',bump=.4),0)
    for i in range(20):caja((1.5,.12,.01),(-38+i*4,-11,-.035),N('e2b53a',.6),0)
    ac=N('8d8fa3',.8,tex='ruido',esc=4,h2='7a7c92',bump=.3)
    for i in range(40):caja((1.94,2.0,.12),(-39+i*2,-5.95,-.0),ac,.02)
    for i in range(7):caja((1.5+.1*(i%2),.92,.1),(.05*(i%3-1),-4.4+i*1.0,.0),N('9a96a8',.85,tex='ruido',esc=5,h2='7f7b90',bump=.4),.035,rot=(0,0,.05*(i%3-1)))
    ne=N('15161f',.4,.6)
    def reja(x0,x1,pa=None,y=-4.8):
        n=int((x1-x0)/.2)
        for z in(.35,1.75):caja((x1-x0,.04,.05),((x0+x1)/2,y,z),ne,.01,pa)
        for i in range(n+1):
            x=x0+(x1-x0)*i/n;cil(.018,2.0,(x,y,1.05),ne,pa,seg=8);torno([(0,0),(.045,.05),(0,.2)],(x,y,2.03),ne,pa,seg=8)
    reja(-9,-1.25);reja(1.25,9)
    for x in(-1.15,1.15):caja((.34,.34,2.3),(x,-4.8,1.15),N('6b6478',.85,tex='ladrillo',esc=4,h2='5a5368'),.03);caja((.46,.46,.12),(x,-4.8,2.33),ac,.03);esfera(.17,(x,-4.8,2.53),ac)
    A['hojas']=[]
    for sx in(-1,1):
        h=vacio((sx*.97,-4.8,0));q=[(0,.95) if sx<0 else (-.95,0)][0];reja(q[0]+.03,q[1]-.03,h,0);A['hojas'].append((h,sx))
    # casa
    ml=N('5d6088',.75,tex='rayas',esc=1.1,h2='545778');mo=N('5a5f86',.75);bo=N('b9b4c8',.6);te=N('2a2440',.7,tex='ruido',esc=6,h2='352d50',bump=.5)
    for z in range(17):
        for x0,x1 in(((-3.6,-.62),(.62,3.6)) if z<8 else ((-3.6,3.6),)):caja((x1-x0,.12,.33),((x0+x1)/2,4.0,.45+z*.31),mo,.012,rot=(.07,0,0),seg=1)
    caja((.12,6,5.3),(-3.6,7,2.85),mo,0);caja((.12,6,5.3),(3.6,7,2.85),mo,0);caja((1.4,.1,.2),(0,3.98,2.8),bo,.02)
    bm=bmesh.new();P=[bm.verts.new(p) for p in((-3.6,4,0),(3.6,4,0),(0,4,2.9))];bm.faces.new(P);obj('g',malla(bm,liso=False),(0,0,5.55),m=mo)
    for sx in(-1,1):caja((5.0,7.6,.16),(sx*1.98,7,7.02),te,.03,rot=(0,sx*.68,0));caja((5.0,.12,.24),(sx*1.98,3.3,6.98),bo,.02,rot=(0,sx*.68,0))
    caja((.7,.7,1.7),(2.2,6,8.2),N('6a3b36',.8,tex='ladrillo',esc=3,h2='58302c'),.02)
    A['luzv']=N('ffc65a',em=0.001);os_=N('0d1020',.15,coat=.5)
    def vent(x,z,w,h,m,tablas=0):
        caja((w,.05,h),(x,3.92,z),m,0);
        for q in(-1,1):caja((.1,.12,h+.2),(x+q*w/2,3.9,z),bo,.02);caja((w+.25,.14,.1),(x,3.9,z+q*h/2),bo,.02)
        caja((.05,.09,h),(x,3.89,z),bo,.01);caja((w,.09,.05),(x,3.89,z),bo,.01)
        for i in range(tablas):caja((w+.4,.05,.2),(x,3.82,z-.35+i*.55),N('7a6250',.8),.015,rot=(0,.18*(1-2*(i%2)),0))
    vent(0,4.55,1.05,1.35,A['luzv']);vent(-2.3,4.45,.95,1.2,os_,2);vent(2.3,4.45,.95,1.2,os_);vent(-2.2,1.75,1.1,1.4,os_);vent(2.2,1.75,1.1,1.4,os_,2)
    torno([(0,-.03),(.42,-.03),(.42,.03),(0,.03)],(0,3.9,6.75),os_,rot=(math.pi/2,0,0));dona(.44,.06,(0,3.87,6.75),bo,rot=(math.pi/2,0,0))
    dk=N('6e5a56',.7,tex='madera',esc=-8,h2='584640');caja((7.6,2.0,.22),(0,2.95,.19),dk,.03);caja((2,.5,.12),(0,1.75,.06),dk,.02)
    for x in(-3.6,-1.45,1.45,3.6):cil(.09,2.6,(x,2.15,1.6),bo);caja((.3,.3,.12),(x,2.15,2.85),bo,.02);caja((.28,.28,.12),(x,2.15,.36),bo,.02)
    for a,b in((-3.6,-1.45),(1.45,3.6)):
        caja((b-a,.07,.07),((a+b)/2,2.15,1.05),bo,.02)
        for i in range(8):cil(.025,.7,(a+.2+i*(b-a-.3)/7,2.15,.7),bo,seg=8)
    caja((7.9,2.4,.14),(0,2.9,3.05),te,.03,rot=(.14,0,0))
    caja((7,.5,6),(0,6.6,3),N('05060c',1),0);caja((7,2.4,.05),(0,5.2,.29),N('0c0d16',1),0) # interior oscuro
    for x in(-.62,.62):caja((.1,.2,2.45),(x,3.96,1.5),bo,.02)
    d=A['puerta']=vacio((-.57,3.98,.3));pt=N('6b2f3a',.45,tex='madera',esc=-10,h2='54222c');caja((1.14,.08,2.36),(.57,0,1.18),pt,.015,d)
    for z in(.6,1.65):caja((.75,.06,.75),(.57,-.03,z),pt,.05,d)
    esfera(.055,(1.0,-.09,1.12),N('d6a63a',.25,1),d);dona(.09,.018,(.57,-.09,1.75),N('d6a63a',.25,1),d,(math.pi/2,0,0))
    texto('13',.26,(0,3.88,2.98),N('d6a63a',.3,1))
    A['timbre']=V((.9,3.9,1.45));caja((.16,.05,.28),(.9,3.92,1.45),N('d6a63a',.3,1),.02);A['boton']=cil(.045,.04,(.9,3.88,1.45),N('ffdca0',em=3),rot=(math.pi/2,0,0))
    ar=N('2b2030',.8);arbol((-5.4,.2,0),2.0,3,ar);arbol((5.6,1.2,0),2.2,8,ar);arbol((-7,-15.5,0),2,5,ar);arbol((6,-17,0),2.2,9,ar)
    on=N('ffd890',em=16)
    for i in range(6):farol(-34+i*11.5+3.2,-6.6 if 1 else 0,ne,on)
    si=[N(h,.8) for h in('2b2f5c','353160','2a3a64')];ve=N('ffc870',em=2.2)
    for i in range(11):
        x=-36+i*7.2;h=2.6+R.random()*1.6;y=-20-R.random()*1.5
        caja((5.4,4,h),(x,y,h/2),si[i%3],.03);caja((4.0,4.5,.16),(x-1.5,y,h+.85),te,.02,rot=(0,-.5,0));caja((4.0,4.5,.16),(x+1.5,y,h+.85),te,.02,rot=(0,.5,0))
        for q in(-1.4,1.4):caja((.9,.06,1),(x+q,y+2.02,1.5),ve if R.random()<.4 else os_,.02)
    pg=[N('3d5a48',.9),N('4c6a50',.9)]
    for i in range(110):
        x=R.uniform(-8,8);y=R.uniform(-4.3,1.2)
        if abs(x)<1.1:continue
        for k in range(4):tubo([(x,y,0),(x+R.uniform(-.06,.06),y,.16),(x+R.uniform(-.18,.18),y+R.uniform(-.1,.1),R.uniform(.2,.4))],.014,pg[k%2],rs=[1,.8,.1])
    ro=N('f0ead8',em=5);esfera(3.4,(-14,60,34),N('fff1cf',em=2.6))
    nb=N('4a4f92',1,em=.25)
    for i in range(9):esfera(1,(R.uniform(-28,28),58,R.uniform(14,44)),nb,esc=(R.uniform(5,9),.4,R.uniform(.35,.8)))
    st=N('ffffff',em=4)
    for i in range(130):
        a=R.uniform(0,2*math.pi);z=R.uniform(6,55);esfera(R.uniform(.05,.13),(70*math.cos(a),70*math.sin(a),z),st)
    LU['calle']=[luz('AREA',(-5,-2,9),1300,'9fb4ff',.6,(0,1,1)),luz('AREA',(5,-13,7),900,'8fa0ff',3,(0,0,2),sombra=False),luz('POINT',(-3.3,-5.8,3.6),160,'ffc06a',.3,sombra=False),luz('POINT',(8.2,-5.8,3.6),160,'ffc06a',.3,sombra=False)]
    A['lb']=luz('AREA',(0,0,0),0,'ffe2c0',1,sombra=False);A['lr']=luz('AREA',(0,0,0),0,'35d6ee',1,sombra=False);A['lt']=luz('AREA',(0,0,0),0,'ff7a3a',1,sombra=False)
    LU['calle']+=[A['lb'],A['lr'],A['lt']]
    # ---------------- SALA
    coleccion('sala')
    caja((5.4,9,.1),(0,0,-.05),N('6b4636',.4,tex='madera',esc=5,h2='4a2e26',bump=.15),0)
    for i in range(12):caja((.012,9,.004),(-2.5+i*.45,0,.001),N('22140f',.9),0)
    wp=N('3c5a5e',.8,tex='rayas',esc=.9,h2='335054');zo=N('4a2f28',.5,tex='madera',esc=9,h2='3a231e')
    caja((.1,9,3.6),(-2.7,0,1.8),wp,0);caja((.1,9,3.6),(2.7,0,1.8),wp,0);caja((5.4,.1,3.6),(0,4.5,1.8),N('3c5a5e',.8),0)
    for sx in(-1,1):caja((2.1,.12,3.6),(sx*1.67,-4.5,1.8),N('3c5a5e',.8),0);caja((.08,9,1.0),(sx*2.63,0,.5),zo,.01);caja((.14,9,.08),(sx*2.62,0,1.02),zo,.02);caja((2.1,.1,1.0),(sx*1.67,-4.43,.5),zo,.01);caja((1.95,.1,1.0),(sx*1.72,4.42,.5),zo,.01);caja((.12,.2,2.6),(sx*.66,-4.45,1.3),zo,.02);caja((.14,.2,2.4),(sx*.68,4.42,1.2),zo,.02)
    caja((1.24,.12,1.1),(0,-4.5,3.05),N('3c5a5e',.8),0);caja((1.5,.2,.14),(0,-4.45,2.55),zo,.02);caja((1.55,.2,.16),(0,4.42,2.42),zo,.02)
    caja((5.4,9,.1),(0,0,3.6),N('2b2a35',.9),0)
    caja((1.6,5.2,.02),(0,0,.012),N('7a2436',.95),.0);caja((1.4,5.0,.022),(0,0,.014),N('c79a4a',.95),0);caja((1.3,4.9,.024),(0,0,.016),N('8a2a3e',.95,tex='ruido',esc=14,h2='6f1f30'),0)
    d2=A['puerta2']=vacio((-.57,-4.45,0));caja((1.14,.08,2.5),(.57,0,1.25),pt,.015,d2);esfera(.055,(1.0,.09,1.12),N('d6a63a',.25,1),d2)
    caja((20,.1,14),(0,-9,3),N('2a3a86',em=.55),0);caja((20,6,.1),(0,-7.5,-.1),pa,0);arbol((-1.2,-7.5,0),1.3,4,ar);esfera(.5,(1.0,-8.6,3.0),N('fff1cf',em=3))
    # sotano
    s=A['sotano']=vacio((0,4.40,0));hi=N('4a3040',.5,tex='madera',esc=-9,h2='36222f');caja((1.2,.1,2.3),(0,0,1.17),hi,.02,s)
    fe=N('2a2a33',.45,.8)
    for z in(.45,1.2,1.95):
        caja((1.2,.04,.12),(0,-.06,z),fe,.012,s)
        for x in(-.5,-.25,0,.25,.5):esfera(.026,(x,-.085,z),fe,s)
    dona(.1,.02,(.42,-.1,1.05),N('d6a63a',.25,1),s,(math.pi/2,0,0));caja((.16,.04,.24),(.42,-.07,1.12),N('d6a63a',.35,1),.02,s);texto('SÓTANO',.15,(0,-.09,1.58),N('e9d9b0',.6),pa=s)
    A['rend']=N('ff3b2a',em=3);caja((1.16,.12,.05),(0,4.40,.02),A['rend'],0)
    for x in(-.62,.62):caja((.018,.03,2.3),(x*.97,4.37,1.17),A['rend'],0)
    # escalera
    for i in range(9):caja((1.3,.34,.36+0*i),(1.98,-1.2+i*.34+1.2,.18+i*.3),zo,.015)
    for i in range(5):cil(.035,.95,(1.36,.1+i*.68,.75+i*.6),N('d8cfc0',.5))
    tubo([(1.36,-.1,1.2),(1.36,2.9,3.7)],.06,zo);esfera(.13,(1.36,-.1,1.3),zo)
    # cuadros, mesa, lampara, telaranas
    for y,z,c in((-2.6,2.0,'8a6f4a'),(-.9,2.15,'5f7f8a'),(1.2,2.0,'8a5a6f')):
        caja((.06,.8,1.0),(-2.62,y,z),N('d6a63a',.35,1),.03);caja((.07,.62,.82),(-2.605,y,z),N(c,.8),.0);esfera(.16,(-2.57,y,z+.08),N('e2b48a',.7),esc=(.15,1,1.2));caja((.03,.4,.26),(-2.575,y,z-.26),N('2b2b3a',.7),.01);tubo([(-2.55,y-.13,z+.0),(-2.54,y,z+.04),(-2.55,y+.13,z)],.022,N('ece6da',.7))
    caja((.55,1.1,.07),(-2.3,2.6,.85),zo,.02)
    for a in(-.45,.45):cil(.03,.82,(-2.15,2.6+a,.41),zo)
    ve2=N('fff0d2',.5,em=.4);A['llamas']=[]
    for a in(-.3,0,.3):cil(.035,.26,(-2.3,2.6+a,1.02),ve2);A['llamas'].append(torno([(0,0),(.028,.05),(0,.15)],(-2.3,2.6+a,1.17),N('ffb040',em=22)))
    for x,y in((-2.6,-4.3),(2.6,-4.3),(-2.6,4.3)):
        sx=1 if x<0 else -1;sy=1 if y<0 else -1
        for k in range(1,5):tubo([(x,y+sy*k*.2,3.5),(x+sx*k*.09,y+sy*k*.09,3.5-k*.07),(x+sx*k*.2,y,3.5)],.004,N('cfd6e8',.9))
        for a in range(4):tubo([(x,y,3.55),(x+sx*.85*math.sin(a*.5),y+sy*.85*math.cos(a*.5),3.45)],.004,N('cfd6e8',.9))
    cil(.015,.5,(0,-3.2,3.4),fe);dona(.42,.03,(0,-3.2,3.12),fe)
    for i in range(6):a=i*math.pi/3;cil(.03,.14,(.42*math.cos(a),-3.2+.42*math.sin(a),3.21),ve2);torno([(0,0),(.022,.04),(0,.11)],(.42*math.cos(a),-3.2+.42*math.sin(a),3.29),N('ffb040',em=22),seg=10)
    A['s1']=luz('AREA',(0,0,0),0,'ffe0bc',.3);A['s2']=luz('AREA',(0,0,0),0,'35d6ee',1,sombra=False);A['s3']=luz('AREA',(0,0,0),0,'ff7a3a',1,sombra=False);A['s4']=luz('POINT',(0,0,0),0,'7fc4ff',.6,sombra=False)
    LU['sala']=[A['s1'],A['s2'],A['s3'],A['s4'],luz('POINT',(0,.3,2.7),45,'ffb060',.4,sombra=False),luz('AREA',(0,-6.4,3.2),160,'8fb0ff',1.2,(0,-1,.4),sombra=False)]
    # ---------------- OBJETOS
    ca=N('e6d3ac',.7);c2=N('d2bb8c',.75);roj=N('c9241c',.5)
    coleccion('caja');h=A['caja']=vacio();caja((.62,.62,.085),(0,0,0),ca,.012,h);caja((.63,.63,.02),(0,0,.035),c2,.006,h);texto("BRUNO'S",.12,(0,-.1,.047),roj,(0,0,0),h,.002);torno([(0,0),(.14,0),(.14,.004),(0,.004)],(0,.1,.047),roj,h,seg=3)
    coleccion('abierta');h=A['abierta']=vacio();caja((.7,.7,.02),(0,0,0),ca,.005,h)
    for a in(-1,1):caja((.02,.7,.09),(a*.35,0,.04),ca,.005,h);caja((.7,.02,.09),(0,a*.35,.04),ca,.005,h)
    caja((.7,.02,.7),(0,.40,.42),c2,.006,h,(-.2,0,0));A['pizza']=[]
    su=N('c4391f',.35,coat=.4,tex='ruido',esc=16,h2='e0662c');co=N('d99a4e',.65,tex='ruido',esc=10,h2='b87430');pe=N('8f1a16',.4,coat=.3);al=N('3f7a35',.5)
    for i in range(8):
        a0=i*math.pi/4+.03;a1=(i+1)*math.pi/4-.03;z=vacio((0,0,.03),h);bm=bmesh.new()
        F=[];
        for zz in(0,.03):F.append([bm.verts.new((.02*math.cos((a0+a1)/2),.02*math.sin((a0+a1)/2),zz))]+[bm.verts.new((.29*math.cos(a0+(a1-a0)*k/6),.29*math.sin(a0+(a1-a0)*k/6),zz)) for k in range(7)])
        bm.faces.new(F[1]);bm.faces.new(F[0][::-1])
        for k in range(8):bm.faces.new((F[0][k],F[0][(k+1)%8],F[1][(k+1)%8],F[1][k]))
        obj('sl',malla(bm,liso=False),pa=z,m=su);tubo([(.3*math.cos(a0+(a1-a0)*k/5),.3*math.sin(a0+(a1-a0)*k/5),.025) for k in range(6)],.032,co,z)
        am=(a0+a1)/2
        for rr,da in((.2,.18),(.12,-.05)):cil(.036,.012,(rr*math.cos(am+da),rr*math.sin(am+da),.036),pe,z,seg=16)
        caja((.03,.012,.008),(.23*math.cos(am-.2),.23*math.sin(am-.2),.036),al,.002,z,(0,0,i))
        A['pizza'].append((z,am))
    A['cpizza'],A['tpizza']=plano_cara(.5,.5,imagen('pizza',dict(br=-1,ab=1.35,boca='S')),.1,h,(0,-.0,.075));A['cpizza'].rotation_euler=(-math.pi/2,0,0)
    coleccion('tajada');h=A['tajada']=vacio();bm=bmesh.new();F=[[bm.verts.new((x,0+zz,y)) for x,y in((0,-.2),(.1,.1),(0,.125),(-.1,.1))] for zz in(0,.03)]
    bm.faces.new(F[0]);bm.faces.new(F[1][::-1])
    for k in range(4):bm.faces.new((F[0][k],F[1][k],F[1][(k+1)%4],F[0][(k+1)%4]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);obj('s',malla(bm,liso=False),pa=h,m=su);tubo([(-.11,.01,.11),(0,.01,.14),(.11,.01,.11)],.03,co,h);cil(.032,.012,(.02,-.006,.05),pe,h,(math.pi/2,0,0));cil(.028,.012,(-.02,-.006,-.04),pe,h,(math.pi/2,0,0))
    coleccion('cel');h=A['cel']=vacio();caja((.40,.035,.80),(0,.02,0),N('16171d',.25,coat=.5),.03,h);caja((.365,.01,.75),(0,-.0,0),N('10214a',.4,em=.8),.02,h);bl=N('ffffff',em=2.2);am_=N('ffc23a',em=2.4)
    texto('3:00',.13,(0,-.008,.25),bl,pa=h,ex=.001);caja((.33,.008,.36),(0,-.006,-.03),N('f6f1e6',em=.9),.02,h);os2=N('20150f',.8);texto('PEDIDO NUEVO',.036,(0,-.013,.11),N('d92a1c',em=.4),pa=h,ex=.001);texto('1 PIZZA',.062,(0,-.013,.04),os2,pa=h,ex=.001);texto('SIN QUESO',.05,(0,-.013,-.03),os2,pa=h,ex=.001);texto('CALLE FINAL #13',.031,(0,-.013,-.11),os2,pa=h,ex=.001);texto('TE ESTOY VIENDO',.026,(0,-.013,-.17),N('8a8178',.8),pa=h,ex=.0005)
    caja((.30,.008,.085),(0,-.006,-.29),N('2fbf62',em=1.2),.02,h);texto('ACEPTAR',.042,(0,-.013,-.29),bl,pa=h,ex=.001)
    coleccion('billete');h=A['billete']=vacio();caja((.42,.19,.006),(0,0,0),N('4f7fb8',.7),0,h);caja((.38,.155,.007),(0,0,0),N('a9c8e6',.7),0,h);texto('500',.085,(-.08,0,.004),N('1f3f6e',.6),(0,0,0),h,.001);cil(.055,.008,(.115,0,.0),N('4f7fb8',.7),h)
    coleccion('llave');h=A['llave']=vacio();o=N('ffc23a',.18,1);dona(.075,.02,(0,0,.17),o,h,(math.pi/2,0,0));cil(.018,.28,(0,0,-.03),o,h);[caja((.07,.022,.025),(.04,0,z),o,.005,h) for z in(-.15,-.10)];dona(.03,.012,(0,0,.085),o,h)
    coleccion('brillitos');A['br']=[esfera(R.uniform(.007,.017),(0,0,0),N('ffe9a0' if i%2 else 'aee4ff',em=14)) for i in range(34)]
    # moto (frente -Y)
    coleccion('moto');h=A['moto']=vacio();tq=N('18a89a',.25,coat=.8);go=N('16161c',.7);cro=N('d9dbe2',.18,1);A['ruedas']=[]
    for y in(-.68,.62):
        z=vacio((0,y,.27),h,(0,math.pi/2,0));dona(.2,.075,(0,0,0),go,z);cil(.15,.09,(0,0,0),cro,z);[caja((.03,.26,.1),(0,0,0),tq,.005,z,(0,0,k*math.pi/3)) for k in range(3)];A['ruedas'].append(z)
    caja((.30,.62,.08),(0,-.05,.30),tq,.035,h);caja((.38,.80,.42),(0,.55,.52),tq,.16,h,seg=6);caja((.34,.62,.13),(0,.42,.77),N('5a2e20',.55),.055,h,seg=5);caja((.46,.09,.72),(0,-.42,.66),tq,.045,h,(.22,0,0),seg=5);caja((.2,.34,.12),(0,-.68,.50),tq,.055,h)
    cil(.03,.5,(0,-.52,.95),cro,h,(.2,0,0));caja((.30,.2,.22),(0,-.56,1.10),tq,.08,h,seg=5);cil(.085,.05,(0,-.67,1.11),N('fff3cf',em=12),h,(math.pi/2,0,0));dona(.09,.016,(0,-.67,1.11),cro,h,(math.pi/2,0,0))
    for x in(-1,1):capsula(.022,.24,cro,loc=(x*.12,-.5,1.16),pa=h,rot=(-.3,x*1.35,0));capsula(.034,.10,go,loc=(x*.32,-.44,1.20),pa=h,rot=(-.3,x*1.45,0));cil(.012,.2,(x*.24,-.55,1.30),cro,h);cil(.06,.015,(x*.26,-.55,1.42),cro,h,(math.pi/2,0,0))
    caja((.56,.52,.50),(0,1.02,1.08),N('c9241c',.4,coat=.3),.05,h);texto('PIZZA',.15,(0,1.285,1.1),bl,(math.pi/2,0,math.pi),h);[texto('PIZZA',.15,(x*.283,1.02,1.1),bl,(math.pi/2,0,x*math.pi/2),h) for x in(-1,1)]
    A['faro']=luz('SPOT',(0,-.75,1.1),220,'ffe6b0',.05,(0,-6,0),50,False,h)
    return A
