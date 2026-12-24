# lo nuevo de la parte 7: el otro Beto, el hoyo con su letrero, la trampa, el vestido, la cuerda, la pizzeria BETO'S y el telefono
from extra6 import *
_cara6=GE.K.cara
def _car7(q,rojo=0,**k):
    "el otro Beto usa la cara de Beto; con rojo=1 le brillan los ojos"
    if q!='doble':return _cara6(q,**k)
    e=GE.K.EST['beto'];v=dict(e);e.update(iris='ff1a1a' if rojo else '2f6f4a')
    try:return _cara6('beto',**k)
    finally:e.update(v)
GE.K.cara=_car7
class Doble(Gente):
    def __init__(s):
        s.q='doble';coleccion('doble');s.r=vacio();s.B=vacio((0,0,.78),s.r);s.H=vacio((0,0,.60),s.B)
        CB={'e8541d':'20222e','1d2230':'0d0e14','26406e':'16171f','c9241c':'1b1c26','8f1712':'b8902e','d8d8d8':'ffc23a','fff3dc':'ffe9b0','d9472b':'15161d'};m0=GE.mat
        def m_(h,*a,**k):
            m=m0(h,*a,**k)
            if h not in CB:return m
            return m0(CB[h],*a,**k)
        GE.mat=m_
        try:s._beto()
        finally:GE.mat=m0
        ro=N('d8172c',.4)
        for x in(-1,1):torno([(0,0),(.035,.0),(.105,.17),(.09,.20),(0,.20)],(0,-.265,.575),ro,s.B,(0,x*math.pi/2,0),20,(1,.55,1))
        esfera(.05,(0,-.28,.575),N('ffc23a',.25,.9),s.B)
        s.cara,s.tex=plano_cara(.86,.80,imagen('doble',{}),.05,s.H,(0,-.4035,.42));s.l=[None]*4
        for m in(s.cara.data.materials[0],):b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.55;b.inputs['Specular IOR Level'].default_value=.18
def pizza7(p,pa=None,k=1.,g=0):
    z=vacio(p,pa,(0,0,g));z.scale=(k,)*3;cil(.30,.035,(0,0,0),N('d99a4e',.65,tex='ruido',esc=10,h2='b87430'),z,b=.012,seg=36);cil(.26,.012,(0,0,.02),N('f6bf3a',.45),z,b=.004,seg=36)
    for i in range(7):a=i*.9;q=(.18,.09)[i%2];cil(.045,.012,(q*math.cos(a),q*math.sin(a),.03),N('b5281f',.5),z,b=.004,seg=16)
    return z
def hacer7(A,B):
    r=random.Random(7);ti=N('5d4636',.95,tex='ruido',esc=2.2,h2='38281f',bump=.9);pi_=N('80798a',.9,tex='ruido',esc=4,h2='5f5868',bump=.4);hu=N(HU,.5,em=.06);ma=N('6b4630',.6,tex='madera',esc=7,h2='4c3020');la=N('d6a63a',.3,1);ne=N('0b0710',1)
    # ---- el hoyo
    coleccion('hoyo');caja((3.2,6,.1),(0,-1.6,-.05),ti,0);caja((3.4,.2,9),(0,.75,4.5),ti,0)
    for x in(-1.62,1.62):caja((.2,6,9),(x,-1.6,4.5),ti,0)
    for i in range(150):
        x=r.choice((-1.52,1.52,None));z=r.uniform(.1,8);p=(x,r.uniform(-3.4,.5),z) if x else (r.uniform(-1.5,1.5),.66,z)
        if x is None and abs(p[0])<.8 and z<3.6:continue
        esfera(r.uniform(.05,.17),p,ti if i%3 else pi_,None,(1,1,.75),(r.random(),r.random(),0))
    for x,z,g in((-1.12,1.0,.5),(1.12,1.9,-.6),(-1.05,3.3,-.3),(1.1,4.6,.4)): # huesos y raices
        v=vacio((x,.62,z),None,(0,g,0));capsula(.045,.34,hu,loc=(0,0,-.17),pa=v)
        for a in(-.2,.2):
            for b in(-.04,.04):esfera(.058,(b,0,a),hu,v)
    for x,z in((-.95,4.2),(.75,4.5),(-.3,5.0),(.2,6.),(-1.,6.4),(.9,6.9)):tubo([(x,.62,z),(x+.12,.45,z-.35),(x-.08,.50,z-.7),(x+.05,.55,z-1.)],.035,N('3b281c',.95),rs=[1,.8,.5,.2])
    caja((1.16,.12,2.2),(0,.62,1.1),ma,.02)
    for i in range(4):caja((.24,.05,2.05),(-.39+i*.26,.54,1.04),N('8a3b2a',.55,tex='madera',esc=-9,h2='6a2a1e'),.015)
    esfera(.05,(.40,.48,1.02),la)
    coleccion('letrero7');A['nr']=N('ff2440',em=7.);A['nc']=N('18c8ff',em=6.);caja((2.3,.08,1.12),(0,.60,2.92),N('17111f',.6),.05);texto("BETO'S",.56,(0,.53,3.10),A['nr'],ex=.02);texto('PIZZA',.30,(0,.53,2.64),A['nc'],ex=.02)
    A['lr7']=luz('POINT',(0,-.2,2.9),0,'ff5a5a',.4,sombra=False);A['lt7']=luz('POINT',(0,-1.0,5.5),0,'9fb4ff',.6,sombra=False)
    coleccion('borde');h=A['borde']=vacio()
    for i in range(64):
        a=i*math.pi/32;k=r.uniform(1.0,1.22);esfera(r.uniform(.06,.11),(.31*k*math.cos(a),.0,.52*k*math.sin(a)),ti if i%5 else pi_,h,(1,.8,1),(r.random(),r.random(),0))
        k=1.45;esfera(.13,(.31*k*math.cos(a),.02,.52*k*math.sin(a)),ti,h)
    # ---- la trampa en el piso
    coleccion('trampa');y=-1.95;caja((1.06,1.42,.05),(0,y,.035),ma,.015)
    for i in range(4):caja((.235,1.30,.05),(-.36+i*.24,y,.07),N('8a3b2a',.55,tex='madera',esc=8,h2='6a2a1e'),.012)
    for q in(-.42,.42):caja((.98,.10,.02),(0,y+q,.105),la,.006)
    dona(.10,.02,(.0,y-.18,.115),la);caja((.62,.24,.03),(0,y+.12,.115),N('ffd23a',.5),.01);texto('EMPUJE',.125,(0,y+.12,.133),N('c9241c',.5),(0,0,0),ex=.002)
    # ---- ropa y cuerda
    ro=N('ff5fa8',.6);bl=N('fff3fa',.6);coleccion('vestido');h=A['vestido']=vacio();torno([(.30,.50),(.33,.40),(.36,.18),(.345,.02),(.44,-.22),(.60,-.62),(.58,-.64),(.40,-.25),(.32,.0)],(0,0,0),ro,h,seg=72,esc=(1.12,.86,1),ondas=.035);dona(.345,.03,(0,0,.03),bl,h,seg=48).scale=(1.12,.87,1);dona(.60,.028,(0,0,-.62),bl,h,seg=60).scale=(1.13,.87,1)
    for i in range(30):a=i*2.4;z=.40-i*.032;q=.37+max(0,-z)*.40;esfera(.034,(1.12*q*math.cos(a),.86*q*math.sin(a),z),bl,h,(1,1,1))
    for x in(-1,1):tubo([(x*.20,-.26,.48),(x*.24,-.12,.66),(x*.20,.18,.52)],.03,ro,h);torno([(0,0),(.03,.0),(.11,.16),(.09,.19),(0,.19)],(0,-.36,.34),bl,h,(0,x*math.pi/2,0),20,(1,.55,1))
    cu=N('d9a860',.85,tex='ruido',esc=20,h2='a87a3c');coleccion('cuerda');h=A['cuerda']=vacio()
    for i in range(5):dona(.20+.012*(i%2),.034,(0,-.07+i*.035,.0),cu,h,(math.pi/2,0,.04*i))
    tubo([(.18,-.06,-.08),(.26,-.08,-.25),(.20,-.10,-.45),(.27,-.08,-.62)],.032,cu,h);caja((.07,.24,.08),(0,0,.20),N('c9241c',.6),.02,h)
    # ---- la pizzeria de Beto
    coleccion('local');pa=N('4b3a78',.85,tex='ladrillo',esc=2.2,h2='3d2f66');Y=3.4
    caja((7.4,8.6,.1),(0,-.6,-.05),N('efe2c8',.3,tex='ajedrez',esc=1.7,h2='1f7f86'),0)
    caja((5.0,.2,4.4),(-1.2,Y,2.2),pa,0);caja((1.2,.2,4.4),(3.1,Y,2.2),pa,0);caja((1.2,.2,2.1),(1.9,Y,3.35),pa,0)
    for x in(-3.6,3.6):caja((.2,8.6,4.4),(x,-.6,2.2),N('25636a',.7),0)
    caja((7.4,8.6,.1),(0,-.6,4.4),N('2a2036',.85),0)
    for x in(-.66,.66):caja((.14,.3,2.36),(1.9+x,Y-.02,1.18),ma,.02)
    caja((1.5,.3,.15),(1.9,Y-.02,2.38),ma,.02);A['hue7']=N('bcd8ff',em=3.);caja((3.4,.02,3.4),(1.9,Y+2.2,1.6),A['hue7'],0);caja((3.4,2.2,.04),(1.9,Y+1.15,-.02),N('4a4658',.9),0)
    d=A['pu7']=vacio((1.3,Y-.05,0));caja((1.18,.08,2.25),(.59,0,1.13),N('c4472e',.5,tex='madera',esc=-9,h2='96321f'),.02,d);esfera(.05,(1.06,-.08,1.05),la,d);texto('ABIERTO',.16,(.59,-.052,1.62),N('ffe9b0',.6),pa=d,ex=.004)
    texto("BETO'S",.82,(-.15,Y-.16,3.42),N('ff2440',em=7.),ex=.02);texto('PIZZA',.36,(-.15,Y-.16,2.80),N('18c8ff',em=6.),ex=.02)
    caja((3.3,.6,1.05),(-1.75,1.5,.52),N('b2324a',.5),.04)
    for i in range(6):caja((.40,.02,.62),(-3.1+i*.54,1.19,.52),N('ffd27a',.5),.02)
    caja((3.45,.76,.09),(-1.75,1.5,1.09),ma,.03)
    ho=N('b98a5e',.85,tex='ladrillo',esc=5,h2='a0714a');torno([(1.05,0),(1.02,.5),(.88,.9),(.55,1.22),(0,1.34)],(-2.25,3.0,1.0),ho,esc=(1,.8,1));caja((2.2,1.1,1.0),(-2.25,2.9,.5),N('7a3a2a',.75,tex='ladrillo',esc=4,h2='94503a'),.03);A['fu7']=N('ff8426',em=8.);torno([(0,-.03),(.44,-.03),(.44,.03),(0,.03)],(-2.25,2.20,1.42),A['fu7'],rot=(math.pi/2,0,0),esc=(1,.72,1));dona(.48,.09,(-2.25,2.18,1.42),N('5c4a40',.8),rot=(math.pi/2,0,0)).scale=(1,.76,1);pizza7((-2.25,2.05,1.13),k=.95)
    tela=N('fff1e0',.7,tex='ajedrez',esc=7,h2='d8263a')
    for x in(-1.75,1.75):
        torno([(0,.92),(.52,.92),(.55,.90),(.60,.55),(.63,.30),(.61,.30),(.5,.85)],(x,-.15,0),tela,seg=60,ondas=.02);cil(.06,.9,(x,-.15,.45),ma);cil(.30,.05,(x,-.15,.03),ma);pizza7((x,-.15,.955),g=x);cil(.045,.15,(x+.36,-.32,1.0),N('fff6e0',.5),seg=14);esfera(.03,(x+.36,-.32,1.11),N('ffb055',em=7),esc=(1,1,1.7))
    for x,y,h_ in((-1.75,-.15,2.75),(1.75,-.15,2.75),(0,.9,3.3)):cil(.012,4.4-h_,(x,y,(4.4+h_)/2),N('1a1a1a',.6),seg=8);torno([(.04,.2),(.12,.15),(.30,-.02),(.29,-.03),(.1,.1),(0,.12)],(x,y,h_),N('e0a020',.35,coat=.5));esfera(.08,(x,y,h_-.01),N('ffdf9a',em=10))
    for y,k in((.4,0),(2.4,2)):
        for i in range(11):
            x=-3.3+i*.66;m=N(('ff4f9a','ffc23a','2bc8d0','8a5aff','ff7a2a')[(i+k)%5],.8,em=.25);z=4.05-.28*(1-((i-5)/5)**2);bm=bmesh.new();bm.faces.new([bm.verts.new((x+a*.27,y,z+b)) for a,b in((-1,0),(1,0),(1,-.30),(.66,-.25),(.33,-.33),(0,-.26),(-.33,-.33),(-.66,-.25),(-1,-.30))]);obj('pp',malla(bm,liso=False),m=m)
            for dx,dz in((-.45,-.09),(.45,-.09),(0,-.16)):esfera(.045,(x+dx*.27,y-.004,z+dz),N('2a1c3a',.9),esc=(1,.15,1))
    for x in(-3.46,3.46):
        for y,t in((-1.2,'YUM'),(.9,'WOW')):caja((.05,.9,1.1),(x,y,2.3),la,.02);caja((.06,.78,.98),(x,y,2.3),N('f7ead0',.7),.01)
    A['g1']=luz('POINT',(-1.75,-.15,2.55),55,'ffc070',.3,sombra=False);A['g2']=luz('POINT',(1.75,-.15,2.55),55,'ffc070',.3,sombra=False);A['g3']=luz('POINT',(-1.6,1.7,1.7),70,'ff7a30',.4,sombra=False);A['g4']=luz('POINT',(0,2.3,3.3),75,'ff5a70',.5,sombra=False);A['g5']=luz('AREA',(0,-3.4,4.2),120,'ffd9b0',2.5,(0,.5,1.),sombra=False);A['g6']=luz('SPOT',(1.9,Y+1.9,2.3),0,'bcd8ff',.3,(1.9,-1.0,.4),70)
    # ---- telefono rojo
    te=N('d8202c',.22,coat=.8);cr=N('f7ead0',.4);coleccion('telefono');h=A['telefono']=vacio();caja((.42,.34,.16),(0,0,.08),te,.05,h,top=.8);cil(.115,.03,(0,-.09,.165),cr,h,(.45,0,0));cil(.045,.036,(0,-.095,.172),te,h,(.45,0,0))
    for i in range(10):a=i*.55;esfera(.016,(.082*math.cos(a),-.095+.074*math.sin(a),.185+.036*math.sin(a)),N('1a1218',.6),h)
    for x in(-1,1):caja((.05,.08,.09),(x*.10,.09,.18),te,.02,h)
    def aur(h):
        tubo([(-.19,0,0),(-.13,0,.075),(0,0,.095),(.13,0,.075),(.19,0,0)],.034,te,h)
        for x in(-1,1):cil(.062,.07,(x*.19,0,-.015),te,h,b=.02)
    A['aur']=vacio((0,.09,.235),h);aur(A['aur'])
    coleccion('auricular');h=A['auricular']=vacio();aur(h);tubo([(.19,0,-.05),(.22,.03,-.2),(.16,.05,-.32),(.23,.05,-.45),(.15,.05,-.6),(.22,.05,-.8)],.012,N('1a1218',.6),h)
    return A
