# lo nuevo de la parte 4: la mama de Beto, la cobija, los frijoles, la plancha, el gato en la caja
from extra3 import *
class Mama(Gente):
    def __init__(s):
        s.q='mama';coleccion('mama');s.r=vacio();s.B=vacio((0,0,.78),s.r);s.H=vacio((0,0,.60),s.B)
        piel=mat('b8794f',.45);s.cabeza(piel);ba=N('0f8a8a',.5);b2=N('0b6c70',.5);de=N('ffd23f',.55);fl=N('ff5fa0',.5);bl=N('fff6e4',.5);ce=N('ff9a2e',.5);or_=N('ffc23a',.2,1);pe=N('17100e',.42,coat=.3)
        caja((.68,.46,.62),(0,0,.32),ba,.17,s.B,seg=7);torno([(.30,.05),(.35,-.12),(.41,-.34),(.44,-.50),(.42,-.52),(.2,-.5),(0,-.48)],(0,0,0),ba,s.B,seg=60,esc=(1.05,.8,1),ondas=.03);dona(.425,.022,(0,0,-.50),b2,s.B,seg=48).scale=(1.06,.81,1)
        # delantal amarillo con flores y bolsillo
        caja((.46,.03,.36),(0,-.232,.33),de,.014,s.B);torno([(.0,.0),(.25,.0),(.30,-.22),(.29,-.36),(.0,-.38)],(0,-.13,.13),de,s.B,seg=40,esc=(1,.80,1));caja((.24,.03,.13),(0,-.366,-.08),N('ffe48a',.55),.012,s.B,(-.18,0,0))
        for x in(-1,1):tubo([(x*.19,-.245,.48),(x*.21,-.2,.6),(x*.17,-.02,.67)],.024,de,s.B)
        def flor(p,k=1.,pa=s.B):
            z=vacio(p,pa,(math.pi/2,0,0));z.scale=(k,)*3
            for i in range(5):a=i*1.2566;esfera(.024,(.03*math.cos(a),.03*math.sin(a),0),fl,z,(1,1,.4))
            esfera(.02,(0,0,.006),bl,z,(1,1,.5))
        for p in((-.13,-.250,.42),(.12,-.250,.38),(-.03,-.250,.26)):flor(p)
        for p in((-.27,-.215,.50),(.275,-.215,.47),(.29,-.21,.24),(-.29,-.21,.22)):flor(p,.75)
        dona(.19,.04,(0,0,.61),b2,s.B)
        # pelo recogido con chongo, pasadores y aretes
        caja((.98,.62,.42),(0,.12,.60),pe,.13,s.H,seg=6);caja((.975,.84,.16),(0,.0,.835),pe,.077,s.H,seg=6)
        for x in(-1,1):tubo([(x*.02,-.40,.90),(x*.22,-.435,.83),(x*.42,-.40,.74),(x*.49,-.25,.60)],.055,pe,s.H,rs=[1,1.05,.9,.5]);dona(.085,.017,(x*.545,-.02,.20),or_,s.H,(math.pi/2,0,.3*x));esfera(.03,(x*.535,-.02,.30),or_,s.H)
        esfera(.27,(0,.06,1.10),pe,s.H,(1.1,1,.9));dona(.17,.035,(0,.06,.95),ce,s.H)
        z=vacio((.30,-.40,.93),s.H,(.3,0,0));[esfera(.05,(.062*math.cos(i*1.2566),0,.062*math.sin(i*1.2566)),fl,z,(1,.45,1)) for i in range(5)];esfera(.04,(0,-.02,0),de,z,(1,.6,1))
        esfera(.066,(0,-.43,.375),mat('a96a44',.45),s.H,(1,1,.9))
        s.miembros(ba,s.piel,s.piel,lambda z:None,b2,0,.102)
        for n,(t,c,z,x) in s.pi.items():
            capsula(.065,.16,s.piel,loc=(0,.03,.08),pa=z);caja((.15,.27,.09),(0,-.04,.065),s.piel,.04,z);suela(vacio((0,0,.022),z),lambda h,e=0:N(h,.45))
        s.cara,s.tex=plano_cara(.86,.80,imagen('mama',{}),.05,s.H,(0,-.4035,.42));s.l=[None]*4
def hacer4(A):
    co1=N('c8322f',.9,tex='ajedrez',esc=6,h2='f0dcc0')
    coleccion('cobija');h=A['cobija']=vacio();torno([(.17,.70),(.30,.66),(.42,.52),(.47,.25),(.49,-.1),(.52,-.42),(.50,-.44),(.45,-.1)],(0,0,0),co1,h,seg=60,esc=(1.06,.92,1),ondas=.022);dona(.24,.07,(0,-.0,.66),co1,h).scale=(1.1,1,1)
    coleccion('olla');h=A['olla']=vacio();ba=N('2f5fb8',.35,coat=.6);torno([(0,-.17),(.22,-.17),(.27,-.12),(.28,.13),(.295,.15),(.27,.15),(.255,.1),(0,.1)],(0,0,0),ba,h,seg=40);fr=N('5a2c1c',.3,coat=.6);r=random.Random(3)
    for i in range(46):a=r.uniform(0,6.28);q=.225*math.sqrt(r.random());esfera(.034,(q*math.cos(a),q*math.sin(a),.115),fr,h,(1.3,.8,.7),(0,0,r.uniform(0,3)))
    for x in(-1,1):dona(.06,.017,(x*.32,0,.05),ba,h,(0,0,0))
    tubo([(.08,0,.10),(.17,.03,.22),(.25,.05,.30)],.017,N('b07a42',.5),h)
    coleccion('plancha');h=A['plancha']=vacio();caja((.16,.05,.26),(0,0,0),N('e8eaf0',.2,.9),.02,h);caja((.14,.09,.22),(0,-.06,0),N('ff5f7f',.35,coat=.4),.035,h);tubo([(0,-.09,-.09),(0,-.17,-.07),(0,-.17,.08),(0,-.09,.09)],.022,N('3a3a48',.5),h)
    coleccion('cajagato');h=A['cajagato']=vacio();ca=N('c49a62',.8,tex='ruido',esc=6,h2='b0864f');cz=N('8a6538',.9)
    for sx in(-1,1):caja((.025,.72,.80),(sx*.46,0,.40),ca,.005,h);caja((.94,.025,.80),(0,sx*.36,.40),ca,.005,h);caja((.26,.70,.02),(sx*.575,0,.75),ca,.005,h,(0,sx*.5,0))
    caja((.92,.70,.02),(0,0,.40),cz,0,h)
    for i,t in enumerate(('AQUÍ NO','HAY GATO')):texto(t,.155,(0,-.378,.56-i*.20),N('3a2414',.8),pa=h,ex=.002)
    def pant(nm,num):
        coleccion(nm);h=A[nm]=vacio();caja((.40,.035,.80),(0,.02,0),N('16171d',.25,coat=.5),.03,h);caja((.365,.01,.75),(0,0,0),N('5a1038',.4,em=.8),.02,h);bl=N('ffffff',em=2.2);r_=N('ff4a5a',em=2.);T_=lambda t,s_,z,m:texto(t,s_,(0,-.013,z),m,pa=h,ex=.001)
        T_('4:01',.11,.29,bl);T_('MAMÁ',.10,.165,N('ffd23a',em=2.4));T_(num,.24,-.04,bl);T_('LLAMADAS PERDIDAS',.032,-.205,bl)
        for x,m in((-.09,N('2fd05f',em=1.6)),(.09,N('ff2f3a',em=1.6))):cil(.05,.01,(x,-.008,-.29),m,h,(math.pi/2,0,0),b=.002)
    pant('p48','48');pant('p49','49')
    coleccion('dospi');h=A['dospi']=vacio();ca=N('e6d3ac',.7);c2=N('d2bb8c',.75);roj=N('c9241c',.5)
    for k in(0,1):caja((.62,.62,.085),(0,0,k*.095),ca,.012,h,(0,0,.06*k));caja((.63,.63,.02),(0,0,.035+k*.095),c2,.006,h,(0,0,.06*k))
    caja((.40,.004,.05),(0,-.313,.0),roj,0,h);texto("BRUNO'S",.10,(0,-.12,.143),roj,(0,0,.06),h,.002)
    return A
