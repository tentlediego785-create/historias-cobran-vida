# lo nuevo de la parte 2: Dona Lola, el sotano de los quesos, la chancla, el pedido del atico
from mundo import *
class Lola(Gente):
    def __init__(s):
        s.q='lola';coleccion('lola');s.r=vacio();s.B=vacio((0,0,.78),s.r);s.H=vacio((0,0,.60),s.B);s.brillo=[];s.rul=[]
        def f(h,e=.45,ro=.4):
            m=mat(h,ro,em=e);s.brillo.append((m,e));return m
        s.cabeza(f('b965ad',.3));ba=f('a81f68',.35);de=f('f7c3de',.35);pu=f('8f2f8a',.4)
        caja((.64,.44,.62),(0,0,.32),ba,.17,s.B,seg=7);torno([(.28,.05),(.33,-.15),(.40,-.4),(.47,-.62),(.45,-.64),(.2,-.6),(0,-.58)],(0,0,0),ba,s.B,seg=60,esc=(1.05,.8,1),ondas=.035)
        # delantal con lunares
        caja((.44,.03,.34),(0,-.222,.33),de,.014,s.B);torno([(.0,.0),(.24,.0),(.29,-.25),(.27,-.42),(.0,-.44)],(0,-.13,.13),de,s.B,seg=40,esc=(1,.78,1))
        for i,(x,z) in enumerate(((-.12,.42),(.10,.36),(-.02,.27),(-.14,.22),(.14,.22))):cil(.026,.012,(x,-.238,z),pu,s.B,(math.pi/2,0,0),seg=14)
        for x in(-1,1):tubo([(x*.18,-.235,.48),(x*.2,-.2,.6),(x*.17,-.02,.67)],.022,de,s.B)
        dona(.2,.045,(0,0,.61),de,s.B)
        pe=f('efe2ff',.5);caja((.975,.60,.36),(0,.12,.62),pe,.12,s.H,seg=6);caja((.96,.84,.17),(0,.0,.845),pe,.08,s.H,seg=6)
        # tubos del pelo
        cs=[f('f0307f',.35),f('2a9fe0',.35),f('f0a020',.35)]
        def tubo_pelo(p,rot,L,c):
            h=vacio(p,s.H,rot);cil(.092,L,(0,0,0),c,h,b=.02,seg=20);cil(.112,L*.62,(0,0,0),pe,h,b=.04,seg=20)
            for q in(-1,1):dona(.088,.012,(0,0,q*L/2),c,h,seg=20)
            s.rul.append(h)
        for i in range(4):tubo_pelo((-.345+i*.23,-.335,.955),(math.pi/2-.25,0,0),.24,cs[i%3])
        for i in range(3):tubo_pelo((-.27+i*.27,-.05,1.03),(0,math.pi/2,0),.25,cs[(i+1)%3])
        for i in range(3):tubo_pelo((-.27+i*.27,.23,.99),(0,math.pi/2,0),.25,cs[(i+2)%3])
        for x in(-1,1):
            for z in(.42,.68):tubo_pelo((x*.53,.17,z),(math.pi/2,0,0),.24,cs[int(z*10+x)%3])
        # lentes de gato y aretes
        le=f('e09a10',.25)
        for x in(-1,1):
            dona(.122,.014,(x*.172,-.438,.484),le,s.H,(math.pi/2,0,0)).scale=(1.08,1,1);tubo([(x*.27,-.436,.55),(x*.33,-.43,.605),(x*.36,-.42,.63)],.02,le,s.H,rs=[1,.9,.4]);tubo([(x*.30,-.43,.50),(x*.44,-.41,.50),(x*.49,-.1,.48)],.011,le,s.H);esfera(.045,(x*.53,-.03,.25),le,s.H)
        tubo([(-.05,-.44,.49),(0,-.455,.51),(.05,-.44,.49)],.013,le,s.H);esfera(.062,(0,-.43,.375),f('cf7fbf',.3),s.H,(1,1,.9))
        s.miembros(ba,s.piel,None,None,de,0,.1);s.chan=[]
        for x in(-1,1):
            z=vacio((x*.14,-.05,.02),s.r);capsula(.06,.2,s.piel,loc=(0,.05,.09),pa=z);caja((.14,.26,.09),(0,-.03,.05),s.piel,.04,z)
            if x>0:suela(z,f) # la otra la trae en la mano
            s.chan.append(z)
        s.cara,s.tex=plano_cara(.86,.80,imagen('lola',{}),.4,s.H,(0,-.4035,.42));s.l=[None]*4
def suela(z,f):
    caja((.17,.33,.045),(0,-.04,-.01),f('e01f70',.3),.02,z);caja((.15,.31,.02),(0,-.04,.018),f('ff6fae',.25),.01,z);tubo([(-.08,-.06,.0),(-.05,-.08,.10),(0,-.09,.125),(.05,-.08,.10),(.08,-.06,.0)],.026,f('10a5c0',.35),z);esfera(.035,(0,-.105,.145),f('f5b820',.4),z)
def rueda(p,r,h,k,pa=None,rot=(0,0,0)):
    c=[('f0b732','ffd979'),('b5281f','ffd979'),('e59a2c','ffe7a6'),('f6d77a','fff0c0')][k%4];z=vacio(p,pa,rot)
    cil(r,h,(0,0,0),N(c[0],.45,coat=.2),z,b=.03,seg=26);cil(r*.62,.012,(0,0,h/2),N(c[1],.6),z,b=.004,seg=20);return z
def hacer2(A):
    coleccion('bodega')
    pi_=N('5b5f74',.9,tex='ladrillo',esc=1.5,h2='4a4d63');ma=N('6b4630',.6,tex='madera',esc=7,h2='4c3020');vi=N('3a2a22',.7)
    caja((5.8,8.4,.1),(0,0,-.05),N('4e4a55',.75,tex='ruido',esc=3,h2='3a3742',bump=.4),0)
    caja((5.8,.1,5),(0,-4.05,2.5),pi_,0);caja((5.8,.1,5),(0,4.05,2.5),pi_,0)
    for x in(-2.85,2.85):caja((.1,8.2,5),(x,0,2.5),N('4d5066',.9),0)
    caja((5.8,8.4,.1),(0,0,4.95),vi,0)
    for i in range(5):caja((5.8,.2,.24),(0,-3.4+i*1.7,4.78),ma,.02)
    # escalera y puerta de arriba (pared del fondo)
    for i in range(8):caja((1.3,.42,.27*(i+1)),(-1.3,-.95-i*.375,.135*(i+1)),ma if i%2 else N('74503a',.6,tex='madera',esc=7,h2='54382a'),.015)
    caja((1.3,.5,2.16),(-1.3,-3.8,1.08),ma,.01)
    A['hueco']=N('ffb060',em=2.);caja((1.1,.03,2.2),(-1.3,-3.985,3.27),A['hueco'],0)
    for x in(-.6,.6):caja((.13,.14,2.35),(-1.3+x,-3.95,3.3),ma,.02)
    caja((1.4,.14,.14),(-1.3,-3.95,4.45),ma,.02)
    d=A['p3']=vacio((-1.85,-3.9,2.17));caja((1.1,.08,2.2),(.55,0,1.1),N('4a3040',.5,tex='madera',esc=-9,h2='36222f'),.015,d);esfera(.05,(.98,.08,1.05),N('d6a63a',.25,1),d)
    for q in(0,1):
        x=-1.3+(.62 if q else -.62);tubo([(x,-.75,1.05),(x,-3.7,3.15)],.045,ma)
        for i in range(4):cil(.03,.95,(x,-.95-i*.75,.75+i*.54),ma,seg=10)
    # estantes con quesos
    r=random.Random(11);n=0
    def estante(x,y,L,eje,zs):
        nonlocal n
        for z in zs:
            caja((L,.56,.06) if eje=='x' else (.56,L,.06),(x,y,z),ma,.012);m=int(L/.62)
            for i in range(m):
                q=-L/2+.31+i*(L-.62)/max(1,m-1);R_=r.uniform(.2,.27);h=r.uniform(.13,.24);p=(x+q,y,z+.03+h/2) if eje=='x' else (x,y+q,z+.03+h/2)
                rueda(p,R_,h,n);n+=1
                if r.random()<.45:rueda((p[0],p[1],p[2]+h/2+.08),R_*.8,.15,n+1);n+=1
        for q in(-1,1):
            for w in(-.25,.25):caja((.07,.07,zs[-1]+.5),(x+q*L/2,y+w,(zs[-1]+.5)/2) if eje=='x' else (x+w,y+q*L/2,(zs[-1]+.5)/2),vi,.01)
    estante(1.0,-3.65,2.9,'x',(.35,1.05,1.75,2.45,3.15));estante(2.5,-.2,5.4,'y',(.35,1.05,1.75,2.45));estante(-2.5,1.6,3.6,'y',(.35,1.05,1.75,2.45));estante(-.0,3.7,4.6,'x',(.35,1.05,1.75,2.45,3.15))
    coleccion('foco');A['foco']=N('ffe0a0',.3,em=.01);cil(.012,1.5,(.45,.2,4.1),vi);cil(.04,.09,(.45,.2,3.33),vi);esfera(.085,(.45,.2,3.22),A['foco'],esc=(1,1,1.2));A['cordon']=cil(.007,1.1,(.62,.2,2.75),N('e9e2d2',.6),seg=8);torno([(0,0),(.09,-.05),(.2,-.16)],(.45,.2,3.45),N('2a7a6a',.4),seg=24)
    coleccion('bodega')
    for x,y in((-2.8,-4),(2.8,-4),(2.8,4)):
        sx=1 if x<0 else -1;sy=1 if y<0 else -1
        for k in range(1,5):tubo([(x,y+sy*k*.22,4.8),(x+sx*k*.1,y+sy*k*.1,4.8-k*.08),(x+sx*k*.22,y,4.8)],.005,N('cfd6e8',.9))
    for q,h,s,sz in(('b1','ffe0bc',True,.3),('b2','35d6ee',False,1),('b3','ff7a3a',False,1)):A[q]=luz('AREA',(0,0,0),0,h,sz,sombra=s)
    A['b4']=luz('POINT',(0,0,0),0,'ff8fd0',.6,sombra=False);A['bf']=luz('POINT',(.45,.2,3.0),0,'ffcf86',.25,sombra=False);A['bp']=luz('SPOT',(-1.3,-3.6,4.2),0,'ffb878',.2,(-.6,1,0),75)
    A['bn']=luz('POINT',(.3,.6,3.6),0,'5f7cff',1,sombra=False)
    coleccion('ojos');em=N('ff9ad8',em=9);A['ojos']=vacio();[esfera(.045,(x,0,0),em,A['ojos'],(1.25,.5,1)) for x in(-.17,.17)]
    # ------ objetos
    g=lambda h,e=.3:N(h,.45,em=e*.5)
    coleccion('chancla');h=A['chancla']=vacio();suela(vacio((0,.04,0),h),g)
    coleccion('rueda');A['rueda']=vacio();rueda((0,0,0),.26,.2,0,A['rueda'])
    am=N('ffc637',.28,em=.12,coat=.6)
    coleccion('queso');h=A['queso']=vacio();torno([(0,.045),(.18,.045),(.25,.03),(.275,.0),(.27,-.01),(0,-.01)],(0,0,0),am,h,seg=54,ondas=.07)
    for i in range(7):a=i*.9;esfera(.02+.008*(i%3),(.17*math.cos(a)*(1-.4*(i%2)),.17*math.sin(a)*(1-.4*(i%2)),.045),N('e29a1c',.4),h,(1,1,.35))
    co=N('d99a4e',.65,tex='ruido',esc=10,h2='b87430')
    for nm in('taj1','taj2'):
        coleccion(nm);h=A[nm]=vacio();bm=bmesh.new();F=[[bm.verts.new((x,zz,y)) for x,y in((0,-.2),(.1,.1),(0,.125),(-.1,.1))] for zz in(0,.03)];bm.faces.new(F[0]);bm.faces.new(F[1][::-1])
        for k in range(4):bm.faces.new((F[0][k],F[1][k],F[1][(k+1)%4],F[0][(k+1)%4]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);obj('s',malla(bm,liso=False),pa=h,m=am);tubo([(-.11,.01,.11),(0,.01,.14),(.11,.01,.11)],.03,co,h)
        for x,z,l in((-.05,.0,.09),(.03,-.06,.12)):capsula(.012,l,am,loc=(x,.0,z-l-.05),pa=h,seg=8)
    coleccion('cel2');h=A['cel2']=vacio();caja((.40,.035,.80),(0,.02,0),N('16171d',.25,coat=.5),.03,h);caja((.365,.01,.75),(0,0,0),N('3a1022',.4,em=.8),.02,h);bl=N('ffffff',em=2.2);os2=N('20150f',.8)
    texto('3:33',.13,(0,-.008,.25),bl,pa=h,ex=.001);caja((.33,.008,.36),(0,-.006,-.03),N('f6f1e6',em=.9),.02,h)
    for t,z,s,m in(('PEDIDO NUEVO',.11,.036,N('d92a1c',em=.4)),('2 PIZZAS',.04,.062,os2),('CALLE FINAL #13',-.03,.034,os2),('ÁTICO',-.10,.06,N('d92a1c',em=.4)),('SUBE SOLO',-.17,.026,N('8a8178',.8))):texto(t,s,(0,-.013,z),m,pa=h,ex=.001)
    caja((.30,.008,.085),(0,-.006,-.29),N('2fbf62',em=1.2),.02,h);texto('ACEPTAR',.042,(0,-.013,-.29),bl,pa=h,ex=.001)
    # ventana redonda del atico con sombra; hueco negro detras de la puerta del sotano
    coleccion('atico');A['lat']=N('ff9a3a',em=.01);torno([(0,-.01),(.41,-.01),(.41,.01),(0,.01)],(0,3.845,6.75),A['lat'],rot=(math.pi/2,0,0));ne=N('05040a',1);h=A['sombra']=vacio((0,3.82,6.62));caja((.30,.02,.27),(0,0,.0),ne,.008,h);caja((.38,.02,.2),(0,0,-.2),ne,.008,h)
    for x in(-1,1):caja((.05,.02,.12),(x*.11,0,.17),ne,.004,h,(0,x*.3,0))
    coleccion('hueco');caja((1.18,.02,2.3),(0,4.435,1.16),N('02030a',1),0);A['humo']=N('2f58ff',em=.5);caja((1.18,.012,.5),(0,4.42,.2),A['humo'],0)
    A['luzesc']=luz('POINT',(1.98,2.9,3.35),0,'ff7a30',.15,sombra=False)
    return A
