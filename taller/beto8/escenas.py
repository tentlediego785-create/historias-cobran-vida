# tomas de la parte 8. Usa el motor, los personajes y los lugares de ../beto a ../beto7
import sys,os,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__));VS=[os.path.join(AQ,'..',x) for x in('beto7','beto6','beto5','beto4','beto3','beto2','beto')];sys.path[:0]=[AQ];sys.path+=VS
import tomas
sp=importlib.util.spec_from_file_location('escenas7',os.path.join(VS[0],'escenas.py'));E7=importlib.util.module_from_spec(sp);sp.loader.exec_module(E7)
globals().update({k:v for k,v in vars(E7).items() if not k.startswith('__')})
sys.path.insert(0,AQ)
from extra8 import *
CD=E7.CD;K=E6.K;Y=E6.Y;P=E6.P;hacer8(A,B,Q);E1.TODAS[:]=list(COL)
RELOJ={'reloj','dos'}
def ch(p,rot,pa=None,e=1.3):ob('chancla2',pa,p,rot,e)
def humo(p,s):
    COL['humo'].hide_render=False
    for i,(o,d,k) in enumerate(A['humo']):
        d=d*(.12,.62,1.)[i%3]
        g=min(1,s/.22)**.6;f=max(0,1-max(0,s-.35)/(.85*k));o.location=V(p)+d*(.35+.75*g+.25*s)+V((0,0,.35*s*k));o.scale=(max(.001,g*f*k),)*3
def toma(n,t,u,T_):
    for i in range(4):A[f's{i+1}']=NOC[i]
    for x in SALA+BOD+DES+NOC:x.data.energy=0
    for x,e_ in zip(PF,(130,110,150)):x.data.energy=e_
    BG.inputs[1].default_value=.42;brilloC(1);brilloL(1);rojo(0);A['faro'].data.energy=0;A['lr7'].data.energy=0;A['lt7'].data.energy=0;A['pu7'].rotation_euler.z=0;em(A['hue7'],3.);em(A['fu7'],1.4)
    A['p1'].data.color=rgb('ffe0bc')[:3];A['p2'].data.color=rgb('35d6ee')[:3];A['p3'].data.color=rgb('ff7a3a')[:3];A['p4'].data.color=rgb('7affa0')[:3]
    for o in('chancla2','auricular','telefono','uvas','uva1','huevos','huevo1','reloj'):ob(o,None,(0,0,0))
    for x,e_ in zip(G7,GE7):x.data.energy=e_
    for q in CAL:cabeza_en(q)
    B.r.rotation_euler=(0,0,0);A['aur'].location=(0,.09,.235);A['aur'].rotation_euler=(0,0,0);A['sudor'].parent=B.H;ob('chistera',Q.H,(0,0,.94));ob('cono',B.H,(0,0,.93),(.04,.10,0))
    w=.02*sin(T_*2.2);y=Y;b_=lambda ab=1.,q='x',**k:car('beto',T_,ab,q,**k);m_=lambda ab=1.,q='sonrie',**k:car('mama',T_,ab,q,**k);C_=lambda ab=1.,q='sonrie',**k:car('calaca',T_,ab,q,**k)
    BA=['local','luz6','globos'];BE=['beto','cono'];DO=['doble','chistera'];fr=lambda k=.95:luces('panteon',(0,y,0),0,k,1.)
    def beto(x=0,yy=None,z=0,g=0,**k):B.pon((x,y if yy is None else yy,z),g,**{'cad':w,**k})
    def dd(x=0,yy=None,z=0,g=0,**k):dob(x,y if yy is None else yy,z,g,**{'cad':w,**k})
    def tenebra(k=.16):
        BG.inputs[1].default_value=.16
        for x in G7:x.data.energy*=k
    # ---------- dos o tres personajes
    if n in('dosbetos','soloqueda','otro'):
        ver(*BA,*BE,*DO);
        if n=='dosbetos':
            beto(-.58,g=.10,cab=(.02,.05,.25*sin(t*5)),R=(-.42,-.40,1.25),L=(.42,-.45,1.40),mL='punta',cara=b_(1.2,br=-.8,bh=.7,gx=.8));dd(.58,g=-.10,cab=(.02,-.05,-.12),R=(-.16,-.46,1.15),L=(.16,-.46,1.15),cara=CD(T_,.75,'sonrie',br=.3,bh=.3,gx=-.6))
        if n=='soloqueda':
            q=sv(.1,.5,t);beto(-.52,g=.55*q,cab=(.03,.06*sin(t*4),.25*q),R=(-.3,-.46,1.15),L=(.34,-.46,1.15),mR='puno',mL='puno',cara=b_(.75,'chueca',br=.8,gx=.7));dd(.52,g=-.55*q,cab=(.03,0,-.25*q),R=(-.2,-.46,1.12),L=(.2,-.46,1.12),cara=CD(T_,.65,'sonrie',br=.7,gx=-.7))
        if n=='otro':
            s=abs(sin(t*5));L_=['huevo1','uvas','uva1'];ver(*BA,*BE,*DO,*L_);ob('huevo1',B.r,(-.10,-.60,1.42+.17*s));ob('uvas',Q.r,(.32,-.54,1.14),e=1.2);ob('uva1',Q.r,(-.08,-.60,1.38+.22*s));beto(-.56,g=.05,cab=(.05,.08*sin(t*5),0),lado=.03*sin(t*5),R=(-.17,-.50,1.32+.16*s),L=(.42,-.30,1.0),cara=b_(.7+.6*s,'O' if s>.6 else 'm',br=-1.,bh=.5));dd(.58,g=-.05,cab=(-.03,-.06,0),R=(-.16,-.50,1.28+.2*s),L=(.32,-.48,.98),mL='puno',cara=CD(T_,.6,'O' if s>.75 else 'sonrie',bh=.4))
        fr(1.);cam((0,y-4.7+.3*u,1.68),(0,y,1.80),40);return
    if n=='prueba':
        ver(*BA,'mama',*BE,*DO);mama(t,0,y-.28,0,0,cab=(.04,.05*sin(t*3),.3*sin(t*2.4)),R=(-.45,-.30,.95),mR='puno',L=(.45,-.30,.95),mL='puno',cara=m_(.75,'chueca',br=1.,bh=.1,gx=.7*sin(t*2.4)))
        beto(-.90,y+.40,g=.18,cab=(.03,.05,-.2),R=(-.3,-.44,1.3),L=(.3,-.44,1.3),cara=b_(1.3,br=-.9,bh=.8,gx=.7));dd(.90,y+.40,g=-.18,cab=(-.03,0,.15),R=(-.2,-.46,1.0),L=(.2,-.46,1.0),cara=CD(T_,.65,'sonrie',br=.2,bh=.3,gx=-.5));fr(1.);cam((0,y-5.2,1.6),(0,y,1.62),37);return
    if n=='traigan':
        ver(*BA,'calaca');cal('calaca',0,y,0,0,cab=(.05,.06*sin(t*2),0),R=(-.30,-.58,1.45),mR='punta',L=(.45,-.45,1.1),cara=C_(1.,bh=.2,br=.4));fr(.85);cam((.1,y-3.5+.3*u,1.6),(0,y,1.78),46);return
    if n=='huevos':
        ver(*BA,'huevos',*BE);ob('huevos',B.r,(0,-.74,1.10),(.35,0,0),1.15);beto(0,R=(-.42,-.46,1.05),L=(.42,-.46,1.05),cab=(.25,0,0),cara=b_(1.2,'sonrie',bh=.7,gy=.4));fr(1.);cam((.12-.1*u,y-2.5,2.35),(0,y-.55,1.30),46);return
    if n in('risa','nohuevos'):
        ver(*BA,'mama','calaca','flaca');s=abs(sin(t*9)) if n=='risa' else 0;mama(t,0,y-.2,.03*s,0,cab=(-.12-.05*s if n=='risa' else .05,.05*sin(t*4),.16*sin(t*10) if n!='risa' else 0),R=(-.10,-.45,1.0) if n=='risa' else (-.26+.10*sin(t*12),-.55,1.50),mR='abierta' if n=='risa' else 'punta',L=(.40,-.42,1.2),cara=m_(0 if n=='risa' and t<1. else .9,'feliz' if n=='risa' else 'sonrie',br=-.5,bh=.6))
        for q,x,f in(('calaca',-.98,0),('flaca',1.0,1)):cal(q,x,y+.85,.05*abs(sin(t*9+f)),0,cab=(-.15,.08*sin(t*9+f),0),R=(-.12,-.4,1.0),L=(.12,-.4,1.0),cara=car(q,T_,.05,'feliz',fija='feliz',bh=.6))
        fr(1.);cam((0,y-4.1,1.62),(0,y,1.72),41);return
    if n=='uvas':
        ver(*BA,'uvas',*DO);ob('uvas',Q.r,(.0,-.78,1.24+.02*sin(t*3)),(0,0,t*.5),1.55);dd(0,cab=(.02,.06*sin(t*1.6),0),R=(-.10,-.58,1.02),L=(.12,-.56,.98),mR='puno',cara=CD(T_,.7,'sonrie',br=.1,bh=.4));fr(.95);cam((.25-.2*u,y-2.75,1.62),(0,y-.3,1.60),46);return
    if n in RELOJ:
        ver(*BA,'reloj');ob('reloj',None,(0,.0,1.95),(0,0,.05*sin(t*2)));f=(t/1.1) if n=='reloj' else 1+.0*t;a=-.16*(1-min(1,int(f*3)/2)) if n=='reloj' else -.10*(1-min(1,int(t*4)/2));A['mm'].rotation_euler.y=a*2;A['mh'].rotation_euler.y=a*.3;A['reloj'].rotation_euler.y=.03*sin(t*26);luces('panteon',(0,0,.3),0,.75,1.);cam((.25-.3*u,-3.4+.2*u,1.75),(0,0,1.95),50,.02*sin(t*20));return
    if n in('grillos',):
        ver(*BA,'mama',*DO,'flaca');mama(t,0,y,0,0,R=(-.45,-.30,.95),L=(.45,-.30,.95),cara=car('mama',T_,1.3,'x',fija='x',br=-.2,bh=.8));dd(.95,y+.5,g=-.1,cara=CD(T_,1.3,'x',br=-.2,bh=.9));cal('flaca',-1.0,y+.5,0,.1,cara=car('flaca',T_,1.4,'O',fija='O',bh=.7));fr(.9);cam((0,y-4.8,1.62),(0,y,1.72),38);return
    if n=='querida':
        ver(*BA,'mama',*DO);q=sv(.2,.7,t)*(1-.6*sv(1.4,1.8,t));dd(-.50,y+.05,g=.40,cab=(.12*q,.05,.15),inc=.16*q,R=(-.05,-.42,1.05),L=(.46,-.50,1.25),cara=CD(T_,.6,'sonrie',bh=.4,gx=.5));mama(t,.52,y-.02,0,-.35,cab=(.02,.08,-.05),R=(-.42,-.50,1.22),L=(.10,-.44,1.15),cara=m_(1.,'x' if t>1.4 else 'sonrie',br=.5*sv(1.3,1.7,t)-.2,bh=.4,gx=-.6));fr(.95);cam((0,y-4.3,1.65),(0,y,1.80),41);return
    if n=='vuela':
        x=-1.5+2.6*u;ver(*BA,'chancla2');ch((x,-1.2,1.75+.25*sin(u*pi)),(1.30+.25*sin(t*7),t*12,.25),None,2.4);luces('panteon',(x,-1.2,.2),0,.8,1.1);cam((x+.1,-3.0,1.62),(x,-1.2,1.88),44,.12*sin(t*5));return
    if n=='pega':
        ver(*BA,'chancla2',*DO);h=.20;q=min(1,t/h);p=V((.8,y-2.6,1.5)).lerp(V((.02,y-.60,1.72)),q);z=max(0,t-h)
        if z:p+=V((.9*z,-1.6*z,1.5*z-5*z*z))
        ch(tuple(p),(1.35,t*(22 if not z else 11),.2),None,1.7);k=sv(0,.10,z);dd(0,cab=(-.45*k,.22*k,.25*k),inc=-.14*k,R=(-.35-.25*k,-.40,1.15+.35*k),L=(.35+.25*k,-.40,1.15+.35*k),cara=CD(T_,1.3 if not z else .05,'O',fija='O' if not z else 'S',br=-.8,bh=.9));fr(1.);cam((.1,y-3.4,1.62),(0,y,1.86),45,.05*k*sin(t*40));return
    if n=='puff':
        s=t-.22;ver(*BA,'chistera',*(['doble'] if s<.14 else []));
        if s<.14:dd(0,cab=(-.1,.25*sin(t*14),.1),lado=.08*sin(t*14),R=(-.5,-.3,1.4),L=(.5,-.3,1.4),cara=CD(T_,.05,'O',fija='O',br=-1.))
        if s>0:humo((0,y,1.35),s)
        if s>=.14:
            v=s-.14;z=max(.06,2.30+1.2*v-6.*v*v);ob('chistera',None,(.0+.15*v,y-.55,z),(.35*sin(v*9)*max(0,1-v),.3*sin(v*7)*max(0,1-v),0),1.)
        COL['chistera'].hide_render=False;fr(1.);cam((.1,y-4.6,1.75),(0,y,1.35),40);return
    if n=='este':
        ver(*BA,'mama',*BE,'calaca','musico');mama(t,.40,y-.12,0,-.42,cab=(-.04,-.16,.05*sin(t*4)),R=(-.48,-.42,1.42),L=(.10,-.55,1.32),cara=m_(1. if t>.9 else 0,'feliz',br=-.8,bh=.8));beto(-.44,g=.25,cab=(-.03,.14,0),R=(-.42,-.35,1.55),mR='puno',L=(.40,-.42,1.15),cara=b_(.9 if t<.5 else 0,'feliz',br=-.8,bh=.9))
        for q,x,f in(('calaca',-1.2,0),('musico',1.3,2)):baila(q,t,x,y+1.5,0,f,car(q,T_,1.1,'feliz',bh=.8))
        confeti(t,0,y+.6);fr(1.);cam((0,y-4.3,1.62),(0,y,1.78),41);return
    if n=='unico':
        ver(*BA,*CAL,*BE);q=abs(sin(t*7));beto(0,z=.12*q,cab=(-.08,.08*sin(t*7),0),R=(-.50,-.25,1.72),L=(.50,-.25,1.72),mR='puno',mL='puno',cara=b_(1.,'feliz',br=-.4,bh=.9));baila('calaca',t,.98,y+.9,-.1,0,C_(1.2,'feliz',bh=.8));baila('flaca',t,-1.0,y+.9,.1,1.,car('flaca',T_,1.1,'feliz',bh=.8));baila('musico',t,.25,y+2.0,0,2.2,car('musico',T_,1.1,'feliz',bh=.8));confeti(t,0,y+.3);fr(1.);cam((0,y-5.0+.3*u,1.7),(0,y,1.85),38);return
    if n=='suena':
        ver(*BA,'telefono');on=int(t*2.4)%2==0;g=on*1.;ob('telefono',None,(-.35,1.30,1.14),(0,.03*sin(t*70)*g,.15),1.15);A['aur'].location=(.012*sin(t*80)*g,.09,.25+.03*abs(sin(t*60))*g);A['aur'].rotation_euler=(0,.10*sin(t*66)*g,0);luces('panteon',(-.35,1.2,-.4),0,.55,.6);cam((-.15-.1*u,-.95+.2*u,1.72),(-.35,1.3,1.27),46,.02*sin(t*40)*g);return
    if n in('andas','corro'):
        c=n=='corro';ver(*BA,'mama',*BE,*([] if c else ['auricular']))
        for x in G7:x.data.energy*=.5
        BG.inputs[1].default_value=.28
        if c:
            q=sv(.0,.5,t);beto(-.50,y-.25,g=.05,cab=(.02,.05*sin(t*18),.55*sin(t*4)),R=(-.45,-.30,1.55),L=(.40,-.42,1.40),cara=b_(1.5,'S',br=-1.,bh=1.2,gx=.8));mama(t,.58,y+.35,0,-.12,cab=(.10,.10,0),R=(-.40-.2*q,-.42,1.15+.25*q),L=(.40+.2*q,-.42,1.15+.25*q),cara=m_(1.,'sonrie',fija='sonrie',br=1.,rojo=1))
            fr(.75);A['p4'].data.color=rgb('ff2a2a')[:3];A['p4'].location=(.8,y-.6,.8);A['p4'].data.energy=20;cam((0,y-4.7,1.66),(0,y,1.80),40);return
        ob('auricular',B.H,(.62,-.08,.30),(0,pi/2,.15),1.);beto(-.36,y-.25,cab=(.04,-.08,0),L=(.52,-.24,1.56),mL='puno',R=(-.35,-.46,1.1),cara=b_(1.45,br=-1.,bh=1.,gx=.9*sv(.5,.9,t)));mama(t,.72,y+1.5,0,-.18,cab=(.08,.10,0),R=(-.14,-.46,1.10),L=(.14,-.46,1.10),cara=car('mama',T_,.9,'sonrie',fija='sonrie',br=.2,bh=.2,gx=-.5));luces('panteon',(-.36,y-.35,0),0,.75,1.);cam((-.02,y-4.5,1.68),(-.02,y,1.80),42);return
    if n in('ella','quepasa','rojos'):
        tenebra(.45 if n=='ella' else .18);ver(*BA,'mama');ro=n=='rojos';luces('panteon',(0,y,0),0,.42 if n=='ella' else .22,1.);A['p4'].data.color=rgb('ff2a2a')[:3];A['p4'].location=(0,y-1.0,.5);A['p4'].data.energy=45 if ro else(10 if n!='ella' else 0)
        if n=='ella':mama(t,0,y,0,0,cab=(.10,0,0),R=(-.14,-.46,1.10),L=(.14,-.46,1.10),cara=car('mama',T_,.9,'sonrie',fija='sonrie',br=.2,bh=.1));cam((0,y-4.2+1.0*u,1.6),(0,y,1.72),46)
        else:mama(t,0,y,0,0,inc=.08,cab=(.14,.22*sv(.1,1.2,t) if not ro else .22,0),R=(-.16,-.50,1.20),L=(.16,-.50,1.20),cara=m_(.85,'sonrie',br=.6 if not ro else 1.,rojo=1 if ro else 0));cam((.05,y-(3.0-.5*u if not ro else 2.5-.5*u),1.42),(0,y,1.74),46,.03)
        return
    # ---------- mama sola
    if n in('lasdoce','ano','sedice','muybonito','falta','quita','agacha','tres_'):
        L_=[];kw={};d=3.5;k=.95;mz=1.80;cz=1.6
        if n=='lasdoce':kw=dict(cab=(.04,.06*sin(t*2),0),R=(-.30,-.56,1.48),mR='punta',L=(.45,-.30,.95),mL='puno',cara=m_(.8,'x',br=.9,bh=.1))
        if n=='ano':kw=dict(cab=(-.10,.05*sin(t*14),0),R=(-.46,-.30,1.60),L=(.46,-.30,1.60),cara=m_(1.5,'S',br=-.9,bh=1.1));d=3.3
        if n=='sedice':s=abs(sin(t*8));kw=dict(cab=(.08,.04*sin(t*8),0),inc=.06,R=(-.28,-.58,1.42+.12*s),mR='punta',L=(.45,-.30,.95),mL='puno',cara=m_(.85,'A',br=1.2,bh=.1));d=3.2
        if n=='muybonito':q=sv(.8,1.4,t);kw=dict(cab=(.03,.16*q,0),R=(-.10,-.52,1.38),mR='punta',L=(.14,-.44,1.02),cara=m_(1.-.45*q,'chueca',br=.6*q,bh=.3,gx=.8*q))
        if n=='falta':
            tenebra(.35);k=.45;kw=dict(cab=(.12-.05*u,.0,0),R=(-.45,-.30,.95),mR='puno',L=(.45,-.30,.95),mL='puno',cara=m_(.75,'chueca',br=1.3,bh=0));d=3.6-.7*u;cz=1.4
        if n=='quita':
            L_=['chancla2'];q=sv(.55,.95,t);h=sv(0,.35,t)*(1-q);p=V((-.38-.06*q,-.42,.62+1.05*q));kw=dict(inc=.55*h,cab=(-.15*h,.06*sin(t*5),0),cad=-.10*h,R=tuple(p),mR='puno',L=(.45,-.20,.98),mL='puno',cara=m_(.8,'chueca',br=1.3));ch((p.x,p.y-.08,p.z+.24),(1.35,-.2,.1),O.r,1.5);d=3.9;mz=1.65
        if n=='agacha':L_=['chancla2'];p=V((-.44,-.42,1.42+.04*sin(t*5)));kw=dict(cab=(-.03,.10*sin(t*2),0),R=tuple(p),mR='puno',L=(.10,-.46,1.18),cara=m_(1. if t>.4 else 0,'feliz',br=-.4,bh=.6));ch((p.x,p.y-.08,p.z+.24),(1.35,-.2,.1),O.r,1.4);d=3.8
        ver(*BA,'mama',*L_)
        if n in('lasdoce','ano','sedice','agacha'):publico(T_,'O' if n!='agacha' else 'feliz',1.2,bh=.7)
        mama(t,0,y,0,0,**kw);fr(k);cam((.1,y-d,cz),(0,y,mz),46);return
    # ---------- un solo Beto (o el otro)
    L_=[];kw={};z=0;d=3.3;l=46;mz=1.86;cz=1.70;k=.95;pub=None;conf=False;doble=False;yy=y
    if n=='inicio':kw=dict(cab=(.04,.05*sin(t*3),.28*sin(t*3)),R=(-.22,-.48,1.25),L=(.22,-.48,1.25),cara=b_(1.25,br=-.8,bh=.7,gx=.7*sin(t*3)));pub='O'
    if n=='original':kw=dict(cab=(-.06,.05,0),R=(-.12,-.46,1.18),mR='punta',L=(.45,-.40,1.35),cara=b_(1.,'sonrie',br=.2,bh=.5))
    if n=='newyear':q=abs(sin(t*7));z=.12*q;kw=dict(cab=(-.08,.08*sin(t*7),0),R=(-.52,-.25,1.72),L=(.52,-.25,1.72),cara=b_(1.1,'feliz',bh=.9));conf=True;pub='feliz';d=3.8;mz=1.9
    if n=='easy':kw=dict(cab=(.0,.14*sv(.5,.9,t),0),R=(-.42,-.50,1.40),mR='punta',L=(.42,-.25,1.0),mL='puno',cara=b_(.7,'chueca',br=.3,bh=.5))
    if n=='traigo':L_=['huevos'];q=sv(.1,.9,t);p,zz=B.anda(t*9,.16);ob('huevos',B.r,(0,-.60,.78+.25*q),(.1,0,0));kw=dict(pie=p,cad=zz,cab=(-.04,.05*sin(t*9),0),R=(-.42,-.46,.75+.25*q),L=(.42,-.46,.75+.25*q),cara=b_(1.,'sonrie',bh=.6));yy=y+1.3*(1-u);d=4.0;mz=1.7
    if n=='eggs':L_=['huevos'];ob('huevos',B.r,(0,-.62,1.08+.05*abs(sin(t*8))),(.45,0,0));kw=dict(cab=(-.06,.12,0),R=(-.42,-.46,1.03+.05*abs(sin(t*8))),L=(.42,-.46,1.03+.05*abs(sin(t*8))),cara=b_(.9,'sonrie',bh=.8));d=3.4;mz=1.75
    if n=='wait':L_=['huevos'];ob('huevos',B.r,(0,-.60,.98),(.30,0,0));q=sv(.9,1.2,t);kw=dict(cab=(.22*(1-q)+.02,.20*q,0),R=(-.42,-.46,.93),L=(.42,-.46,.93),cara=b_(1.2,br=-.7,bh=.9,gy=.8*(1-q),gx=.3*q));d=3.4;mz=1.75;pub='x'
    if n=='permitame':doble=True;L_=['uvas'];q=sv(.1,.5,t)*(1-sv(1.0,1.4,t));ob('uvas',Q.r,(.46,-.52,1.24-.10*q),e=1.2);kw=dict(inc=.32*q,cab=(.10*q,0,0),R=(-.05,-.42,1.05),L=(.44,-.46,1.06-.10*q),mL='puno',cara=CD(T_,.65,'sonrie',bh=.3));d=4.0;mz=1.7;pub='O'
    if n=='presumido':kw=dict(cab=(.03,.10,.20*sin(t*2)),R=(.12,-.42,1.14),L=(-.12,-.44,1.08),cara=b_(.6,'chueca',br=.9,gx=.9 if t<1.2 else 0))
    if n=='comeuva':doble=True;L_=['uva1','uvas'];q=sv(.1,.6,t);ob('uvas',Q.r,(.34,-.54,1.10),e=1.15);kw=dict(cab=(-.06,.05,0),R=(-.16,-.50,1.25+.28*q),L=(.33,-.48,.94),mL='puno',cara=CD(T_,.55 if t<.75 else 0,'O',fija='O' if .3<t<.75 else 'sonrie',bh=.5));ob('uva1',Q.r,(-.07,-.60,1.34+.27*q));pub='feliz'
    if n in('comehuevo','shell'):
        L_=['huevo1'];
        if n=='comehuevo':q=sv(.6,1.5,t);ob('huevo1',B.r,(-.20+.12*q,-.62,1.30+.24*q),(0,.3,0),1.2);kw=dict(cab=(.05,.05,0),R=(-.26+.08*q,-.50,1.20+.24*q),L=(.4,-.35,1.05),cara=b_(1.3,br=-1.,bh=.8,gy=.7*(1-q)));d=3.1
        else:s=sin(t*24);ob('huevo1',B.r,(-.02,-.52,1.60),(1.57,.2,0),1.15);kw=dict(cab=(.03+.03*s,.05*sin(t*12),0),R=(-.18,-.50,1.46),L=(.42,-.30,1.55),cara=b_(1.5 if int(t*3)%2 else .5,'S',fija='S',br=-1.,bh=.9));d=2.8
    if n=='nopuedo':L_=['sudor','huevos'];a,b=temblor(t,.008);ob('huevos',B.r,(.0,-.58,.90),(.35,0,0),.95);kw=dict(cab=(.10+.12*u,.18,0),lado=.05*sin(t*3),cad=-.06*u,R=(-.40,-.44,.86),L=(.40,-.44,.86),cara=b_(.5,'triste',br=-1.,bh=.4));d=3.3;mz=1.72
    if n in('tres','uno'):
        ver(*BA,'calaca','musico','flaca');cal('calaca',0,y,.06*abs(sin(t*9)),0,cab=(-.08,.08*sin(t*9),0),R=(-.50,-.30,1.68),mR='punta' if n=='uno' else 'abierta',L=(.50,-.30,1.55),cara=C_(1.3,'A',bh=.8));baila('flaca',t,-.98,y+.9,.1,1.,car('flaca',T_,1.2,'A',bh=.8));baila('musico',t,.98,y+.9,-.1,2.,car('musico',T_,1.2,'A',bh=.8));fr(.9);cam((0,y-(4.4 if n=='tres' else 3.5),1.7),(0,y,1.85),42);return
    if n=='feliz':q=abs(sin(t*6));z=.22*q;kw=dict(cab=(-.14,.08*sin(t*6),0),R=(-.54,-.20,1.78),L=(.54,-.20,1.78),cara=b_(1.3,'S',br=-.5,bh=1.2));conf=True;pub='feliz' if t<1. else 'O';d=3.9;mz=1.95
    if n=='ohno':a,b=temblor(t,.010);kw=dict(cab=(.06+b,.05,0),R=(-.18,-.48,1.36),L=(.2,-.48,1.34),lado=a,cara=b_(1.45,br=-1.,bh=1.));d=3.3-.4*u;k=.8
    if n=='agacho':q=sv(.35,.75,t);zz=-.44*q;kw=dict(cad=zz,inc=.22*q,cab=(.10*q-.05,.05*sin(t*20),0),R=(-.40-.02*q,-.32,1.62+zz),L=(.40+.02*q,-.32,1.62+zz),cara=b_(1.5 if q<.7 else .05,'S',br=-1.,bh=1.1));d=3.7;mz=1.78-.32*q;L_=['chancla2'];v=(t-1.05)/.35;ch((.25-.2*v,y-1.9+2.9*v,1.98+.35*v),(1.35,t*20,.2),None,1.4) if 0<v<1.6 else L_.clear()
    if n=='disculpe':doble=True;kw=dict(cab=(.0,.16,0),R=(-.40,-.44,1.35),L=(.40,-.44,1.35),cara=CD(T_,1.1,br=-.5,bh=.7));d=3.3
    if n=='pum':q=sv(0,.25,t);zz=-.35*(1-q);kw=dict(cad=zz+.03*abs(sin(t*10)),cab=(-.06,.05*sin(t*8),0),R=(-.44,-.42,1.50+zz),mR='punta',L=(.46,-.30,1.60+zz),cara=b_(1.4,'S',br=-.6,bh=1.1,gx=.5));d=3.5
    if n=='gane':kw=dict(cab=(-.06,.06*sin(t*6),0),R=(-.44,-.30,1.62),L=(.44,-.30,1.62),mR='puno',mL='puno',cara=b_(1.1,'feliz',br=-1.,bh=.9,lag=.7));conf=True;pub='feliz'
    if n in('bueno','mijo','encasa'):
        L_=['auricular'];ob('auricular',B.H,(.62,-.08,.30),(0,pi/2,.15),1.);kw=dict(L=(.52,-.24,1.56),mL='puno')
        if n=='bueno':kw.update(cab=(-.03,-.10,0),R=(-.40,-.45,1.3),cara=b_(1.,'sonrie',bh=.6))
        if n=='mijo':kw.update(cab=(.03+.04*sin(t*4),-.10,0),R=(-.20,-.48,1.10),cara=b_(.8,'feliz',fija='sonrie',br=-.3,bh=.5,gx=-.4))
        if n=='encasa':q=sv(.3,.7,t);kw.update(cab=(.03,-.10+.08*q,0),R=(-.38,-.45,1.05),cara=b_(.9+.55*q,'sonrie' if q<.5 else 'x',br=-1.*q,bh=.4+.6*q));k=.95-.25*q;d=3.2-.5*u
    if n in('bro','ojos'):
        a,b=temblor(t,.010 if n=='bro' else .016);tenebra(.55);BG.inputs[1].default_value=.30
        if n=='bro':kw=dict(cab=(.06+b,.05,0),R=(-.12,-.52,1.38),mR='abierta',L=(.22,-.46,1.10),lado=a,cara=b_(1.45,br=-1.,bh=1.,gx=.9 if 1.2<t<1.8 else 0));d=3.0;k=.75
        else:kw=dict(cab=(-.08+b,.05*sin(t*10),0),R=(-.46,-.30,1.64),L=(.46,-.30,1.64),lado=a,cara=b_(1.5,'S',br=-1.,bh=1.2));d=3.0;k=.85
    if n=='ustedes':
        ver(*BA,*BE,'mama');beto(-.52,g=.08,cab=(.03*sin(t*7),.07*sin(t*3),0),R=(-.30,-.62,1.40+.04*sin(t*8)),mR='punta',L=(.35,-.4,1.05),cara=b_(1.25,br=-1.,bh=.8));mama(t,.60,y+.10,0,-.12,cab=(.10,-.12*sin(t*1.5),0),R=(-.55,-.44,1.30),L=(.55,-.44,1.30),cara=m_(.9,'sonrie',fija='sonrie',br=1.,rojo=1));fr(.95);A['p4'].data.color=rgb('ff2a2a')[:3];A['p4'].location=(.8,y-.8,.8);A['p4'].data.energy=18;cam((0,y-4.8,1.68),(0,y,2.02),40);return
    ver(*BA,*(DO if doble else BE),*L_)
    if pub:publico(T_,pub,1.3 if pub=='O' else 1.1,bh=.7)
    if conf:confeti(t,0,yy+.7)
    (dd if doble else beto)(0,yy,z,0,**kw);luces('panteon',(0,yy,0),0,k,1.);cam((.1,y-d,cz),(0,y,mz),l)
E1.toma=toma;cuadro=E1.cuadro
