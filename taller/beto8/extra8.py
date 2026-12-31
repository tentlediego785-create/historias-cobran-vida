# lo nuevo de la parte 8: gorrito de fiesta, chistera, uvas, huevos, reloj, humo y globos; la mama con ojos rojos
from extra7 import *
_cara7=GE.K.cara
def _car8(q,**k):
    if q!='mama' or not k.get('rojo'):return _cara7(q,**k)
    k=dict(k);k.pop('rojo');e=GE.K.EST['mama'];v=dict(e);e['iris']='ff1a1a'
    try:return _cara7('mama',**k)
    finally:e.update(v)
GE.K.cara=_car8
def hacer8(A,B,Q):
    r=random.Random(8);or_=N('ffc23a',.22,.9);bl=N('fff6e4',.5);ne=N('15131c',.35,coat=.5)
    # gorrito de fiesta sobre la gorra
    coleccion('cono');h=A['cono']=vacio((.0,.0,.93),B.H,(.04,.10,0));torno([(.25,0),(.0,.52)],(0,0,0),N('ff4f9a',.45),h,seg=40);dona(.25,.03,(0,0,.01),or_,h,seg=40)
    for i in range(4):
        z=.10+i*.105;q=.25*(1-z/.52);dona(q+.004,.016,(0,0,z),N(('ffd23a','2bd0e0')[i%2],.5),h,seg=32)
    esfera(.075,(0,0,.53),N('fff1b0',.6,em=.2),h)
    for i in range(10):a=i*.628;esfera(.035,(.06*math.cos(a),.06*math.sin(a),.53+.03*math.sin(a*3)),N('ffd23a',.6),h)
    # chistera del otro Beto
    coleccion('chistera');h=A['chistera']=vacio((0,0,.94),Q.H);torno([(0,.46),(.33,.46),(.345,.44),(.30,.02),(.47,.01),(.50,.05),(.48,-.02),(0,-.03)],(0,0,0),ne,h,seg=48);dona(.312,.034,(0,0,.06),N('d8172c',.4),h,seg=40)
    # copa con doce uvas y una suelta
    uv=[N('7a2fb0',.22,coat=.6),N('9a3fd0',.22,coat=.6),N('5f2496',.22,coat=.6)];coleccion('uvas');h=A['uvas']=vacio();cil(.11,.02,(0,0,-.22),or_,h);cil(.018,.16,(0,0,-.13),or_,h,seg=14);torno([(.0,-.05),(.09,-.03),(.155,.05),(.17,.11),(.155,.11),(.14,.06),(0,-.02)],(0,0,0),or_,h,seg=36)
    for i in range(12):
        k=0 if i<7 else(1 if i<11 else 2);a=i*(1.047 if k==0 else 1.571)+k*.5;q=(.095,.055,0)[k] if i!=6 else 0;esfera(.050,(q*math.cos(a),q*math.sin(a),.12+k*.065),uv[i%3],h)
    tubo([(0,0,.26),(.02,0,.33),(.06,0,.36)],.010,N('5a8a2a',.6),h)
    coleccion('uva1');h=A['uva1']=vacio();esfera(.062,(0,0,0),uv[1],h)
    # carton con doce huevos y uno suelto
    ca=N('a99ab8',.9,tex='ruido',esc=14,h2='8d7f9e');hv=[N('fff0dc',.4),N('f0c9a0',.45)]
    def huevo(p,k,pa,m):torno([(k*math.sin(math.pi*i/16)*(1-.16*(-math.cos(math.pi*i/16))),-k*1.28*math.cos(math.pi*i/16)) for i in range(17)],p,m,pa,seg=24)
    coleccion('huevos');h=A['huevos']=vacio();caja((.80,.32,.07),(0,0,-.03),ca,.02,h);A['doce']=[]
    for i in range(12):
        x=-.32+(i%6)*.128;y=-.07 if i<6 else .07;dona(.058,.014,(x,y,.008),ca,h,seg=18);huevo((x,y,.055),.056,h,hv[i%2])
    coleccion('huevo1');h=A['huevo1']=vacio();huevo((0,0,0),.085,h,hv[0])
    # reloj
    coleccion('reloj');h=A['reloj']=vacio();cil(.70,.14,(0,.02,0),N('8a2a1c',.4,coat=.5),h,(math.pi/2,0,0),b=.04,seg=64);dona(.62,.05,(0,-.06,0),or_,h,(math.pi/2,0,0),seg=64);cil(.58,.03,(0,-.06,0),N('fff3dc',.6,em=.15),h,(math.pi/2,0,0),seg=64)
    for i in range(12):
        a=i*math.pi/6
        if i%3:caja((.03,.02,.09),(.47*math.sin(a),-.085,.47*math.cos(a)),ne,.006,h,(0,a,0))
        else:texto(('12','3','6','9')[i//3],.19,(.43*math.sin(a),-.085,.43*math.cos(a)),N('c9241c',.5),pa=h,ex=.006)
    for k,L,w in(('mh',.27,.055),('mm',.42,.038)):
        v=A[k]=vacio((0,-.105 if k=='mh' else -.125,0),h);caja((w,.018,L),(0,0,L/2-.03),ne,.008,v);esfera(w*.75,(0,0,L-.02),ne,v,(1,.35,1.7))
    esfera(.05,(0,-.13,0),or_,h,(1,.5,1))
    for x in(-1,1):esfera(.17,(x*.42,.02,.66),or_,h,(1,.8,.9));tubo([(x*.3,0,-.6),(x*.42,0,-.82)],.045,or_,h)
    # humo
    coleccion('humo');A['humo']=[];hm=[N('f4ecff',.95,em=.22),N('d9c8f4',.95,em=.18),N('ffe9f4',.95,em=.22)]
    for i in range(34):
        a=r.uniform(0,6.283);z=r.uniform(-1,1);q=math.sqrt(1-z*z);A['humo'].append((esfera(r.uniform(.16,.30),(0,0,0),hm[i%3]),V((q*math.cos(a)*.62,q*math.sin(a)*.4,z*.85)),r.uniform(.8,1.25)))
    # globos y serpentinas al fondo
    coleccion('globos')
    for x,y,z,c in((-2.45,1.1,2.75,'ffc23a'),(-2.05,1.3,3.15,'ff4f9a'),(-2.75,1.5,3.35,'2bd0e0'),(2.35,1.1,2.70,'2bd0e0'),(2.75,1.4,3.10,'ffc23a'),(2.05,1.6,3.30,'ff4f9a'),(-1.0,2.4,3.0-.55,'8a5aff'),(.95,2.5,2.35,'ffc23a')):
        esfera(.26,(x,y,z),N(c,.18,coat=.9),esc=(1,1,1.18));cil(.03,.04,(x,y,z-.32),N(c,.3),seg=10);tubo([(x,y,z-.33),(x+.06,y,z-.7),(x-.04,y,z-1.05),(x+.03,y,z-1.4)],.006,bl)
    te=N('ffc23a',.25,.8,em=.35);texto('2027',.62,(-.1,1.05,2.72),te,ex=.05)
    for x in(-.72,.52):cil(.005,1.4,(x,1.05,3.7),bl,seg=6)
    return A
