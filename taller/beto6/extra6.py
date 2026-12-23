# lo nuevo de la parte 6: los esqueletos (señor Calaca, la Flaca y el de la guitarra), la fiesta, la torre de pizzas, las manos, el pastel, el biberon, las flores, la pala y la tumba de Beto
from extra5 import *
import gente as GE,skia
CAL=('calaca','flaca','musico')
_cara=GE.K.cara
def craneo(q,br=0,bh=0,ab=1.,gx=0,gy=0,boca='x',lag=0,N=1024):
    "calavera de azucar: cuencas negras con petalos y luz adentro, dientes"
    P=GE.K.P;s=skia.Surface(N,N);c=s.getCanvas();c.clear(0);pet=dict(calaca='ff8a1f',flaca='ff4f9a',musico='2bb8c9')[q];lu=dict(calaca='ffd23a',flaca='ff9ad0',musico='8affd8')[q]
    for sx in(-1,1):
        X=512+sx*205;Y=440
        for k in range(10):
            a=k*math.pi/5;c.drawCircle(X+128*math.cos(a),Y+122*math.sin(a),36,P(pet))
        c.drawOval(skia.Rect.MakeXYWH(X-122,Y-116,244,232),P('140c14'))
        if ab<.12:
            c.drawOval(skia.Rect.MakeXYWH(X-122,Y-116,244,232),P('e9dfca'));p=skia.Path();p.moveTo(X-90,Y+4);p.quadTo(X,Y+(-60 if boca=='feliz' else 55),X+90,Y+4);c.drawPath(p,P('140c14',22))
        else:
            r=50*(1.18 if ab>1.2 else 1);ix=X+gx*42;iy=Y+gy*36;c.drawCircle(ix,iy,r+22,P(lu,a=90,blur=16));c.save();c.clipRect(skia.Rect.MakeXYWH(X-122,Y+58-150*min(ab,1.4),244,300),True);c.drawCircle(ix,iy,r,P(lu));c.drawCircle(ix,iy,r*.45,P('ffffff'));c.restore()
        by=Y-190-bh*34;ii=X-sx*80;oo=X+sx*92;p=skia.Path();p.moveTo(ii,by+br*40);p.quadTo(X+sx*10,by-34,oo,by-br*22+10);c.drawPath(p,P('3a2430',24))
        if lag:
            p=skia.Path();x0=X+sx*20;p.moveTo(x0,Y+100);p.cubicTo(x0-14,Y+160,x0+16,Y+210,x0,Y+270+lag*40);c.drawPath(p,P('7fd8ff',28,a=225));c.drawCircle(x0,Y+280+lag*40,22,P('c9f1ff',a=240))
        c.drawCircle(512+sx*36,180,15,P(pet));c.drawCircle(512+sx*72,150,10,P('2bb8c9'))
    c.drawCircle(512,138,24,P('ff4f9a'));c.drawCircle(512,138,10,P('ffd23a'))
    p=skia.Path();p.moveTo(512,560);p.cubicTo(470,600,456,650,490,652);p.quadTo(508,650,512,628);p.quadTo(516,650,534,652);p.cubicTo(568,650,554,600,512,560);p.close();c.drawPath(p,P('140c14'))
    My=770;W=dict(O=70).get(boca,150);h=dict(A=92,E=52,O=92,c=34,S=150,feliz=96).get(boca,0);cu=dict(sonrie=30,feliz=34,triste=-34,chueca=12).get(boca,0)
    def dientes(y,al,n=8,ab_=1):
        for k in range(n):
            x0=512-W+k*2*W/n;u=((x0+W/n-512)/W)**2;c.drawRoundRect(skia.Rect.MakeXYWH(x0+2,y-cu*u,2*W/n-4,al),9,9,P('fffaf0'));c.drawRoundRect(skia.Rect.MakeXYWH(x0+2,y-cu*u,2*W/n-4,al),9,9,P('3a2430',7))
    if h:
        c.drawRoundRect(skia.Rect.MakeXYWH(512-W-10,My-46,2*W+20,h+78),46,46,P('140c14'));n=5 if W<100 else 8;dientes(My-40,34,n);dientes(My+h-8,32,n)
    else:
        dientes(My-34,36);dientes(My+4,34)
        for sx in(-1,1):p=skia.Path();p.moveTo(512+sx*W,My+2-cu);p.quadTo(512+sx*(W+22),My-cu*1.3,512+sx*(W+30),My-14-cu*1.5);c.drawPath(p,P('3a2430',12))
    return s.makeImageSnapshot()
GE.K.cara=lambda q,**k:craneo(q,**k) if q in CAL else _cara(q,**k)
HU='f1e6cf'
def costillas(pa,hu):
    capsula(.05,.56,hu,loc=(0,.10,-.04),pa=pa,anillos=6);capsula(.036,.30,hu,loc=(0,-.20,.22),pa=pa)
    for k in range(5):
        z=.52-k*.085;rx=(.25,.285,.29,.27,.23)[k];ry=.20
        for x in(-1,1):tubo([(x*rx*math.cos(a),.0-ry*math.sin(a),z+.03*math.sin(a)-.02) for a in[-1.5+i*(2.9 if k<4 else 2.2)/7 for i in range(8)]],.026,hu,pa)
    for x in(-1,1):tubo([(0,-.19,.55),(x*.2,-.13,.60),(x*.36,-.02,.55)],.03,hu,pa);esfera(.065,(x*.36,0,.52),hu,pa);esfera(.13,(x*.10,.02,-.02),hu,pa,(1.05,.75,.85))
class Calaca(Gente):
    def __init__(s,q):
        s.q=q;coleccion(q);s.r=vacio();s.B=vacio((0,0,.78),s.r);s.H=vacio((0,0,.60),s.B);hu=N(HU,.5,em=.06);s.piel=hu
        caja((.94,.80,.66),(0,0,.53),hu,.17,s.H,seg=8);caja((.70,.74,.36),(0,-.03,.18),hu,.12,s.H,seg=6);capsula(.07,.14,hu,loc=(0,.04,-.1),pa=s.H);costillas(s.B,hu)
        s.br={};s.pi={}
        for n,x in(('R',-1),('L',1)):
            u=capsula(.045,.29,hu,.045,pa=s.r);f=capsula(.042,.25,hu,.042,pa=s.r);esfera(.068,(0,0,0),hu,f);esfera(.055,(0,0,.25),hu,f);hs={p:mano(hu,p,-x) for p in('abierta','puno','punta')}
            for h in hs.values():h.parent=f;h.location=(0,0,.26)
            s.br[n]=(u,f,hs,x);t=capsula(.055,.34,hu,.05,pa=s.r);c=capsula(.05,.32,hu,.045,pa=s.r);esfera(.078,(0,0,0),hu,c);z=vacio(pa=s.r);s.pi[n]=(t,c,z,x)
            if q=='flaca':caja((.15,.28,.09),(0,-.05,.05),hu,.035,z)
            else:caja((.18,.36,.12),(0,-.06,.06),N('1b1420',.25,coat=.5),.05,z,seg=5)
        or_=N('ffc23a',.25,.9);ne=N('1d1726',.45);ro=N('d8263a',.45)
        if q=='calaca': # sombrero de charro y mono
            torno([(0,.50),(.16,.49),(.25,.36),(.31,.02),(.58,-.01),(.70,.08),(.735,.17),(.76,.16),(.735,.05),(.60,-.05),(0,-.05)],(0,.03,.90),ne,s.H,seg=48);dona(.745,.022,(0,.03,1.065),or_,s.H,seg=48);dona(.312,.03,(0,.03,.955),ro,s.H,seg=40)
            for i in range(14):a=i*math.pi/7;esfera(.030,(.53*math.cos(a),.03+.53*math.sin(a),.905),or_,s.H,(1,1,.6))
            for x in(-1,1):torno([(0,0),(.035,.0),(.10,.17),(.085,.20),(0,.20)],(0,-.24,.60),ro,s.B,(0,x*math.pi/2,0),20,(1,.55,1))
            esfera(.05,(0,-.255,.60),or_,s.B)
        if q=='flaca': # corona de flores y falda
            for i in range(9):
                a=math.pi*(1.0+i/8);p=(.44*math.cos(a),.02+.38*math.sin(a),.90+.06*math.sin(i*math.pi/8));m=N(('ff8a1f','ff4f9a','ffd23a')[i%3],.55);z=vacio(p,s.H,(0,0,a+math.pi/2))
                for k in range(6):b=k*math.pi/3;esfera(.06,(.07*math.cos(b),0,.07*math.sin(b)),m,z,(1,.6,1))
                esfera(.045,(0,-.03,0),N('fff1b0',.5),z)
            for x in(-1,1):dona(.08,.018,(x*.50,-.02,.20),or_,s.H,(math.pi/2,0,.3*x))
            fa=N('b21f8a',.5);torno([(.17,.04),(.25,-.05),(.36,-.32),(.47,-.60),(.45,-.62),(.2,-.55),(0,-.5)],(0,0,0),fa,s.B,seg=60,esc=(1.05,.85,1),ondas=.05)
            for z_,r_,h in((-.32,.375,'ffd23a'),(-.50,.44,'2bd0c0')):dona(r_,.020,(0,0,z_),N(h,.5),s.B,seg=48).scale=(1.06,.86,1)
        if q=='musico': # bombin y paliacate
            torno([(0,.34),(.16,.32),(.28,.22),(.31,.02),(.46,.0),(.49,.045),(.47,-.03),(0,-.04)],(0,.02,.88),N('6a3420',.5),s.H,seg=40);dona(.312,.028,(0,.02,.93),N('ffc23a',.5),s.H,seg=40)
            torno([(.10,.10),(.22,.06),(.27,.0),(.20,-.07),(0,-.26)],(0,-.03,.60),N('d8263a',.6,tex='ajedrez',esc=16,h2='ff6a5a'),s.B,seg=40,esc=(1,.9,1))
        s.cara,s.tex=plano_cara(.86,.80,imagen(q,{}),.10,s.H,(0,-.4035,.42));s.l=[None]*4
def pizzacaja(h,z,g,ca,c2,ro):
    caja((.62,.62,.075),(0,0,z),ca,.012,h,(0,0,g));caja((.63,.63,.018),(0,0,z+.03),c2,.006,h,(0,0,g));v=vacio((0,0,z),h,(0,0,g));caja((.30,.004,.035),(0,-.316,-.006),ro,0,v)
def hacer6(A):
    ca=N('e6d3ac',.7);c2=N('d2bb8c',.75);ro=N('c9241c',.5);r=random.Random(6);hu=N(HU,.5,em=.06)
    # luces de personaje para el panteon
    coleccion('luz6')
    for q,h,s_,sz in(('p1','ffe0bc',True,.3),('p2','35d6ee',False,1),('p3','ff7a3a',False,1)):A[q]=luz('AREA',(0,0,0),0,h,sz,sombra=s_)
    A['p4']=luz('POINT',(0,0,0),0,'7affa0',.5,sombra=False)
    coleccion('torre')
    for x,y,n in((-.98,-.95,17),(.98,-.95,15),(-.55,-.30,21),(.55,-.30,20),(0,.05,23)):
        h=vacio((x,y,0));[pizzacaja(h,.04+i*.085,r.uniform(-.09,.09),ca,c2,ro) for i in range(n)]
    ti=N('54423a',.95,tex='ruido',esc=6,h2='3a2c28',bump=.7)
    def monton(p,pa=None,k=1.):
        v=vacio(p,pa);v.scale=(k,)*3
        for i in range(22):a=r.uniform(0,6.28);q=.27*math.sqrt(r.random());esfera(r.uniform(.05,.10),(q*math.cos(a),q*math.sin(a),.02),ti,v,(1.2,1,.7),(r.random(),r.random(),0))
        return v
    coleccion('manos');A['manos']=[]
    for x,y,g in((0,-1.2,0),(-.62,-.55,.3),(.66,-.35,-.3),(-.95,.4,.2),(1.0,.6,-.2),(.12,.5,.1)):
        monton((x,y,0));v=vacio((x,y,-.6),None,(0,0,g));capsula(.05,.46,hu,.046,loc=(-.022,0,-.2),pa=v);capsula(.03,.44,hu,.03,loc=(.045,0,-.18),pa=v);esfera(.062,(0,0,.29),hu,v);z=mano(hu,'abierta',1);z.parent=v;z.location=(0,0,.31);z.scale=(1.35,)*3;A['manos'].append((v,z))
    coleccion('tierra');A['tierra']=[];monton((0,-1.2,0),k=1.6)
    for i in range(26):a=r.uniform(0,6.28);q=r.uniform(.05,.42);A['tierra'].append((esfera(r.uniform(.02,.05),(q*math.cos(a),-1.2+q*math.sin(a),.05),ti),a,q,r.uniform(.5,1.)))
    # fiesta: focos, papel picado, mesa con pizzas
    coleccion('fiesta');A['focos']=[];cs=[('ffb02a',7),('ff4f7a',6),('3fd8ff',6),('8aff5a',5)];cb=N('1a1620',.8)
    for x in(-2.35,2.35):
        for y in(-1.4,2.6,6.6):cil(.045,3.5,(x,y,1.75),N('5a3a2a',.8),seg=12)
    def tira(p,q,n,cae=.45,focos=True):
        p,q=V(p),V(q);pt=[p.lerp(q,i/12)-V((0,0,cae*4*(i/12)*(1-i/12))) for i in range(13)];tubo([tuple(a) for a in pt],.010,cb)
        for i in range(n):
            u=(i+.5)/n;a=p.lerp(q,u)-V((0,0,cae*4*u*(1-u)));h,e=cs[i%4]
            if focos:esfera(.058,tuple(a-V((0,0,.07))),N(h,em=e));
            else:
                m=N(('ff4f9a','ffc23a','2bc8d0','8a5aff','ff7a2a')[i%5],.8,em=.25);w=(q-p).length/n*.44;bm=bmesh.new();d=(q-p).normalized();t=[(-w,0),(w,0),(w,-.30),(w*.66,-.25),(w*.33,-.32),(0,-.26),(-w*.33,-.32),(-w*.66,-.25),(-w,-.30)];bm.faces.new([bm.verts.new(a+d*x+V((0,0,z))) for x,z in t]);obj('pp',malla(bm,liso=False),m=m)
                ho=N('2a1c3a',.9)
                for dx,dz in((-.45,-.08),(.45,-.08),(0,-.14)):esfera(w*.17,tuple(a+d*(dx*w)+V((0,-.004,dz))),ho,esc=(1,.15,1))
    for y,f in((-1.4,True),(.6,False),(2.6,True),(4.6,False),(6.6,True)):tira((-2.35,y,3.45),(2.35,y,3.45),10 if f else 11,.40,f)
    for x in(-2.35,2.35):tira((x,-1.4,3.45),(x,2.6,3.45),8);tira((x,2.6,3.45),(x,6.6,3.45),8)
    A['f1']=luz('POINT',(-1.5,1.2,2.6),130,'ffb060',.4,sombra=False);A['f2']=luz('POINT',(1.5,1.6,2.6),110,'ff5fa8',.4,sombra=False);A['f3']=luz('POINT',(0,4.6,2.6),150,'ffb060',.5,sombra=False)
    # confeti
    coleccion('confeti');A['conf']=[]
    for i in range(70):
        o=caja((.045,.004,.03),(0,0,0),N(('ff4f9a','ffd23a','2bd0e0','8aff5a','ff7a2a')[i%5],.6,em=.3),0);A['conf'].append((o,r.uniform(-1.6,1.6),r.uniform(-1.5,1.5),r.random(),r.uniform(2,7)))
    coleccion('guitarra');h=A['guitarra']=vacio();ma=N('c8792e',.3,tex='madera',esc=7,h2='a85c1c',coat=.6);os_=N('3a2014',.5);cil(.235,.10,(0,0,0),ma,h,(math.pi/2,0,0),b=.03,seg=40);cil(.175,.10,(0,0,.26),ma,h,(math.pi/2,0,0),b=.03,seg=40);caja((.24,.094,.24),(0,0,.14),ma,.02,h);cil(.075,.012,(0,-.052,.14),N('140c0a',.8),h,(math.pi/2,0,0));dona(.085,.012,(0,-.053,.14),N('ffd98a',.5),h,(math.pi/2,0,0));caja((.075,.05,.60),(0,-.03,.66),os_,.012,h);caja((.12,.045,.15),(0,-.02,1.0),os_,.02,h);caja((.16,.03,.03),(0,-.06,-.10),os_,.008,h)
    for i in range(4):cil(.004,1.04,(-.024+i*.016,-.068,.44),N('f4f1ea',.3,.8),h,seg=6)
    coleccion('pastel');h=A['pastel']=vacio();cr=N('fff3e4',.5);ros=N('ff8fc0',.45);cil(.40,.04,(0,0,-.02),N('e8eaf0',.2,.9),h,b=.012,seg=48);cil(.34,.22,(0,0,.11),cr,h,b=.03,seg=48);cil(.23,.18,(0,0,.31),ros,h,b=.03,seg=48);texto('¡ES BEBÉ!',.115,(0,-.352,.10),N('d8267a',.5),pa=h,ex=.004)
    for i in range(16):a=i*math.pi/8;esfera(.035,(.31*math.cos(a),.31*math.sin(a),.225),ros,h);esfera(.028,(.205*math.cos(a),.205*math.sin(a),.405),cr,h)
    for x,k in((-.09,'2bc8d0'),(0,'ffd23a'),(.09,'8a5aff')):cil(.014,.14,(x,0,.47),N(k,.5),h,seg=10);esfera(.022,(x,0,.565),N('ffb040',em=7),h,(1,1,1.6))
    coleccion('biberon');h=A['biberon']=vacio();cil(.085,.24,(0,0,0),N('fffaf2',.25,coat=.6),h,b=.03);cil(.088,.05,(0,0,.135),N('ff6fae',.4),h);torno([(.055,0),(.045,.03),(.022,.05),(.026,.075),(0,.09)],(0,0,.16),N('f0b27a',.5),h,seg=20)
    for i in range(4):caja((.05,.006,.008),(.0,-.085,-.07+i*.045),N('3f7fb0',.5),0,h)
    coleccion('flores');h=A['flores']=vacio();torno([(.02,-.26),(.05,-.2),(.16,.03),(.15,.03),(0,-.1)],(0,0,0),N('f7e6ff',.6),h,seg=24,ondas=.05)
    for i in range(9):
        a=i*2.4;q=.125*math.sqrt(i/9+.03);m=N(('ff8a1f','ffae1f','ff6a1a')[i%3],.6);z=vacio((q*math.cos(a),q*math.sin(a),.09+.05*(1-i/9)),h)
        for k in range(7):b=k*.9;esfera(.030,(.04*math.cos(b),.04*math.sin(b),0),m,z)
        esfera(.034,(0,0,.02),m,z)
    coleccion('pala');h=A['pala']=vacio();cil(.026,1.05,(0,0,0),N('a06a3a',.55,tex='madera',esc=9,h2='7d4e28'),h,seg=14);dona(.075,.022,(0,0,.58),N('c9241c',.4),h,(math.pi/2,0,0));me=N('aab2c0',.28,.85);bm=bmesh.new();pts=[(-.14,0),(.14,0),(.145,-.20),(.08,-.32),(0,-.38),(-.08,-.32),(-.145,-.20)];F=[[bm.verts.new((x,y+.25*x*x,z)) for x,z in pts] for y in(-.012,.012)];n=len(pts);bm.faces.new(F[0]);bm.faces.new(F[1][::-1]);[bm.faces.new((F[0][k],F[1][k],F[1][(k+1)%n],F[0][(k+1)%n])) for k in range(n)];bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);obj('pa',malla(bm,liso=False),(0,0,-.50),pa=h,m=me);cil(.036,.16,(0,0,-.47),me,h,seg=14)
    # la tumba de Beto con su hoyo
    coleccion('tumba');pi_=N('8b91a6',.85,tex='ruido',esc=4,h2='6d7388',bump=.3);nc=N('14101c',.8);y=-.9;caja((1.30,.26,.98),(0,y,.49),pi_,.03);cil(.65,.26,(0,y,.98),pi_,None,(math.pi/2,0,0),b=.03,seg=56);caja((1.6,.55,.18),(0,y,.07),pi_,.03)
    for t,z,s_,m in(('R.I.P.',1.36,.12,nc),('BETO',1.03,.36,nc),('EL REPARTIDOR',.76,.095,nc)):texto(t,s_,(0,y-.135,z),m,ex=.004)
    caja((.80,.03,.20),(0,y-.15,.47),N('ffd23a',.5),.01,rot=(0,.06,0));texto('APARTADO',.125,(0,y-.172,.47),N('c9241c',.5),(math.pi/2,-.06,0),ex=.003)
    caja((1.0,1.35,.02),(0,y-1.05,.012),N('050308',1.),0)
    for i in range(46):
        a=i/46*6.283;x_,y_=.60*max(-1,min(1,1.35*math.cos(a))),.78*max(-1,min(1,1.35*math.sin(a)));esfera(r.uniform(.05,.11),(x_+r.uniform(-.03,.03),y-1.05+y_,.02),ti,None,(1.2,1,.7),(r.random(),r.random(),0))
    monton((1.25,y-.7,.02),k=1.8);monton((1.32,y-.6,.16),k=1.1)
    return A
