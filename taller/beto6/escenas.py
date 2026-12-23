# tomas de la parte 6. Usa el motor, los personajes y los lugares de ../beto a ../beto5
import sys,os,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__));VS=[os.path.join(AQ,'..',x) for x in('beto5','beto4','beto3','beto2','beto')];sys.path[:0]=[AQ];sys.path+=VS
import tomas
sp=importlib.util.spec_from_file_location('escenas5',os.path.join(VS[0],'escenas.py'));E5=importlib.util.module_from_spec(sp);sp.loader.exec_module(E5)
globals().update({k:v for k,v in vars(E5).items() if not k.startswith('__')})
sys.path.insert(0,AQ)
from extra6 import *
hacer6(A);K={q:Calaca(q) for q in CAL};P.update(K);E2.QUIEN['c']='calaca';E1.TODAS[:]=list(COL)
NOC=[A[f'p{i}'] for i in(1,2,3,4)];PF=[A[f'f{i}'] for i in(1,2,3)]
FIESTA={'fiesta','party','guitarra','come','cae','stomach','bailar','cool','caigo','enfrente','perdon','embarazado','grillos','queembar','si','bebe','lloran','flores','biberon','why','abuela','mimama','mijo','pena','oh','pastel','propina','meda','pala'}
CE=.95;Y=-1.6
def cal(q,x=0,y=Y,z=0,g=0,**k):K[q].pon((x,y,z),g,esc=CE,**k)
def baila(q,t,x,y,g=0,f=0,cara=None,brazos=True):
    s=sin(t*8+f);h=abs(sin(t*8+f));k=dict(R=(-.55,-.25,1.45+.30*s),L=(.55,-.25,1.45-.30*s)) if brazos else {}
    cal(q,x,y,.10*h,g+.18*sin(t*4+f),cad=-.04*(1-h),lado=.10*s,cab=(-.05,.16*s,0),pie={'R':(-.17,-.10*max(0,s),.16*max(0,s)),'L':(.17,-.10*max(0,-s),.16*max(0,-s))},cara=cara,**k)
def confeti(t,x=0,y=Y):
    COL['confeti'].hide_render=False
    for o,a,b,f,v in A['conf']:o.location=(x+a+.08*sin(t*3+v),y+b,3.3-((f+t*.28)%1)*3.3);o.rotation_euler=(t*v,t*v*.7,f*6)
def ob(n,pa,p,rot=(0,0,0),e=1.):h=A[n];h.parent=pa;h.location=p;h.rotation_euler=rot;h.scale=(e,)*3
def toma(n,t,u,T_):
    for i in range(4):A[f's{i+1}']=NOC[i]
    for x in SALA+BOD+DES+NOC:x.data.energy=0
    fi=n in FIESTA;BG.inputs[1].default_value=.62 if fi else .5;brilloC(1);brilloL(1);rojo(0);A['faro'].data.energy=0
    for x,e_ in zip(PF,(130,110,150)):x.data.energy=e_
    A['p1'].data.color=rgb('ffe0bc')[:3];A['p2'].data.color=rgb('35d6ee')[:3];A['p3'].data.color=rgb('ff7a3a')[:3];A['p4'].data.color=rgb('7affa0')[:3]
    for o in('caja','tajada','chancla2','guitarra','pastel','biberon','flores','pala'):A[o].parent=None;A[o].scale=(1,1,1);A[o].rotation_euler=(0,0,0);A[o].location=(0,0,0)
    B.r.rotation_euler=(0,0,0);w=.02*sin(T_*2.2);BA=['panteon','luz6']+(['fiesta'] if fi else []);y=Y;C_=lambda ab=1.,q='sonrie',**k:car('calaca',T_,ab,q,**k)
    # ================= BETO SOLO
    BETO={'inicio','cien','alpanteon','hola','repente','everywhere','coward','yo','what','stomach','cool','perdon','embarazado','si','flores','biberon','why','mimama','oh','propina','pala','bro','voy','ustedes'}
    if n in BETO:
        L_=['beto','gorro'];tb={'yo':.012,'everywhere':.016,'bro':.007,'voy':.007,'inicio':.005,'repente':.005}.get(n,0);a,b=temblor(t,tb);x=0;z=0;d=3.2;l=46;mz=1.80;cz=1.72;g=0;k=1.;kw={};cx=0
        if n=='inicio':kw=dict(cab=(.04,.05*sin(t*3),.25*sin(t*2.4)),R=(-.22,-.46,1.22),L=(.22,-.46,1.22),mR='puno',mL='puno',cara=car('beto',T_,1.2,'x',br=-.8,bh=.6,gx=.7*sin(t*2.4)))
        if n=='cien':L_+=['torre'];kw=dict(cab=(-.02,.10,.15*sin(t*2)),R=(-.52,-.40,1.45+.05*sin(t*7)),L=(.52,-.40,1.45-.05*sin(t*7)),cara=car('beto',T_,1.,'chueca',br=.1,bh=.6));d=4.3;l=42;mz=1.55;cz=1.6
        if n=='alpanteon':kw=dict(cab=(.06,.0,0),R=(-.35,-.4,1.1),L=(.35,-.4,1.1),cara=car('beto',T_,1.35,'x',br=-1.,bh=.9,gx=.6*sin(t*6)));d=2.95
        if n=='hola':q=sv(.0,.4,t);kw=dict(cab=(.02,.10,.22*sin(t*1.8)),inc=.06,R=(-.30,-.44,1.40),L=(.30,-.44,1.40),cara=car('beto',T_,1.15,'x',br=-.8,bh=.5,gx=.6*sin(t*1.8)));d=2.9
        if n=='repente':kw=dict(cab=(.12*sv(.4,.8,t),b,0),R=(-.4,-.4,1.12),L=(.4,-.4,1.12),cara=car('beto',T_,1.35,'x',br=-1.,bh=.8,gy=.9*sv(.4,.8,t)))
        if n=='everywhere':L_+=['manos'];kw=dict(cab=(-.10,b,.5*sin(t*7)),R=(-.55,-.22,1.66),L=(.55,-.22,1.66),cara=car('beto',T_,1.5,'S',br=-1.,bh=1.2));y=-2.2;mz=1.7
        if n=='coward':kw=dict(cab=(.02,.05,.35),R=(-.12,-.44,1.10),L=(.14,-.46,1.04),cara=car('beto',T_,.5,'chueca',br=.6,gx=.7))
        if n=='yo':q=sv(.1,.6,t);kw=dict(cab=(.10+b,.05,0),R=(-.42,-.36,1.0+.50*q),mR='punta',L=(.22,-.46,1.12),lado=a,cara=car('beto',T_,1.35,'triste',br=-1.,bh=.9));k=.9
        if n=='what':kw=dict(cab=(-.06,.05*sin(t*5),.2*sin(t*3)),R=(-.46,-.35,1.55),L=(.46,-.35,1.55),cara=car('beto',T_,1.4,'sonrie',br=-.6,bh=1.1,gx=.5*sin(t*4)));d=2.9
        if n=='stomach':kw=dict(cab=(.02,.16,0),R=(-.10,-.44,.98),L=(.42,-.45,1.22),cara=car('beto',T_,.85,'chueca',br=-.4,bh=.5));d=3.
        if n=='cool':s=sin(t*8);g=.35*s;z=.06*abs(s);kw=dict(cab=(-.05,.18*s,0),lado=.12*s,R=(-.40,-.35,1.72+.10*s) if int(t*2)%2 else (-.2,-.5,1.0),mR='punta',L=(.45,-.30,1.1-.1*s),mL='punta',pie={'R':(-.20,-.1*max(0,s),.12*max(0,s)),'L':(.20,-.1*max(0,-s),.12*max(0,-s))},cara=car('beto',T_,.6,'chueca',br=.3,bh=.4));d=4.2;l=42;mz=1.55;cz=1.5
        if n=='perdon':kw=dict(cab=(.12,.08,.0),R=(-.10,-.46,1.12),L=(.12,-.46,1.08),lado=.04*sin(t*3),cara=car('beto',T_,1.,'triste',br=-1.,bh=.5,gx=.5*sin(t*2.6),gy=.3));d=3.
        if n=='embarazado':q=sv(.9,1.2,t);kw=dict(cab=(.04,.08*sin(t*2),0),R=(-.10,-.42,.98),L=(.12,-.42,.92),cara=car('beto',T_,1.05,'sonrie',br=-.8,bh=.6));d=2.95
        if n=='si':r_=.05*sin(t*7);kw=dict(cab=(-.05+.07*sin(t*5),.05,0),R=(-.10+r_,-.43,.98),L=(.12-r_,-.43,.92),cara=car('beto',T_,.75,'sonrie',br=.2,bh=.5));d=3.
        if n=='flores':L_+=['flores'];ob('flores',B.r,(0,-.60,1.16+w),(-.25,0,.2*sin(t*3)),1.35);kw=dict(cab=(.05,.08,0),R=(-.10,-.52,.94+w),L=(.10,-.52,.94+w),mR='puno',mL='puno',cara=car('beto',T_,1.1,'sonrie',br=-.4,bh=.7))
        if n=='biberon':L_+=['biberon'];ob('biberon',B.r,(-.28,-.58,1.36+w),(.0,.18+.2*sin(t*6),0),1.35);kw=dict(cab=(.03,-.12,.12),R=(-.28,-.50,1.16+w),mR='puno',L=(.42,-.3,1.05),cara=car('beto',T_,1.2,'chueca',br=-.3,bh=.8,gx=-.6))
        if n=='why':L_+=['flores','biberon'];ob('biberon',B.r,(-.42,-.55,1.38),(.0,-.25,0),1.2);ob('flores',B.r,(.42,-.55,1.40),(-.2,.25,0),1.15);kw=dict(cab=(.02,.14*sv(.8,1.1,t),0),R=(-.42,-.47,1.18),L=(.42,-.47,1.16),mR='puno',mL='puno',cara=car('beto',T_,1.25,'x',br=-.7,bh=.9));d=2.95
        if n=='mimama':kw=dict(cab=(-.08,.06*sin(t*6),0),R=(-.47,-.22,1.62),L=(.47,-.22,1.62),cara=car('beto',T_,1.5,'S',br=-1.,bh=1.2));d=2.95
        if n=='oh':q=sv(1.7,2.2,t);kw=dict(cab=(.03+.10*q,.05,0),R=(-.38,-.36,1.0),L=(.38,-.36,1.0),cad=-.04*q,cara=car('beto',T_,1.3-.4*q,'x' if t<1.7 else 'triste',br=-.3-.6*q,bh=.8*(1-q),gy=.3*q));d=2.95
        if n=='propina':kw=dict(cab=(-.04,.10,0),R=(-.22,-.68,1.16+.03*sin(t*9)),L=(.42,-.25,1.0),mL='puno',cara=car('beto',T_,.7,'sonrie',br=.2,bh=.5))
        if n=='pala':L_+=['pala'];ob('pala',B.r,(-.64,-.40,1.10),(.0,pi-.06,.15*sin(t*2)),1.05);kw=dict(cab=(.03,.12,.14),R=(-.62,-.34,1.10),mR='puno',L=(.45,-.40,1.25),cara=car('beto',T_,1.2,'chueca',br=-.4,bh=.8,gx=-.7));d=3.85;cx=-.27
        if n in('bro','voy','ustedes'):L_+=['pala'];ob('pala',B.r,(.65,-.40,1.08),(.0,pi+.06,0),1.05);kw=dict(L=(.63,-.34,1.08),mL='puno');d=3.7;cx=.25
        if n=='bro':kw.update(cab=(.05+b,.08,0),R=(-.20,-.52,1.42),cara=car('beto',T_,1.35,'x',br=-1.,bh=.9,gx=.6*sin(t*4)))
        if n=='voy':kw.update(cab=(.04,.16*sin(t*6),.0),R=(-.48,-.42,1.30),cara=car('beto',T_,1.2,'x',br=-.8,bh=.5,gx=-.7 if t<.5 else .7))
        if n=='ustedes':kw.update(cab=(.03*sin(t*7),.07*sin(t*3),0),R=(-.34,-.62,1.42+.04*sin(t*8)),mR='punta',cara=car('beto',T_,1.1,'chueca',br=-.3,bh=.5));d=3.9;l=42;mz=1.75;cx=.12
        ver(*BA,*L_)
        if n=='everywhere':
            for i,(v,z_) in enumerate(A['manos']):v.location.z=.05;v.rotation_euler.y=.2*sin(t*9+i)
        if fi and n not in('perdon','oh','pala'):confeti(t,0,y+.9)
        if n in('stomach','cool','perdon','embarazado','what','propina'):COL['flaca'].hide_render=COL['musico'].hide_render=False;baila('flaca',T_*.9,-1.30,y+2.6,.2,0,car('flaca',T_,1.,'sonrie'));baila('musico',T_*.9,1.30,y+2.8,-.2,1.5,car('musico',T_,1.,'sonrie'))
        B.pon((x+a,y,z),g,**{'cad':w,**kw});luces('panteon',(x,y,0),0,.9*k,1.);cam((x+cx+.1,y-d,cz),(x+cx,y,mz),l)
    # ================= LLEGADA
    elif n=='entrada': # Beto de espaldas entrando
        ver(*BA,'beto','gorro','torre');yb=-.0+t*.5;p_,z_=B.anda(t*8,.20);ver(*BA,'beto','gorro');B.pon((-.62,1.4+t*.55,0),pi,cad=z_,pie=p_,R=(-.42,-.2,.9),L=(.42,-.2,.9),cara=car('beto',T_,1.));luces('panteon',(0,1.4+t*.5,0),pi,.35,1.1);cam((.12,-2.9+.4*u,1.5),(.22,8,2.5),30,.02)
    elif n=='tierra':
        ver(*BA,'tierra');s=min(1,t*1.5)
        for o,a,q,v in A['tierra']:f=(t*2.2*v+a)%1;o.location=(q*cos(a)*(1+.5*f*s),-1.2+q*sin(a)*(1+.5*f*s),.08+s*v*.9*(f-f*f)*1.6)
        g=.010*sin(t*70)*s;luces('panteon',(0,-1.2,-.9),0,.55,.8);cam((g,-3.0+.3*u,.85+g),(0,-1.2,.18),36)
    elif n in('mano1','mano2'):
        ver(*BA,'manos');m1=n=='mano1'
        for i,(v,z_) in enumerate(A['manos']):
            on=i==0 if m1 else i<=2;q=sv(.10+.12*i,.30+.12*i,t) if (m1 or i) else 1;v.location.z=-.75+(.80 if on else 0)*q+.02*sin(t*30)*(q<1);v.rotation_euler.y=.22*sin(t*8+i)*q;z_.rotation_euler.x=.25*sin(t*9+i)
        luces('panteon',(0,-1.1,-.75),0,.6,1.1);cam((.1,-3.1,.75) if m1 else (.1,-3.6,1.0),(0,-1.1,.42),40 if m1 else 42)
    elif n=='salen':
        ver(*BA,*CAL,'manos')
        for v,z_ in A['manos']:v.location.z=-1.5
        for i,(q_,x) in enumerate((('flaca',-.95),('calaca',0),('musico',.95))):
            q=sv(.05+i*.12,.50+i*.12,t);cal(q_,x,-1.0+(.35 if i!=1 else 0),-2.4*(1-q),0,cab=(.06,.10*sin(t*5+i),0),R=(-.45,-.55,1.35),L=(.45,-.55,1.35),cara=car(q_,T_,1.2,'x',fija='S',br=.8))
        luces('panteon',(0,-1.0,0),0,.45,1.3);A['p4'].location=(0,-1.8,.4);A['p4'].data.energy=90;cam((0,-5.7,1.1),(0,-1.0,1.35),35,.03)
    elif n in('renuncio','corre'):
        if n=='renuncio':a,b=temblor(t,.012);ver(*BA,'jefe');jefe(t,0,y,0,0,True,False,cab=(-.06,b,0),lado=a,R=(-.52,-.25,1.62),L=(.52,-.25,1.62),cara=car('jefe',T_,1.5,'S',br=-1.,bh=1.1));luces('panteon',(0,y,0),0,.9);cam((.1,y-2.75,1.7),(0,y,1.62),47)
        else:
            f=t*17;yy=-3.6+t*3.1;p_,z_=J.anda(f,.34);ver(*BA,'jefe');jefe(t,.10*sin(t*4),yy,0,pi,True,False,cab=(-.05,.10*sin(f),0),inc=.14,pie=p_,cad=z_+.03,R=(-.55,-.25,1.75),L=(.55,-.25,1.75),cara=car('jefe',T_,1.4,'S'));luces('panteon',(0,yy,0),pi,.5,1.2);cam((.35,-6.2,1.35),(0,-1.+t*1.2,1.5),42,.03*sin(f))
    # ================= SEÑOR CALACA
    elif n in('quien','queembar','bebe','pastel','meda','lugar','porfin','come','cae'):
        d=3.3;l=45;mz=1.78;cz=1.7;k=.85;L_=['calaca'];kw={};z=0;r4=0
        if n=='quien':kw=dict(cab=(.16-.10*u,.05*sin(t*1.5),0),inc=.08,R=(-.42,-.55,1.25+.05*sin(t*2)),L=(.42,-.55,1.25-.05*sin(t*2)),cara=C_(.75,'x',br=1.3));d=3.7-.8*u;cz=1.0;k=.12;r4=60;BG.inputs[1].default_value=.25
        if n=='porfin':q=abs(sin(t*7));z=.16*q;kw=dict(cab=(-.12,0,0),R=(-.62,-.22,1.85),L=(.62,-.22,1.85),cara=C_(1.2,'feliz',bh=1.));d=3.8;k=.8;mz=1.85
        if n=='come':L_+=['tajada'];q=sv(.1,.6,t);ob('tajada',K['calaca'].r,(-.06,-.72,1.18+.34*q+.03*abs(sin(t*9))),(-.95,0,0),1.5);kw=dict(cab=(.02-.06*sin(t*6),.08*sin(t*3),0),R=(-.10,-.60,1.02+.34*q),L=(.45,-.35,1.2),cara=C_(0 if .9<t<1.5 else 1.1,'feliz',bh=.7))
        if n=='cae':L_+=['tajada'];q=(t*.85)%1;zz=1.42-1.35*q*q;ob('tajada',K['calaca'].r,(.0,-.30-.12*(zz<.85),zz),(-1.35,.5*sin(t*6),.2+t*2),1.15);kw=dict(cab=(.22*sv(.2,.7,t),.05,0),R=(-.52,-.35,1.15),L=(.52,-.35,1.15),cara=C_(1.2,'O',bh=.8,gy=.8));d=3.6;mz=1.35;cz=1.35
        if n=='queembar':q=sv(.0,.4,t);kw=dict(cab=(-.06,.10*sin(t*3),0),R=(-.40,-.44,1.45*q+1.0*(1-q)),L=(.40,-.44,1.45*q+1.0*(1-q)),cara=C_(1.45,'O',br=-1.,bh=1.1));d=3.3-.7*u
        if n=='bebe':q=abs(sin(t*8));z=.18*q;kw=dict(cab=(-.12,.08*sin(t*8),0),R=(-.62,-.22,1.85),L=(.62,-.22,1.85),cara=C_(1.3,'feliz',br=-.6,bh=1.,lag=.6));d=3.8;mz=1.85
        if n=='pastel':L_+=['pastel'];ob('pastel',K['calaca'].r,(0,-.66,.86+w),(.0,0,.08*sin(t*2)),.92);kw=dict(cab=(.12,.10,0),R=(-.34,-.52,.88+w),L=(.34,-.52,.88+w),cara=C_(.95,'triste',br=-1.,bh=.4,lag=.3));d=3.6;mz=1.6
        if n=='meda':L_+=['pala'];q=sv(.5,1.2,t);ob('pala',K['calaca'].r,(-.66+.10*q,-.30-.25*q,1.02),(.10*q,pi-.05+.03*sin(t*3),0),.95);kw=dict(cab=(.02,-.06,-.12),R=(-.64+.10*q,-.26-.25*q,1.02),mR='puno',L=(.45,-.35,1.1),cara=C_(.9,'sonrie',bh=.4));d=4.1
        if n=='lugar':fi=False;kw=dict(cab=(.14,.12*sin(t*1.2),0),inc=.10,R=(-.16,-.50,1.30),L=(.16,-.50,1.30),cara=C_(.7,'sonrie',br=1.2));d=3.5-1.0*u;cz=1.15;k=.14;r4=60;BG.inputs[1].default_value=.25
        ver(*BA,*L_)
        if n in('come','cae','bebe','queembar','pastel','meda'):
            COL['flaca'].hide_render=COL['musico'].hide_render=False
            if n in('come','cae','bebe'):baila('flaca',T_,-1.30,y+2.4,.2,0,car('flaca',T_,1.,'feliz'));baila('musico',T_,1.30,y+2.5,-.2,1.5,car('musico',T_,1.,'feliz'))
            else:qu=dict(queembar=('O',1.4),pastel=('triste',1.),meda=('sonrie',1.))[n];cal('flaca',-1.25,y+1.9,0,.25,cara=car('flaca',T_,qu[1],qu[0]));cal('musico',1.25,y+2.0,0,-.25,cara=car('musico',T_,qu[1],qu[0]))
        if n in('come','bebe'):confeti(t,0,y+.8)
        cal('calaca',0,y,z,0,**{'cad':w,**kw});luces('panteon',(0,y,0),0,k,1.1)
        if r4:A['p4'].location=(0,y-1.1,.35);A['p4'].data.energy=r4;A['p3'].data.color=rgb('7affa0')[:3]
        cx=-.26 if n=='meda' else 0;cam((.1+cx,y-d,cz),(cx,y,mz),l)
    # ================= FIESTA
    elif n in('fiesta','party','guitarra'):
        if n=='guitarra':
            ver(*BA,'musico','guitarra');K_=K['musico'];s=sin(t*14);cal('musico',0,y,.04*abs(sin(t*7)),.10*sin(t*3.5),cab=(-.04,.16*sin(t*7),0),lado=.05*sin(t*7),R=(-.10,-.52,.92+.07*s),L=(.52,-.45,1.28),mL='puno',cara=car('musico',T_,0 if t>1. else 1.1,'feliz',bh=.8));ob('guitarra',K_.r,(-.10,-.40,.90),(0,.95,0),1.05);confeti(t,0,y+.8);luces('panteon',(0,y,0),0,.85,1.2);cam((.15,y-3.5,1.55),(0,y,1.55),45)
        else:
            ver(*BA,*CAL,'guitarra');q=sv(.0,.25,t) if n=='fiesta' else 1
            for x,e_ in zip(PF,(130,110,150)):x.data.energy=e_*q*1.5
            baila('calaca',t,0,y,0,0,car('calaca',T_,1.1,'feliz',bh=.8));baila('flaca',t,-1.02,y+.8,.2,1.,car('flaca',T_,1.1,'feliz',bh=.8));baila('musico',t,1.02,y+.8,-.2,2.2,car('musico',T_,1.1,'feliz',bh=.8),brazos=False);K['musico'].pon((1.02,y+.8,.06*abs(sin(t*8))),-.2,esc=CE,cab=(0,.15*sin(t*8),0),R=(-.10,-.52,.92+.06*sin(t*14)),L=(.52,-.45,1.28),mL='puno',cara=car('musico',T_,1.1,'feliz',bh=.8));ob('guitarra',K['musico'].r,(-.10,-.40,.90),(0,.95,0),1.05)
            confeti(t,0,y);luces('panteon',(0,y,0),0,.8*q+.1,1.2)
            if n=='fiesta':cam((0,y-4.9,1.35),(0,y,1.72),36,.05*sin(t*4))
            else:cam((-.9+1.8*u,y-5.4,1.5),(0,y+.4,1.85),36,.03*sin(t*4))
    elif n=='bailar':
        ver(*BA,'beto','gorro','flaca','calaca');s=sin(t*8);h=abs(s);confeti(t,0,y+.3)
        B.pon((-.50,y,.05*h),.35+.12*s,cab=(-.04,.14*s,0),lado=.08*s,R=(-.40,-.35,1.55+.1*s),L=(.32,-.52,1.22),cara=car('beto',T_,1.15,'sonrie',bh=.8));cal('flaca',.58,y+.05,.06*h,-.35+.12*s,cab=(-.05,-.14*s,0),lado=-.08*s,R=(-.32,-.52,1.22),L=(.45,-.3,1.65-.1*s),cara=car('flaca',T_,1.1,'feliz',bh=.8));baila('calaca',t,0,y+2.0,0,0,car('calaca',T_,1.1,'feliz'));luces('panteon',(0,y,0),0,.95,1.1);cam((0,y-4.2,1.6),(0,y,1.62),40)
    elif n=='caigo': # se va para atras
        ver(*BA,'beto','gorro');q=min(1,(t/.42)**2);reb=.06*abs(sin((t-.42)*16))*math.exp(-(t-.42)*7) if t>.42 else 0;B.pon((0,y-.2,.02+.20*q+reb),0,R=(-.62,-.2,1.5),L=(.62,-.2,1.5),pie={'R':(-.22,-.45*q,.30*q),'L':(.22,-.25*q,.15*q)},cara=car('beto',T_,1.5,'S',fija='S',br=-1.,bh=1.2));B.r.rotation_euler=(-1.42*q,0,0);luces('panteon',(0,y+.6,-.3),0,.9,1.);cam((.25,y-2.2,2.9),(0,y+.62,.60),41,.04)
    elif n in('enfrente','grillos'):
        ver(*BA,*CAL);gr=n=='grillos'
        for i,(q_,x,yy) in enumerate((('flaca',-.98,y+.35),('calaca',0,y),('musico',.98,y+.35))):cal(q_,x,yy,0,-.12*(i-1),cab=(.08 if not gr else -.02,.0 if gr else .05*sin(t*2+i),0),cara=car(q_,T_,1.4 if gr else 1.1,'O' if gr else 'x',fija='O' if gr else None,bh=1. if gr else .4,gy=0 if gr else .7))
        luces('panteon',(0,y,0),0,.85,1.);cam((0,y-4.9+(.4*u),1.6),(0,y,1.66),35)
    elif n=='lloran':
        ver(*BA,'beto','gorro',*CAL);s=.04*sin(t*9);L6=dict(ab=0,q='triste',br=-1.,bh=.7,lag=.8)
        cal('flaca',-.80,y-.02,0,-.45,cab=(.08,.14+s,0),R=(-.2,-.5,1.35),L=(.42,-.46,1.20),cara=car('flaca',T_,**L6));cal('musico',.80,y-.02,0,.45,cab=(.08,-.14-s,0),R=(-.42,-.46,1.20),L=(.2,-.5,1.35),cara=car('musico',T_,**L6));cal('calaca',0,y+.75,.32,0,cab=(.10,s*2,0),R=(-.42,-.5,1.2),L=(.42,-.5,1.2),cara=car('calaca',T_,**L6))
        B.pon((0,y-.12,0),0,cab=(.0,s,0),R=(-.14,-.3,.95),L=(.14,-.3,.95),cara=car('beto',T_,1.35,'x',br=-.7,bh=.9,gx=.8*sin(t*5)));luces('panteon',(0,y,0),0,.9,1.);cam((0,y-4.5,1.7),(0,y,1.72),39)
    # ================= MAMA
    elif n in('abuela','mijo','pena'):
        if n=='abuela':
            q=sv(0,.45,t);p_,z_=O.anda(t*16,.26);ver(*BA,'mama');yy=y+1.6*(1-q);mama(t,0,yy,0,0,cab=(-.06,.06*sin(t*7),0),pie=p_ if q<1 else None,R=(-.40,-.42,1.42),L=(.40,-.42,1.42),cara=car('mama',T_,1.35,'feliz',br=-1.,bh=1.,lag=.8));confeti(t,0,y+.8);luces('panteon',(0,yy,0),0,.9);cam((.1,y-2.9,1.7),(0,y,1.60),46)
        else:
            ver(*BA,'mama','beto','gorro');pe=n=='pena';mama(t,.62,y-.22,0,-.32,cab=(.05,-.10+.05*sin(t*3),-.1),R=(-.30,-.58,1.38+.05*sin(t*8)) if pe else (-.36,-.50,1.15),mR='punta' if pe else 'abierta',L=(.32,-.35,1.0),cara=car('mama',T_,.9 if pe else (0 if t<1. else .9),'sonrie',br=-.3,bh=.4));B.pon((-.55,y+.05,0),.32,cab=(.04,.08,.10),R=(-.3,-.4,1.0),L=(.25,-.42,1.02),cara=car('beto',T_,1.15,'x',br=-.7,bh=.7,gx=.7));luces('panteon',(0,y,0),0,.95);cam((.03,y-4.5,1.65),(.03,y,1.72),40)
    elif n=='tumba':
        ver(*BA,'tumba');luces('panteon',(0,-.9,-.5),0,.55,1.2);A['p4'].location=(0,-2.0,.15);A['p4'].data.energy=60;cam((.45-.35*u,-5.2+.9*u,1.75),(0,-1.1,.78),40,-.03+.03*u)
    else:raise SystemExit('falta la toma '+n)
E1.toma=toma;cuadro=E1.cuadro
