# tomas de la parte 7. Usa el motor, los personajes y los lugares de ../beto a ../beto6
import sys,os,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__));VS=[os.path.join(AQ,'..',x) for x in('beto6','beto5','beto4','beto3','beto2','beto')];sys.path[:0]=[AQ];sys.path+=VS
import tomas
sp=importlib.util.spec_from_file_location('escenas6',os.path.join(VS[0],'escenas.py'));E6=importlib.util.module_from_spec(sp);sp.loader.exec_module(E6)
globals().update({k:v for k,v in vars(E6).items() if not k.startswith('__')})
sys.path.insert(0,AQ)
from extra7 import *
K=E6.K;Y=E6.Y;P=E6.P;hacer7(A,B);Q=Doble();P['doble']=Q;E2.QUIEN['o']='doble';E1.TODAS[:]=list(COL);OJ=[]
coleccion('ojos7')
for x in(-1,1):OJ.append(esfera(.052,(x*.172,-.425,.485),N('ff1c1c',em=2.2),Q.H,(1.2,.4,1)))
E1.TODAS[:]=list(COL)
HOYO={'caigo7','help','ropa','tiran','dress','subir','repente','prende','dice'}
AFUERA7={'inicio','abrir','propia','agarro','cavo','trampa','easy','bueno7','ay','cuerda'}
G7=[A[f'g{i}'] for i in range(1,7)];GE7=(55,55,70,75,120,0)
CD=lambda T_,ab=1.,q='chueca',**k:car('doble',T_,ab,q,**k)
def dob(x=0,y=Y,z=0,g=0,**k):Q.pon((x,y,z),g,**k)
def cabeza_en(k,z=0):K[k].H.location=(0,0,.60+z);K[k].H.rotation_euler.z=0
def publico(t,qu='sonrie',ab=1.,y=Y,**k): # esqueletos al fondo, en sus mesas
    COL['flaca'].hide_render=COL['musico'].hide_render=False
    cal('flaca',-1.55,y+2.15,0,.2,cab=(0,.06*sin(t*2),0),R=(-.4,-.45,1.15),L=(.4,-.45,1.15),cara=car('flaca',t,ab,qu,**k));cal('musico',1.55,y+2.15,0,-.2,cab=(0,-.06*sin(t*2),0),R=(-.4,-.45,1.15),L=(.4,-.45,1.15),cara=car('musico',t,ab,qu,**k))
def toma(n,t,u,T_):
    for i in range(4):A[f's{i+1}']=NOC[i]
    for x in SALA+BOD+DES+NOC:x.data.energy=0
    for x,e_ in zip(PF,(130,110,150)):x.data.energy=e_
    ho=n in HOYO;pn=n in AFUERA7;BG.inputs[1].default_value=.5 if pn else(.30 if ho else .42);brilloC(1);brilloL(1);rojo(0);A['faro'].data.energy=0
    A['p1'].data.color=rgb('ffe0bc')[:3];A['p2'].data.color=rgb('35d6ee')[:3];A['p3'].data.color=rgb('ff7a3a')[:3];A['p4'].data.color=rgb('7affa0')[:3]
    for o in('tajada','pala','vestido','cuerda','auricular','telefono'):A[o].parent=None;A[o].scale=(1,1,1);A[o].rotation_euler=(0,0,0);A[o].location=(0,0,0)
    for x,e_ in zip(G7,GE7):x.data.energy=e_
    em(A['nr'],1.3);em(A['nc'],1.3);A['lr7'].data.energy=0;A['lt7'].data.energy=170 if ho else 0;A['pu7'].rotation_euler.z=0;em(A['hue7'],3.)
    em(A['fu7'],1.4)
    for q in CAL:cabeza_en(q)
    B.r.rotation_euler=(0,0,0);A['aur'].location=(0,.09,.235);A['aur'].rotation_euler=(0,0,0);A['sudor'].parent=B.H
    w=.02*sin(T_*2.2);y=Y;C_=lambda ab=1.,q='sonrie',**k:car('calaca',T_,ab,q,**k);b_=lambda ab,q='x',**k:car('beto',T_,ab,q,**k)
    BA=['panteon','luz6'] if pn else(['hoyo','luz6'] if ho else ['local','luz6'])
    # ================= AFUERA, EN LA TUMBA
    if n in('inicio','agarro','easy'):
        a,b=temblor(t,.006 if n=='inicio' else 0);ob('pala',B.r,(.65,-.40,1.08),(0,pi+.06,0),1.05);kw=dict(L=(.63,-.34,1.08),mL='puno');cx=.2;d=3.6
        if n=='inicio':kw.update(cab=(.05+b,.05,.2*sin(t*2.2)),R=(-.22,-.50,1.34),cara=b_(1.3,'x',br=-1.,bh=.8,gx=.6*sin(t*3)))
        if n=='agarro':q=sv(0,.3,t);ob('pala',B.r,(.52,-.46,1.10+.18*q),(0,pi+.35,0),1.05);kw=dict(cab=(-.03,.08,0),R=(-.05,-.52,1.0),L=(.45,-.42,1.16+.18*q),mR='puno',mL='puno',cara=b_(.75,'chueca',br=.8,bh=.2));d=3.8;cx=.12
        if n=='easy':kw.update(cab=(.02,.16*sv(.6,.9,t),0),R=(-.42,-.50,1.40),mR='punta',cara=b_(.6,'sonrie',br=.3,bh=.4));d=3.2;cx=.12
        ver(*BA,'beto','gorro','pala');B.pon((a,y,0),0,cad=w,**kw);luces('panteon',(0,y,0),0,.9,1.);cam((cx+.1,y-d,1.72),(cx,y,1.76),46)
    elif n=='abrir':
        ver(*BA,'tumba','beto','gorro','pala');ob('pala',B.r,(.62,-.40,1.10),(0,pi+.05,0),1.05);B.pon((-1.0,-1.55,0),.45,cab=(.10,.05,.25),R=(-.35,-.42,1.35+.05*sin(t*7)),L=(.60,-.34,1.10),mL='puno',cad=w,cara=b_(1.2,'x',br=-.9,bh=.6,gx=.7,gy=.3));luces('panteon',(-.6,-1.6,0),0,.95,1.1);cam((-.45+.2*u,-6.9,1.75),(-.42,-1.4,1.38),40)
    elif n=='propia':
        ver(*BA,'tumba');luces('panteon',(0,-.9,-.5),0,.55,1.2);A['p4'].location=(0,-2.0,.15);A['p4'].data.energy=60;cam((-.35+.25*u,-5.0+.9*u,1.7),(0,-1.1,.85),40,.03-.03*u)
    elif n=='cavo':
        ver(*BA,'tumba','beto','gorro','pala','tierra');f=t*2*pi/.62;s=.5+.5*sin(f);ob('pala',B.r,(.10,-.55-.12*s,.72+.38*s),(-.55+.5*s,pi,.0),1.0);B.pon((-.98,-1.75,.0),1.15,cab=(.18-.12*s,.0,0),inc=.42-.30*s,R=(.02,-.50,.80+.38*s),L=(.18,-.58,.62+.38*s),mR='puno',mL='puno',cara=b_(.8,'chueca',br=.9,bh=.1))
        for o,a,q,v in A['tierra']:g_=(t/.62*1.+a*.03+.2)%1;o.location=(-.05+(.5+q)*1.7*g_*(.4+v),-1.95+.4*sin(a)*g_,.1+3.4*v*(g_-g_*g_))
        luces('panteon',(-.5,-1.8,0),0,.95,1.1);cam((.1,-6.7,1.85),(-.42,-1.6,1.25),40,.02*sin(f))
    elif n=='trampa':
        ver(*BA,'trampa','tumba');luces('panteon',(0,-1.95,-1.2),0,.75,.8);A['p4'].data.color=rgb('ffb060')[:3];A['p4'].location=(0,-2.9,.5);A['p4'].data.energy=22;cam((.25-.2*u,-4.4+.3*u,2.55),(0,-1.75,.22),42)
    elif n in('bueno7','ay','cuerda'): # se asoman al hoyo
        cp=V((0,-3.8,.35))
        if n=='bueno7':
            ver(*BA,'calaca','borde');q=sv(1.2,1.6,t);cal('calaca',0,-1.35,0,0,cab=(.30,.22*sv(.3,.7,t)*(1-q),0),inc=.28,R=(-.42,-.52,1.05),L=(.30,-.55,1.05+.45*sv(.4,.9,t)*(1-q)),mL='punta',cara=C_(1.2,'x',br=-.5,bh=.7,gy=.5))
        else:
            ver(*BA,'mama','borde','cuerda') if n=='cuerda' else ver(*BA,'mama','borde');q=n=='cuerda'
            if q:ob('cuerda',O.r,(-.36,-.66,1.52+.05*sin(t*8)),(.1,.12*sin(t*6),0),1.1)
            mama(t,0,-1.45,0,0,cab=(.26,.10*sin(t*3),0),inc=.24,R=(-.36,-.56,1.30+.05*sin(t*8)) if q else (-.20,-.55,1.20),mR='puno' if q else 'abierta',L=(.40,-.45,1.0),cara=car('mama',T_,.9 if t>1. or q else 0,'sonrie',br=-.3,bh=.5,gy=.5))
        mi=V((0,-1.35,1.72));dd=(mi-cp).normalized();A['borde'].location=cp+dd*1.0;A['borde'].rotation_euler=(math.asin(dd.z),0,0);luces('panteon',(0,-1.4,0),0,.85,1.1);cam(tuple(cp),tuple(mi),30)
    # ================= EN EL HOYO
    elif ho:
        yb=-1.0;kw={};L_=['beto'];z=0;c_=((.12,yb-3.1,1.72),(0,yb,1.72),46);kl=.85;ll=.8
        if n=='caigo7':
            L_+=['gorro'];q=min(1,t/.95);z=6.2*(1-q*q)*1.;f=t*22;reb=.10*abs(sin((t-.95)*14))*math.exp(-(t-.95)*6) if t>.95 else 0
            if t<.95:kw=dict(cab=(-.25,.15*sin(f),0),lado=.25*sin(t*9),R=(-.62,-.2,1.55+.2*sin(f)),L=(.62,-.2,1.55-.2*sin(f)),pie={'R':(-.28,-.35+.2*sin(f),.15),'L':(.28,-.35-.2*sin(f),.10)},cara=b_(1.5,'S',fija='S',br=-1.,bh=1.2))
            else:kw=dict(cab=(.25,.15,0),cad=-.42,R=(-.50,-.40,.42),L=(.50,-.40,.42),pie={'R':(-.30,-.62,.05),'L':(.30,-.62,.05)},cara=b_(.45,'triste',br=-1.,bh=.4))
            z+=reb;zc=max(1.35,z+1.2);c_=((.15,yb-4.1,zc+.35),(0,yb,zc),42)
        if n=='help':kw=dict(cab=(-.42,.05*sin(t*6),0),R=(-.42,-.25,1.72+.08*sin(t*14)),L=(.42,-.25,1.72-.08*sin(t*14)),cara=b_(1.4,'S',br=-1.,bh=1.1,gy=-.5));c_=((.15,yb-2.5,4.1),(0,yb+.05,1.35),40)
        if n=='ropa':kw=dict(cab=(-.12,.06*sin(t*7),0),R=(-.34,-.48,1.52+.05*sin(t*11)),L=(.34,-.48,1.52-.05*sin(t*11)),cara=b_(1.3,'A',br=-1.,bh=.9,gy=-.6))
        if n=='tiran':
            L_+=['vestido'];q=sv(.45,1.05,t);zz=4.6-3.35*q;ob('vestido',None,(.05*sin(t*6),yb-.05,zz-.12*q),(.15*sin(t*5)*(1-q),.25*sin(t*4)*(1-q),0),1.);kw=dict(cab=(-.38*(1-q)+.05*q,0,0),R=(-.5,-.3,1.72-.6*q),L=(.5,-.3,1.72-.6*q),cara=b_(1.35 if q<.8 else 0,'O' if q<.8 else 'x',br=-.6,bh=1.,gy=-.8*(1-q)));c_=((.12,yb-4.4,2.2),(0,yb,2.0-.35*q),40)
            if q>.98:ob('vestido',B.B,(0,0,.02),(0,0,0),1.)
        if n in('dress','subir'):
            L_+=['vestido'];ob('vestido',B.B,(0,0,.02),(0,0,0),1.)
            if n=='dress':kw=dict(cab=(.03,.10*sv(.5,.8,t),0),R=(-.52,-.30,.98),L=(.52,-.30,.98),cara=b_(.55,'chueca',br=.1,bh=.1));c_=((.1,yb-3.9,1.5),(0,yb,1.42),45)
            else:s=sin(t*9);kw=dict(cab=(-.08,.08*s,0),lado=.05*s,R=(-.30,-.42,1.50+.22*s),L=(.30,-.42,1.50-.22*s),mR='puno',mL='puno',cara=b_(1.2,'x',br=.9,bh=.2,gy=-.3));c_=((.1,yb-3.6,1.6),(0,yb,1.55),45)
        if n in('repente','prende','dice'):
            tp=W('a7','prende');lp_=T_-tp;on=0 if lp_<0 else (1 if lp_>.75 or int(lp_*13)%3!=1 else .08);L_+=['letrero7'];em(A['nr'],.05+1.4*on);em(A['nc'],.05+1.4*on);A['lr7'].data.energy=170*on;ll=.25+.75*on
            if n=='repente':kw=dict(cab=(.0,.05,.35*sin(t*3)),R=(-.40,-.40,1.15),L=(.40,-.40,1.15),cara=b_(1.25,'x',br=-.8,bh=.6,gx=.8*sin(t*3)));kl=.45
            if n=='prende':kw=dict(cab=(-.05,0,.55*sv(.5,.9,t)),R=(-.46,-.35,1.0+.5*sv(.5,.9,t)),L=(.46,-.35,1.0+.4*sv(.5,.9,t)),cara=b_(1.45,'O',br=-.6,bh=1.1,gx=.9*sv(.4,.7,t)));kl=.45;c_=((.15,yb-4.6,2.0),(0,yb,2.05),40)
            if n=='dice':L_.remove('beto');kl=.25;c_=((.3-.25*u,-3.9+1.0*u,1.5),(0,.6,2.15+.35*u),40)
        ver(*BA,*L_)
        if n!='dice':B.pon((0,yb,z),0,**{'cad':w,**kw})
        luces('panteon',(0,yb,z if n=='caigo7' else 0),0,kl,ll);cam(*c_)
    # ================= EN LA PIZZERIA: COSAS
    elif n=='horno':
        ver(*BA);A['g3'].data.energy=130;cam((-1.5+.2*u,-1.9+.3*u,1.75),(-2.05,2.4,1.55),40)
    elif n=='mesas':
        ver(*BA);cam((.75+.4*u,-4.3,2.0),(1.45,-.1,1.25),38)
    elif n in('clientes','muertos'):
        ver(*BA,'flaca','musico','tajada') if n=='clientes' else ver(*BA,'flaca','musico','beto','gorro');s=sin(t*7)
        if n=='clientes':
            ob('tajada',K['flaca'].r,(-.10,-.62,1.24+.06*s),(-.95,0,0),1.3);cal('flaca',-2.28,.62,-.02,.35,cab=(.06*s,.05,0),R=(-.10,-.55,1.06+.06*s),L=(.40,-.52,1.12),cara=car('flaca',T_,1.1,'x',fija='feliz' if s>0 else 'x',bh=.5));cal('musico',-1.02,.66,0,-.30,cab=(.05,-.08*s,0),R=(-.40,-.5,1.15),L=(.35,-.5,1.35+.06*s),mL='puno',cara=car('musico',T_,1.1,'sonrie',bh=.5));luces('panteon',(-1.6,.3,.1),0,.8,.7);cam((-1.45,-4.1,1.85),(-1.62,.4,1.42),40)
        else: # se le cae la cabeza
            q=max(0,t-.45);cae=min(1,(q/.42)**2);cal('musico',.72,-.55,0,-.30,cab=(0,0,0),R=(-.40,-.5,1.15 +.35*(cae>.5)),L=(.40,-.5,1.15+.35*(cae>.5)),cara=car('musico',T_,1.35,'O',fija='O' if q else 'sonrie',bh=.6));K['musico'].H.location=(-.10*cae,-.62*cae,.60-1.36*cae+.10*abs(sin(q*11))*(cae>=1)*math.exp(-(q-.42)*5));K['musico'].H.rotation_euler=(0,-.55*cae,0);COL['flaca'].hide_render=True
            B.pon((-.55,-1.0,0),.15,cad=w,cab=(.03,.12,-.35*sv(.5,.8,t)),R=(-.40,-.42,1.25),L=(.34,-.45,1.3),cara=b_(1.2,'chueca',br=-.7,bh=.9,gx=.8));luces('panteon',(0,-.8,0),0,.95,.9);cam((.02,-5.6,1.6),(.0,-.7,1.42),39)
    elif n=='suena':
        ver(*BA,'telefono');on=int(t*2.4)%2==0;g=on*1.;ob('telefono',None,(-.35,1.30,1.14),(0,.03*sin(t*70)*g,.15),1.15);A['aur'].location=(.012*sin(t*80)*g,.09,.25+.03*abs(sin(t*60))*g);A['aur'].rotation_euler=(0,.10*sin(t*66)*g,0);luces('panteon',(-.35,1.2,-.4),0,.55,.6);cam((-.15-.1*u,-.95+.2*u,1.72),(-.35,1.3,1.27),46,.02*sin(t*40)*g)
    elif n=='silueta': # el otro, a oscuras
        for x in G7:x.data.energy*=.10
        q=sv(1.6,2.1,t);BG.inputs[1].default_value=.10;ver('panteon','luz6','doble','auricular',*(['ojos7'] if t>1.75 else []));ob('auricular',Q.H,(.60,-.10,.32),(0,pi/2,.15),1.0);dob(0,y,0,0,cad=w,cab=(.16-.12*q,.04,0),L=(.50,-.22,1.60),mL='puno',R=(-.42,-.1,.85),cara=CD(T_,.8,'x',br=.6,rojo=1));luces('panteon',(0,y,0),0,.035,1.25);cam((.1,y-3.4+.5*u,1.45),(0,y,1.72),46)
    elif n=='abre':
        q=sv(.45,1.35,t);A['pu7'].rotation_euler.z=-1.5*q
        for x in G7:x.data.energy*=.45
        A['g6'].data.energy=900*q;em(A['hue7'],5.);BG.inputs[1].default_value=.25;ver(*BA,'doble');dob(1.95,4.2,0,.12,cad=w,cab=(.1,0,0),cara=CD(T_,.8));cam((2.72-.1*u,.55+.35*u,1.5),(1.88,3.4,1.32),28,.02)
        if q<.05:COL['doble'].hide_render=True
    # ================= EN LA PIZZERIA: PERSONAJES
    else:
        L_=[];kw={};z=0;d=3.2;l=46;mz=1.78;cz=1.70;k=.95;cx=0;pub=None;conf=False;quien='beto';x_=0;g=0
        if n=='notumba':quien='calaca';kw=dict(cab=(.03,.10*sin(t*2),0),R=(-.45,-.50,1.22),L=(.30,-.60,1.35+.05*sin(t*6)),mL='punta',cara=C_(1.,'sonrie',bh=.4));d=3.6
        if n=='negocio':
            ver(*BA,*CAL,'beto');conf=True;q=abs(sin(t*7));baila('calaca',t,.50,y+.55,-.1,0,C_(1.2,'feliz',bh=.8));baila('flaca',t,-1.25,y+1.1,.25,1.,car('flaca',T_,1.1,'feliz',bh=.8));baila('musico',t,1.45,y+1.5,-.25,2.2,car('musico',T_,1.1,'feliz',bh=.8));B.pon((-.52,y-.2,0),.05,cad=w,cab=(-.06,0,.25*sin(t*5)),R=(-.46,-.35,1.50),L=(.46,-.35,1.50),cara=b_(1.45,'O',br=-.6,bh=1.1,gx=.6*sin(t*5)));confeti(t,0,y+.3);luces('panteon',(0,y,0),0,.9,1.);cam((0,y-5.6+.4*u,1.7),(0,y,1.85),36);return
        if n=='business':kw=dict(cab=(-.04,.06*sin(t*3),0),R=(-.14,-.46,1.20),L=(.14,-.46,1.20),lado=.03*sin(t*4),cara=b_(1.2,'sonrie',br=-1.,bh=.8,lag=.7));pub='sonrie';d=3.0
        if n=='jefe7':L_=['gorro'];q=abs(sin(t*8));z=.12*q;kw=dict(cab=(-.08,.06*sin(t*8),0),R=(-.52,-.25,1.72),L=(.52,-.25,1.72),mR='puno',mL='puno',cara=b_(1.,'feliz',br=.1,bh=.8));pub='feliz';conf=True;d=3.7;mz=1.85
        if n=='bueno':L_=['gorro','auricular'];ob('auricular',B.H,(.62,-.08,.30),(0,pi/2,.15),1.);q=sv(1.0,1.2,t);kw=dict(cab=(-.03,-.10,0),L=(.52,-.24,1.56),mL='puno',R=(-.40,-.45,1.2+.2*q),mR='punta',cara=b_(1.0,'sonrie',br=.0,bh=.6));d=3.4
        if n in('oye','nombre','soybeto'):
            L_=['gorro','auricular'];ob('auricular',B.H,(.62,-.08,.30),(0,pi/2,.15),1.);kw=dict(L=(.52,-.24,1.56),mL='puno')
            if n=='oye':kw.update(cab=(.05+.05*sin(t*4),-.10,0),R=(-.30,-.50,1.08),cara=b_(.8,'sonrie',bh=.4,gx=-.5));d=3.3
            if n=='nombre':q=sv(.5,.8,t);kw.update(cab=(.02,-.12,0),R=(-.38,-.45,1.05),cara=b_(.9+.4*q,'x',br=-.5*q,bh=.4+.6*q,gx=.7));d=2.9
            if n=='soybeto':q=sv(1.3,1.6,t);kw.update(cab=(.02,-.05,.22*sin(t*7)*(t<1.6)),R=(-.12-.25*(1-q),-.50,1.10+.25*(1-q)),mR='punta',cara=b_(1.1,'x',br=.3*q-.4,bh=.6));d=3.1
        if n=='soyyo':quien='doble';kw=dict(cab=(.04,.05,0),R=(-.30,-.48,1.12),L=(.30,-.48,1.12),cara=CD(T_,.75,'sonrie',br=.3,bh=.4));d=3.4-.7*u;k=.8
        if n in('otro','hijo2'):
            ver(*BA,'beto','gorro','doble');B.pon((-.60,y,0),.22,cad=w,cab=(-.08,.06*sin(t*20),-.25),R=(-.50,-.25,1.62),L=(.42,-.40,1.55),mL='punta',cara=b_(1.5,'S',br=-1.,bh=1.2,gx=.8));dob(.60,y+.1,0,-.15,cad=w,cab=(.03,-.05,.1),R=(-.28,-.46,1.10),L=(.30,-.46,1.12),cara=CD(T_,.75,'sonrie',br=.3,bh=.4,gx=-.6));luces('panteon',(0,y,0),0,1.0,1.);cam((0,y-4.4,1.68),(0,y,1.72),40);return
        if n=='damas':quien='doble';q=sv(.1,.6,t)*(1-sv(1.1,1.5,t));kw=dict(inc=.38*q,cab=(.12*q,0,0),R=(-.05,-.42,1.05),L=(.62,-.15,1.25),cara=CD(T_,.6 if q<.6 else 0,'sonrie',bh=.3));pub='O';d=4.0;mz=1.6
        if n=='placer':quien='doble';kw=dict(cab=(-.03,.10*sin(t*1.8),.10*sin(t*1.3)),R=(-.16,-.46,1.16),L=(.45,-.48,1.32+.08*sin(t*3)),cara=CD(T_,.72,'sonrie',br=.1,bh=.5));pub='feliz';d=3.2
        if n=='perfect':L_=['gorro'];kw=dict(cab=(-.06,.05*sin(t*11),0),R=(-.44,-.30,1.72),L=(.44,-.30,1.72),cara=b_(1.5,'S',br=-1.,bh=1.2));pub='O';d=3.1
        if n in('bonito','este'):
            es=n=='este';ver(*BA,'mama','doble',*(['beto','gorro'] if es else []));mama(t,-.36,y-.18,0,.42,cab=(-.04,.16,.12*sin(t*3)),R=(-.25,-.58,1.42) if es else (-.05,-.48,1.25),mR='abierta',L=(.42,-.40,1.22),cara=car('mama',T_,1.2 if es else (0 if .5<t<1.5 else 1.1),'feliz',br=-.8,bh=.8,lag=0 if es else .7))
            dob(.50,y+.05,0,-.16,cad=w,cab=(.03,-.12,-.05),R=(-.34,-.40,1.10),L=(.32,-.46,1.10),cara=CD(T_,.65,'sonrie',br=.2,bh=.4,gx=-.4))
            if es:B.pon((-1.25,y+1.5,0),.35,cad=w,cab=(-.05,0,0),R=(-.46,-.3,1.55),L=(.46,-.3,1.55),cara=b_(1.5,'S',fija='O',br=-1.,bh=1.2,gx=.7));confeti(t,0,y+.8)
            luces('panteon',(0,y,0),0,.95,1.);cam((.05,y-4.2,1.62),(.05,y,1.66),41);return
        if n=='hijo':L_=['gorro'];kw=dict(cab=(-.03,.05*sin(t*9),0),inc=.06,R=(-.14,-.48,1.10+.05*abs(sin(t*10))),mR='punta',L=(.48,-.35,1.35),cara=b_(1.2,'A',br=.5,bh=.5,lag=.5));d=3.
        if n in('aver','digan'):
            di=n=='digan';ver(*BA,'mama','beto','gorro','doble');mama(t,0,y-.28,0,0,cab=(.05,.06*sin(t*3),.35*sin(t*2.6) if not di else 0),R=(-.45,-.30,.95) if not di else (-.30,-.56,1.45),mR='puno' if not di else 'punta',L=(.45,-.30,.95),mL='puno',cara=car('mama',T_,.65,'chueca',br=1.,bh=.1,gx=.7*sin(t*2.6)))
            B.pon((-.88,y+.40,0),.18,cad=w,cab=(.03,.05,-.2),R=(-.2,-.46,1.0),L=(.2,-.46,1.0),cara=b_(1.3,'x',br=-.9,bh=.8,gx=.7));dob(.88,y+.40,0,-.18,cad=w,cab=(-.03,0,.15),R=(-.2,-.46,1.0),L=(.2,-.46,1.0),cara=CD(T_,.65,'sonrie',br=.2,bh=.3,gx=-.5));luces('panteon',(0,y,0),0,1.,1.);cam((0,y-4.9,1.6),(0,y,1.52),37);return
        if n=='ferro':quien='doble';kw=dict(cab=(-.08,.05*sin(t*2),0),R=(-.14,-.46,1.16),L=(.42,-.45,1.35),mL='punta',cara=CD(T_,.6,'sonrie',br=.2,bh=.4));d=3.;pub='O'
        if n in('fero','fuh'):
            L_=['gorro','sudor'];a,b=temblor(t,.010)
            for i,(o,z0) in enumerate(A['gotas']):o.location.z=z0-.16*((t*.9+i*.27)%1)
            if n=='fero':kw=dict(cab=(.04+b,.06*sin(t*5),0),R=(-.14,-.48,1.08),L=(.14,-.48,1.08),lado=a,cara=b_(1.2,'x',br=-1.,bh=.7,gx=.5*sin(t*4)));d=2.9
            else:kw=dict(cab=(.12*u,.12,0),R=(-.42,-.42,1.05),L=(.42,-.42,1.05),cara=b_(.7,'chueca',br=-1.,bh=.4));d=2.75
        if n=='grillos':
            ver(*BA,'mama','flaca','musico');mama(t,0,y,0,0,cab=(.02,.0,0),R=(-.45,-.30,.95),L=(.45,-.30,.95),mR='puno',mL='puno',cara=car('mama',T_,.5,'x',fija='x',br=.2,bh=.0));cal('flaca',-1.05,y+.6,0,.1,cara=car('flaca',T_,1.4,'x',fija='x',bh=.6));cal('musico',1.05,y+.6,0,-.1,cara=car('musico',T_,1.4,'x',fija='x',bh=.6));luces('panteon',(0,y,0),0,.9,1.);cam((0,y-4.8,1.62),(0,y,1.66),37);return
        if n=='ahora':
            for x in G7:x.data.energy*=.16
            quien='doble';ro=t>W('o5','vida')-W('o5')+.05;BG.inputs[1].default_value=.16;kw=dict(cab=(.16-.05*u,.10*sin(t*1.1),0),inc=.10,R=(-.16,-.52,1.28),L=(.16,-.52,1.28),cara=CD(T_,.75,'sonrie',br=1.,bh=.0,rojo=1 if ro else 0));d=3.2-.9*u;cz=1.35;k=.22;A['p4'].data.color=rgb('ff2a2a')[:3];A['p4'].location=(0,y-1.0,.5);A['p4'].data.energy=45 if ro else 12;A['p3'].data.color=rgb('ff3a2a')[:3]
        if n=='bro':a,b=temblor(t,.010);L_=['gorro'];kw=dict(cab=(.06+b,.05,0),R=(-.18,-.48,1.36),L=(.2,-.48,1.34),lado=a,cara=b_(1.45,'x',br=-1.,bh=1.));d=2.9
        if n=='rojos':
            ver(*BA,'mama','doble');BG.inputs[1].default_value=.25
            for x in G7:x.data.energy*=.45
            mama(t,-.42,y-.05,0,.30,cab=(0,.16,0),L=(.40,-.42,1.2),R=(-.2,-.5,1.15),cara=car('mama',T_,0,'sonrie',fija='sonrie',bh=.4));dob(.42,y-.05,0,-.10,cad=w,cab=(.12,-.08,0),R=(-.42,-.35,1.12),L=(.3,-.46,1.1),cara=CD(T_,.8,'sonrie',br=1.,rojo=1));luces('panteon',(0,y,0),0,.45,1.);A['p4'].data.color=rgb('ff2a2a')[:3];A['p4'].location=(.5,y-1.,.8);A['p4'].data.energy=22;cam((.35,y-3.3+.7*u,1.6),(.28,y,1.74),46,-.03);return
        if n in('queda','ustedes'):
            us=n=='ustedes';ver(*BA,'beto','gorro','doble');s=T_-W('a16','él') if not us else 9;B.pon((-.56,y,0),.10,cad=w,cab=(.03*sin(t*7),.07*sin(t*3),0),R=(-.30,-.62,1.40+.04*sin(t*8)) if us else (-.40,-.42,1.15),mR='punta' if us else 'abierta',L=(.45,-.42,1.40) if not us else (.35,-.4,1.05),mL='punta' if not us else 'abierta',cara=b_(1.2,'x',br=-.9,bh=.7,gx=0 if us else .7*(1 if s<.3 else -.2)));dob(.58,y,0,-.10,cad=w,cab=(.08,-.05,0),R=(-.14,-.46,1.15),L=(.14,-.46,1.15),cara=CD(T_,.75,'sonrie',br=.9,rojo=1));luces('panteon',(0,y,0),0,1.0,1.);cam((0,y-4.5,1.68),(0,y,1.86 if us else 1.72),40);return
        ver(*BA,quien,*L_)
        if pub:publico(T_,pub,1.3 if pub=='O' else 1.1,bh=.7)
        if conf:confeti(t,0,y+.9)
        if quien=='beto':B.pon((x_,y,z),g,**{'cad':w,**kw})
        elif quien=='doble':dob(x_,y,z,g,**{'cad':w,**kw})
        else:cal('calaca',x_,y,z,g,**{'cad':w,**kw})
        luces('panteon',(x_,y,0),0,k,1.);cam((x_+cx+.1,y-d,cz),(x_+cx,y,mz),l)
E1.toma=toma;cuadro=E1.cuadro
