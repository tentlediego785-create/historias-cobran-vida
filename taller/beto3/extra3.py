# lo nuevo de la parte 3: don Michi (el gato dueno), el atico, la escoba, la llamada de mama
from extra import *
class Michi(Gente):
    def __init__(s):
        s.q='michi';coleccion('michi');s.r=vacio();s.B=vacio((0,0,.78),s.r);s.H=vacio((0,0,.60),s.B)
        na=N('e07a24',.6);bl=N('fff0dc',.6);os_=N('a8480f',.6);ro=N('f08a94',.45);az=N('1f4fb8',.4,coat=.3);az2=N('ffc83a',.45);s.piel=na
        caja((.98,.78,.80),(0,0,.42),na,.19,s.H,seg=9)
        for x in(-1,1):
            # orejas puntiagudas (de lejos parecen cuernos)
            torno([(0,.36),(.03,.33),(.12,.14),(.18,0),(.0,-.04)],(x*.31,.0,.76),na,s.H,(0,x*.20,0),4+20,(1,.6,1));torno([(0,.27),(.06,.13),(.115,0),(0,0)],(x*.31,-.065,.775),ro,s.H,(.06,x*.20,0),20,(1,.35,1))
            for k in range(3):tubo([(x*.17,-.43,.30-k*.035),(x*.42,-.50,.33-k*.07),(x*.66,-.45,.33-k*.11)],.0075,N('fffaf0',.5),s.H,rs=[1,.8,.3])
            caja((.012,.30,.07),(x*.49,.02,.52),os_,.004,s.H);caja((.012,.26,.07),(x*.49,.02,.34),os_,.004,s.H)
        for y in(-.05,.13,.30):caja((.52-abs(y)*.5,.075,.012),(0,y,.822),os_,.004,s.H)
        esfera(.05,(0,-.415,.315),ro,s.H,(1.3,.8,.85))
        # monoculo
        or_=N('ffc23a',.2,1);dona(.135,.016,(.172,-.42,.484),or_,s.H,(math.pi/2,0,0));tubo([(.30,-.42,.44),(.40,-.42,.25),(.37,-.38,.0),(.26,-.30,-.12)],.006,or_,s.H)
        # cuerpo, camisa y corbata
        caja((.60,.42,.72),(0,0,.24),na,.19,s.B,seg=8);caja((.40,.06,.56),(0,-.19,.24),bl,.03,s.B,seg=5)
        for x in(-1,1):caja((.17,.05,.10),(x*.10,-.235,.555),N('ffffff',.5),.02,s.B,(.2,0,x*.12+0)).rotation_euler=(.2,x*.35,0)
        z=s.corb=vacio((0,-.245,.52),s.B);caja((.12,.07,.10),(0,-.01,0),az,.03,z,top=.8);bm=bmesh.new();pts=[(-.045,-.04),(.045,-.04),(.095,-.36),(0,-.45),(-.095,-.36)]
        F=[[bm.verts.new((x,y,zz)) for x,zz in pts] for y in(-.035,.0)];bm.faces.new(F[0]);bm.faces.new(F[1][::-1]);[bm.faces.new((F[0][k],F[1][k],F[1][(k+1)%5],F[0][(k+1)%5])) for k in range(5)]
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);obj('co',malla(bm,liso=False),pa=z,m=az)
        for k in(0,1,2):caja((.105+k*.02,.006,.025),(0,-.038,-.12-k*.09),az2,.002,z,(0,.45,0))
        # cola
        s.cola=vacio((0,.2,.02),s.B);tubo([(0,0,0),(.05,.25,-.05),(.28,.40,.15),(.40,.38,.50),(.28,.36,.78)],.065,na,s.cola,rs=[1,1,1,.95,.7]);esfera(.062,(.29,.36,.76),bl,s.cola,(1,1,1.4))
        s.br={};s.pi={}
        for n,x in(('R',-1),('L',1)):
            u=capsula(.10,.27,na,.09,pa=s.r);f=capsula(.092,.20,na,.085,pa=s.r);h=vacio((0,0,.24),f);esfera(.118,(0,0,.03),bl,h,(1,.8,1))
            for i in range(3):esfera(.045,((i-1)*.062,-.01,.125-.012*abs(i-1)),bl,h);esfera(.021,((i-1)*.06,-.052,.125-.012*abs(i-1)),ro,h,(1,.6,1.1))
            esfera(.045,(0,-.082,.03),ro,h,(1.15,.45,.9));s.br[n]=(u,f,{'abierta':h},x)
            t=capsula(.125,.32,na,.11,pa=s.r);c=capsula(.11,.30,na,.10,pa=s.r);z=vacio(pa=s.r);caja((.22,.32,.13),(0,-.06,.065),bl,.06,z,seg=5);s.pi[n]=(t,c,z,x)
        s.cara,s.tex=plano_cara(.86,.80,imagen('michi',{}),.05,s.H,(0,-.3945,.42));s.l=[None]*4
def pez(p,rot,pa,e=1):
    z=vacio(p,pa,rot);z.scale=(e,)*3;m=N('7fa6c8',.25,.3,coat=.6);esfera(.075,(0,0,0),m,z,(1.5,.55,.3));bm=bmesh.new();V_=[bm.verts.new(q) for q in((.09,0,.005),(.18,.06,.005),(.155,0,.005),(.18,-.06,.005))];bm.faces.new(V_);o=obj('co',malla(bm,liso=False),pa=z,m=m);o.modifiers.new('s','SOLIDIFY').thickness=.015
    esfera(.014,(-.07,-.012,.022),N('ffffff',.4),z);esfera(.008,(-.073,-.014,.034),N('101010',.4),z)
def carton(x,y,z,w,d,h,g=0,t=None,lado=-1):
    ca=N('c49a62',.8,tex='ruido',esc=6,h2='b0864f');v=vacio((x,y,z),None,(0,0,g));caja((w,d,h),(0,0,h/2),ca,.012,v);caja((w*.16,d+.006,h+.006),(0,0,h/2),N('e0c48e',.5),.003,v)
    if t:texto(t,min(.13,w/len(t)*1.25),(0,lado*(d/2+.006),h*.45),N('3a2414',.8),(math.pi/2,0,0 if lado<0 else math.pi),v,.002)
def hacer3(A):
    coleccion('desvan');ma=N('6e4a34',.65,tex='madera',esc=6,h2='4d3224');vi=N('4a3226',.7,tex='madera',esc=5,h2='38251c');pa=N('5a4038',.75,tex='madera',esc=-4,h2='463029')
    caja((6,8.6,.1),(0,0,-.05),N('7a5236',.5,tex='madera',esc=4,h2='5a3a28',bump=.2),0)
    for i in range(14):caja((.014,8.6,.004),(-2.8+i*.43,0,.001),N('24160f',.9),0)
    for sx in(-1,1):
        caja((.1,8.4,1.6),(sx*2.9,0,.8),pa,0);caja((4.15,8.4,.1),(sx*1.45,0,2.95),pa,0,rot=(0,sx*.768,0))
        for i in range(7):caja((4.05,.13,.16),(sx*1.38,-3.75+i*1.25,2.87),ma,.015,rot=(0,sx*.768,0));caja((.12,.13,1.6),(sx*2.82,-3.75+i*1.25,.8),ma,.015)
    for i in range(7):caja((2.3,.12,.14),(0,-3.75+i*1.25,3.28),ma,.015)
    caja((.18,8.4,.2),(0,0,4.18),ma,.02)
    for i in range(14):
        for y in(-4.05,4.05):caja((.425,.1,4.6),(-2.8+i*.43,y,2.3),(pa,vi)[i%2],.006)
    # ventana redonda con luna
    A['vid']=N('5f86ff',em=1.6);torno([(0,-.01),(.80,-.01),(.80,.01),(0,.01)],(0,-3.98,2.35),A['vid'],rot=(math.pi/2,0,0));A['lun']=N('fff3cf',em=3.2);torno([(0,-.01),(.34,-.01),(.34,.01),(0,.01)],(.30,-3.965,2.62),A['lun'],rot=(math.pi/2,0,0))
    dona(.83,.075,(0,-3.95,2.35),ma,rot=(math.pi/2,0,0),seg=48);caja((.045,.05,1.6),(0,-3.94,2.35),ma,.008);caja((1.6,.05,.045),(0,-3.94,2.35),ma,.008)
    # puerta
    A['hued']=N('ffb060',em=1.2);caja((1.05,.02,2.15),(-1.05,3.985,1.08),A['hued'],0)
    for x in(-.58,.58):caja((.12,.14,2.25),(-1.05+x,3.95,1.12),ma,.02)
    caja((1.35,.14,.13),(-1.05,3.95,2.25),ma,.02);d=A['pd']=vacio((-1.57,3.90,0));caja((1.04,.07,2.13),(.52,0,1.07),N('4a3040',.5,tex='madera',esc=-9,h2='36222f'),.015,d);esfera(.05,(.93,-.08,1.0),N('d6a63a',.25,1),d)
    # cajas y tiliches
    for a in((-2.2,-3.3,0,.95,.8,.75,.15,'NAVIDAD',1),(-2.25,-3.3,.75,.7,.6,.5,-.2,'COSAS',1),(2.15,-3.2,0,1.0,.8,.65,-.15,'NO ABRIR',1),(2.2,-3.25,.65,.75,.6,.55,.2,'CABLES',1),(2.3,-1.7,0,.8,.8,.6,-.4,'RECIBOS',1),(-2.35,-1.4,0,.75,.75,.55,.5,'LIBROS',1),
      (1.35,3.45,0,1.0,.8,.8,.08,'ROPA',-1),(1.3,3.5,.8,.8,.65,.6,-.1,'NO ABRIR',-1),(2.3,3.1,0,.8,.8,.95,-.3,'FOTOS',-1),(2.2,1.5,0,.8,.8,.7,-.5,'DISCOS',-1),(-2.4,3.2,0,.75,.75,.9,.2,'TAZAS',-1),(-2.35,1.6,0,.8,.7,.6,.5,'JUGUETES',-1),(1.4,3.5,1.4,.55,.5,.4,.3,'???',-1)):carton(*a)
    for x,y in((2.3,.2),):cil(.05,1.5,(x,y,.8),N('c9a050',.3,.8));cil(.2,.05,(x,y,.03),N('c9a050',.3,.8));torno([(.13,.3),(.30,0),(.29,0),(.12,.29)],(x,y,1.5),N('f0c890',.6,em=.5))
    esfera(.27,(-2.25,.1,.78),N('3f7fae',.4,tex='ruido',esc=5,h2='5f9a56'));dona(.31,.018,(-2.25,.1,.78),N('c9a050',.3,.8),rot=(math.pi/2,0,0));cil(.05,.45,(-2.25,.1,.25),ma);cil(.22,.05,(-2.25,.1,.03),ma)
    for x,y in((-2.85,-4),(2.85,-4),(2.85,4),(-2.85,4)):
        sx=1 if x<0 else -1;sy=1 if y<0 else -1
        for k in range(1,6):tubo([(x,y+sy*k*.24,1.75),(x+sx*k*.12,y+sy*k*.12,1.72-k*.05),(x+sx*k*.25,y,1.75+k*.2)],.005,N('dfe6f5',.9))
        for a in range(4):tubo([(x,y+sy*.02,1.75),(x+sx*1.2*math.sin(a*.5),y+sy*1.2*math.cos(a*.5),1.7+a*.28)],.005,N('dfe6f5',.9))
    for (h,y) in((.55,-2.4),(.8,1.9)): # telaranas en las vigas
        for k in range(1,5):tubo([(-.2*k,y,3.25),(0,y,3.25-.16*k*h),(.2*k,y,3.25)],.005,N('dfe6f5',.9))
    for q,h,s_,sz in(('d1','ffe0bc',True,.3),('d2','35d6ee',False,1),('d3','ff7a3a',False,1)):A[q]=luz('AREA',(0,0,0),0,h,sz,sombra=s_)
    A['d4']=luz('POINT',(0,0,0),0,'ffb060',.4,sombra=False);A['dl']=luz('SPOT',(.2,-3.7,2.7),0,'8fb0ff',.5,(0,1.2,.3),80);A['dn']=luz('POINT',(0,0,3.0),0,'7f8cff',1,sombra=False);A['dw']=luz('POINT',(1.7,.4,2.1),0,'ffb866',.3,sombra=False)
    coleccion('baul');z=A['baul']=vacio((0,-1.9,0));b=N('7a2f2a',.5,tex='madera',esc=7,h2='5a201e');la=N('d6a63a',.3,1);caja((1.25,.8,.42),(0,0,.21),b,.03,z);caja((1.29,.84,.13),(0,0,.475),b,.05,z)
    for x in(-.45,.45):caja((.09,.86,.56),(x,0,.27),la,.012,z)
    caja((.16,.05,.18),(0,.41,.38),la,.02,z);caja((.95,.6,.07),(0,0,.555),N('5a2f8a',.8),.03,z)
    # silueta con "cuernos"
    coleccion('silueta');ne=N('05040a',1);h=A['sil']=vacio((0,-3.86,2.18));caja((.72,.02,.56),(0,0,0),ne,.008,h);esfera(.40,(0,0,-.72),ne,h,(1,.02,1.25));esfera(.10,(.47,0,-.45),ne,h,(.7,.05,2.2),(0,.35,0))
    for x in(-1,1):torno([(0,.42),(.05,.32),(.15,.05),(.16,0),(0,-.05)],(x*.25,0,.27),ne,h,(0,x*.16,0),16,(1,.08,1))
    coleccion('miradas');em_=N('c8ff4a',em=9);A['mir']=vacio();[esfera(.05,(x,0,0),em_,A['mir'],(1.3,.5,.9)) for x in(-.13,.13)]
    # escoba
    coleccion('escoba');h=A['escoba']=vacio();cil(.02,1.35,(0,0,.2),N('b07a42',.5,tex='madera',esc=-9,h2='8a5a2e'),h);cil(.05,.1,(0,0,-.5),N('c9241c',.5),h);torno([(.05,-.52),(.11,-.62),(.17,-.92),(0,-.92)],(0,0,0),N('e2b84e',.9,tex='ruido',esc=20,h2='b98a2c'),h,seg=36,esc=(1.25,.6,1),ondas=.08)
    # telarana en la gorra
    coleccion('tela');h=A['tela']=vacio();w=N('eef2ff',.8)
    for a in range(5):tubo([(-.42,-.46,1.02),(-.42+.5*math.sin(a*.4)*.8,-.475,1.02-.5*math.cos(a*.4))],.004,w,h)
    for k in range(1,4):tubo([(-.42+k*.15*.8*math.sin(a*.4),-.478,1.02-k*.15*math.cos(a*.4)) for a in range(5)],.004,w,h)
    ar=N('1a1420',.5);esfera(.03,(-.30,-.52,.62),ar,h);esfera(.018,(-.30,-.53,.585),ar,h)
    for x in(-1,1):
        for k in range(4):tubo([(-.30,-.52,.62),(-.30+x*.045,-.545,.645-k*.014),(-.30+x*.07,-.525,.61-k*.02)],.004,ar,h)
    tubo([(-.30,-.51,.62),(-.30,-.50,.9)],.003,w,h)
    # atun sobre la pizza
    coleccion('atun');h=A['atun']=vacio();[pez((.17*math.cos(a),.17*math.sin(a),.085),(0,0,a+.6),h,e) for a,e in((.3,1.),(1.6,.85),(2.9,1.),(4.1,.9),(5.3,.85))];pez((0,0,.10),(0,0,.4),h,1.1)
    # llamada de mama
    coleccion('cel3');h=A['cel3']=vacio();caja((.40,.035,.80),(0,.02,0),N('16171d',.25,coat=.5),.03,h);caja((.365,.01,.75),(0,0,0),N('5a1038',.4,em=.8),.02,h);bl=N('ffffff',em=2.2);r_=N('ff4a5a',em=2.);T_=lambda t,s_,z,m:texto(t,s_,(0,-.013,z),m,pa=h,ex=.001)
    T_('4:00',.11,.29,bl);T_('MAMÁ',.10,.165,N('ffd23a',em=2.4))
    for x in(-.034,.034):cil(.045,.008,(x,-.008,.045),r_,h,(math.pi/2,0,0),b=.002)
    caja((.098,.008,.098),(0,-.008,.005),r_,.002,h,(0,math.pi/4,0));T_('47',.15,-.115,bl);T_('LLAMADAS PERDIDAS',.032,-.205,bl)
    for x,m in((-.09,N('2fd05f',em=1.6)),(.09,N('ff2f3a',em=1.6))):cil(.05,.01,(x,-.008,-.29),m,h,(math.pi/2,0,0),b=.002)
    return A
