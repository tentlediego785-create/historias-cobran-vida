import sys,time
from mundo import *
from tomas import *
FPS=12
BG=mundo();A=hacer();P={q:Gente(q) for q in('beto','jefe','chuy')};B,J,C=P['beto'],P['jefe'],P['chuy']
cd=bpy.data.cameras.new('c');CM=bpy.data.objects.new('c',cd);SC.collection.objects.link(CM);SC.camera=CM
TODAS=list(COL)
sin,cos,pi=math.sin,math.cos,math.pi
def sv(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def cam(p,q,l=50,roll=0):
    CM.location=p;r=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler();CM.rotation_euler=r;CM.rotation_euler.rotate_axis('Z',roll);cd.lens=l
def lz(l,p,mi,e):l.location=p;l.data.energy=e;l.rotation_euler=(V(mi)-V(p)).to_track_quat('-Z','Y').to_euler()
def luces(set_,p,g=0,k=1.,r=1.,kc=None):
    "luz de cara y dos contraluces alrededor del personaje"
    K,R1,R2=(A['lb'],A['lr'],A['lt']) if set_=='calle' else (A['s1'],A['s2'],A['s3']);f=Matrix.Rotation(g,3,'Z');q=V(p);m=q+V((0,0,1.6))
    lz(K,q+f@V((-1.25,-2.9,1.95 if set_!='calle' else 2.5)),m,(88 if set_!='calle' else 62)*k);lz(R1,q+f@V((1.7,1.5,2.4)),m,130*r);lz(R2,q+f@V((-1.7,1.5,2.0)),m,120*r)
    K.data.color=rgb(kc or 'ffe2c4')[:3]
VOC={'a':'A','á':'A','e':'E','é':'E','i':'E','í':'E','o':'O','ó':'O','u':'O','ú':'O','m':'m','b':'m','p':'m'}
def boca(quien,T_,quieta):
    ids={'beto':'ab','jefe':'j','chuy':'f'}
    for s in D['seg']:
        if (s['id'][0]=='a')==(quien=='beto') and (s['id'][0]=='j')==(quien=='jefe') and s['t']<=T_<=s['t']+s['d']+.05:
            x=T_-s['t'];b=None
            for c,a,e in s['ch']:
                if a-.02<=x<max(e,a+.05)+.03:b=VOC.get(c,'c' if c.isalpha() else b)
            if b:return b
    return quieta
def ojo(T_,ab,k=0):
    x=(T_+k*1.3)%2.9
    return 0 if x<.10 else ab
def car(quien,T_,ab=1,q='x',fija=None,**k):
    d=dict(ab=ojo(T_,ab,len(quien)),boca=fija or boca(quien,T_,q));d.update({a:round(b,1) if isinstance(b,float) else b for a,b in k.items()});return d
def ver(*n):
    for c in TODAS:COL[c].hide_render=c not in n
def cajita(z=1.02,y=-.52,pa=B,rot=(0,0,0),q='caja'):
    h=A[q];h.parent=pa.r;h.location=(0,y,z);h.rotation_euler=rot;h.scale=(1,1,1)
    return dict(R=(-.33,y+.02,z-.0),L=(.33,y+.02,z-.0))
def temblor(t,a):return a*sin(t*47),a*cos(t*39)
def brillos(c,t,r=1.,sube=.5):
    for i,o in enumerate(A['br']):
        a=i*2.4+t*(.6+i%3*.3);z=((i*.137+t*sube*(.6+i%4*.2))%1)*2.7;o.location=V(c)+V((cos(a)*r*(.7+i%5*.12),sin(a)*r*(.7+i%5*.12),z))
def brilloC(k):
    for m,e in C.brillo:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e*k
def llamitas(t):
    for i,f in enumerate(A['llamas']):f.scale=(1,1,1+.18*sin(t*13+i*2))
def fant(t,x=0,y=-2,z=.35,g=pi,**k):
    f=z+.07*sin(t*2.6);C.pon((x,y,f),g,**k)
    for i,c in enumerate(C.chan):c.rotation_euler=(.35+.12*sin(t*2.6+i),0,0)
    A['s4'].location=(x,y+.3*(-1 if g==0 else 1),f+.3);A['s4'].data.energy=60
def toma(n,t,u,T_):
    BG.inputs[1].default_value=.55;brilloC(1);A['luzv'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.001
    A['rend'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2;A['puerta'].rotation_euler.z=0;A['puerta2'].rotation_euler.z=1.75;A['sotano'].rotation_euler=(0,0,0);A['sotano'].location=(0,4.40,0)
    for h,s in A['hojas']:h.rotation_euler.z=0
    A['cpizza'].hide_render=True;A['moto'].parent=None;A['moto'].rotation_euler=(0,0,0);A['moto'].scale=(1,1,1);A['s4'].data.energy=0;A['faro'].data.energy=0;llamitas(T_)
    for z,a in A['pizza']:z.location=(0,0,.03);visible(z,True)
    for o in('cel','llave','billete','tajada'):A[o].parent=None;A[o].scale=(1,1,1);A[o].rotation_euler=(0,0,0)
    w=.02*sin(T_*2.2);hx=.05*sin(T_*3.1)
    if n in('inicio','sinqueso','voy'):
        if n=='voy':
            ver('pizzeria','beto','caja');B.pon((0,-.9,0),.12,(.10+.05*sin(t*2),.05,hx),cad=w,cara=car('beto',T_,.8,'triste',br=-.6,gx=-.5 if t<1.6 else .1),**cajita());cam((.35,-4.1,1.75),(0,-.9,1.62),47)
        else:
            ver('pizzeria','beto','cel');q=n=='inicio'
            B.pon((0,-.9,0),-.1,((.10 if q and t<1.0 else -.02)+.03*sin(t*7),.05*sin(t*2.3),hx),R=(-.30,-.46,1.17+w),mR='puno',L=(.42,-.36,1.02+.09*sin(t*6)) if q else (.38,-.42,1.28+.05*sin(t*7)),cad=w,cara=car('beto',T_,1.25 if q else .8,'x',br=-.3 if q else .5,bh=1. if q else .2,gx=-.6 if t<.9 and q else .1,gy=.6 if t<.9 and q else 0))
            h=A['cel'];h.parent=B.r;h.location=(-.28,-.53,1.36+w);h.rotation_euler=(-.15,0,pi+.25);h.scale=(.55,)*3
            cam((-.25,-4.0,1.75),(0,-.9,1.66),48)
    elif n=='cel':
        ver('pizzeria','cel');h=A['cel'];k=1-sv(0,.25,t);h.location=(0,-2.2,1.6-k*.7);h.rotation_euler=(-.05,.06+.03*sin(t*3)+k*.6,.16*cos(t*1.8));cam((0,-3.85,1.6),(0,-2.2,1.6),50)
    elif n=='jefe':
        ver('pizzeria','jefe');J.pon((0,.05,0),0,(.05+.06*sin(t*8),.04*sin(t*3),.0),inc=.10,R=(-.52,-.30,1.38+.13*abs(sin(t*6))),mR='puno',L=(.22,-.62,1.22+.05*sin(t*9)),mL='punta',cara=car('jefe',T_,.75,'x',br=1.2));cam((.15,-3.5,1.55),(0,0,1.78),44)
    elif n in('casa','nadie'):
        ver('calle');luces('calle',(0,0,0),k=0,r=0)
        for h,s in A['hojas']:h.rotation_euler.z=0
        if n=='casa':cam((-1.6,-15.5,1.1),(0,2,4.1),33,-.03)
        else:cam((1.9,-3.6,.9),(0.2,4,4.4),32,.05)
    elif n=='moto':
        ver('calle','beto','moto','caja');x=-20+t*7.5;y=-9.6;m=A['moto'];m.location=(x,y,.02*sin(t*21));m.rotation_euler=(0,.02*sin(t*3),pi/2)
        for z in A['ruedas']:z.rotation_euler=(t*-17,pi/2,0)
        A['faro'].data.energy=160;A['caja'].scale=(.001,)*3
        B.pon((x-.42,y,.17+.02*sin(t*21)),pi/2,(.0,.05*sin(t*2),.25+hx),R=(-.33,-.78,1.06),L=(.33,-.78,1.06),mR='puno',mL='puno',inc=.12,pie={'R':(-.17,-.42,.19),'L':(.17,-.42,.19)},cad=-.13,cara=car('beto',T_,.9,'sonrie',br=.2,gx=.3));luces('calle',(x,y,0),pi/2+.35,1.0,1.2);cam((x+4.9,y-1.7,1.15),(x,y,1.32),44,.03)
    elif n in('reja','normal'):
        ver('calle','beto','moto','caja');A['moto'].location=(1.35,-7.7,-.05);A['moto'].rotation_euler=(0,.1,.5)
        for h,s in A['hojas']:h.rotation_euler.z=-s*(1.75*sv(.2,2.0,t) if n=='reja' else 1.75)
        if n=='reja':
            B.pon((-.15,-6.3,0),pi,(-.12,.03*sin(t),0),cad=w,cara=car('beto',T_),**cajita());luces('calle',(-.15,-6.3,0),0,.5,.35);cam((-.9,-10.6,1.35),(.05,0,2.55),36)
        else:
            B.pon((-.1,-5.6,0),0,(0,.13*sv(.1,.4,t),0),cad=w,cara=car('beto',T_,.62,'chueca',br=.25,bh=.4),**cajita());luces('calle',(-.1,-5.6,0));cam((.1,-8.75,1.72),(-.1,-5.6,1.66),50)
    elif n in('timbre','timbre2'):
        ver('calle','beto','caja');f=6 if n=='timbre2' else 3.2;d=.05*abs(sin(t*f))
        B.pon((.62,3.18,.3),pi,(0,0,-.2),R=(-.28,-.47-d,1.15),mR='punta',L=(.36,-.4,1.0),cara=car('beto',T_));A['caja'].parent=B.r;A['caja'].location=(.42,-.42,1.0);luces('calle',(.6,3.1,0),.5,.55,.5);cam((2.35,2.75,1.75),(.80,3.55,1.45),42)
    elif n=='nada':
        ver('calle','beto','caja');B.pon((0,2.6,.3),pi,(.0,.06*sin(t*3),.35*sin(t*2.6)),cad=w,cara=car('beto',T_,1,'x',gx=sin(t*2.6)*.9,br=-.2),**cajita());luces('calle',(0,2.6,.3),pi);A['puerta'].rotation_euler.z=1.6;cam((0,5.75,2.0),(0,2.6,1.95),50)
    elif n=='luz':
        ver('calle','beto','caja');o=0 if t<.45 else (3.2 if (t>.95 or int(t*12)%2) else .3);A['luzv'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=max(o,.001)
        B.pon((-.75,.4,0),pi,(-.35*sv(.4,.9,t),0,0),cad=w,cara=car('beto',T_),**cajita());luces('calle',(-.2,.2,0),0,.5,.35);cam((.35,-3.3,.6),(-.05,4,3.7),33)
    elif n=='abre':
        ver('calle','beto','caja');A['puerta'].rotation_euler.z=1.6*sv(.15,2.1,t);B.pon((.48,1.9,.12),pi,(0,.05*sin(t*2),.12*sin(t*1.5)),cad=w,cara=car('beto',T_),**cajita());luces('calle',(0,1.9,0),0,.45,.35);cam((-.55,-1.7,1.9),(.02,3.9,1.72),40)
    elif n=='billete':
        ver('sala','billete','beto','caja');h=A['billete'];h.location=(.02,-2.2,.04);h.rotation_euler=(0,0,.3);h.scale=(1.6,)*3;p=sv(.7,1.3,t);B.pon((0,-3.5+.55*p,0),pi,(0,0,0),pie={'R':(-.17,-.1,.0),'L':(.17,-.2*p,.08*sin(pi*p))},cara=car('beto',T_),**cajita());luces('sala',(0,-3,0),pi,.9,.5);cam((.1,-.55,1.9),(.0,-2.45,.1),44)
    elif n in('miedo','renta'):
        ver('calle','beto','caja');a,b=temblor(t,.012 if n=='miedo' else 0);A['puerta'].rotation_euler.z=1.6;B.pon((a,2.6,.3),pi,(-.02 if n=='miedo' else .12,b*2,hx),cad=b,cara=car('beto',T_,1.3 if n=='miedo' else .7,'x',br=-1. if n=='miedo' else .9,bh=.7 if n=='miedo' else 0),**cajita());luces('calle',(0,2.6,.3),pi);cam((.1,5.8,2.0),(0,2.6,1.95),50)
    elif n=='entra':
        ver('sala','beto','caja');pi_,z=B.anda(t*6.5);B.pon((0,-3.9+t*1.15,0),pi,(0,.04*sin(t*6),.5*sin(t*2.2)),pie=pi_,cad=z,cara=car('beto',T_,1.2,'x',br=-.7,gx=sin(t*2.2)),**cajita(1.0+z));luces('sala',(0,-3+t*1.15,0),pi,1.1);cam((-.9,3.6,1.5),(0,-2,1.45),35)
    elif n in('detras','voltea'):
        ver('sala','beto','caja','chuy') if n=='detras' else ver('sala','beto','caja')
        if n=='detras':
            a,b=temblor(t,.006);B.pon((-.32+a,.3,0),pi,(0,0,0),cad=b,cara=car('beto',T_,1.25,'x',br=-.8,gx=-.9 if t>1.6 else 0.,bh=.5),**cajita());s=sv(1.2,3.2,t);fant(t,.85,-2.3,-1.9+2.5*s,cara=car('chuy',T_,.8,'x'),R=(-.42,-.3,1.0));luces('sala',(-.28,.3,0),pi,.9)
        else:
            p=sv(.35,1.5,t);B.pon((0,.3,0),pi-2.2*sv(.9,1.9,t),(0,0,-.75*p*(1-sv(1.2,1.9,t))),cara=car('beto',T_,1.3,'x',br=-.9,gx=-.9*p,bh=.6),**cajita());luces('sala',(0,.3,0),pi,.9);A['s4'].location=(.4,-1.6,1.6);A['s4'].data.energy=110
        cam((.1,4.2,1.72),(-.12 if n=='detras' else 0,.3,1.62),46)
    elif n in('voz','bigote','pedi','entendiste','nose','despide','tuya','nunca','llora','come'):
        L=['sala','chuy'];y=-1.6;ca=dict(k=.75,r=.9)
        if n=='voz':fant(t,0,y,.3,cab=(.12,.0,.1*sin(t*2)),R=(-.45,-.35,1.15),cara=car('chuy',T_,.65,'x',br=.5));ca=dict(k=.25,r=1.);A['s4'].data.energy=120
        if n=='bigote':fant(t,0,y,.35,cab=(0,.06*sin(t*3),0),R=(-.5,-.3,.95+.05*sin(t*3)),L=(.5,-.3,.95-.05*sin(t*3)),cara=car('chuy',T_,1.,'x',br=-.2,gx=.3*sin(t*3)))
        if n=='pedi':fant(t,0,y,.35,cab=(.06,.08*sin(t*1.7),0),R=(-.14,-.36,1.12),L=(.14,-.36,1.05),cara=car('chuy',T_,.8,'triste',br=-1.))
        if n=='entendiste':fant(t,0,y,.33,cab=(.05,.22*sv(0,.4,t),0),inc=.12,R=(-.5,-.4,1.2),L=(.5,-.4,1.2),cara=car('chuy',T_,1.15,'x',bh=.8,br=.1))
        if n=='nose':a,b=temblor(t,.012);fant(t,a,y,.4,cab=(.12,b,0),inc=.18,R=(-.5,-.35,1.3),mR='punta',L=(.52,-.2,.95),mL='puno',cara=car('chuy',T_,.8,'x',br=1.3))
        if n=='come':
            L+=['tajada'];m=sv(.7,1.1,t);h=A['tajada'];h.parent=C.r;h.location=(-.05,-.70,1.38+.12*m);h.rotation_euler=(-.9,0,0);h.scale=(1-.45*sv(1.15,1.2,t),)*3
            fant(t,0,y,.33,cab=(.04,0,0),R=(-.17,-.58,1.24+.12*m),mR='puno',L=(.4,-.35,1.0),cara=car('chuy',T_,1 if t<1.15 else .0,fija='feliz' if t<.75 else 'S' if t<1.15 else ('c','m')[int(t*6)%2],bh=.6))
        if n=='llora':fant(t,0,y,.35,cab=(-.08,.10*sin(t*6),0),R=(-.2,-.42,1.12),L=(.2,-.42,1.12),cara=car('chuy',T_,.75,fija='feliz',br=-.9,lag=round(t*4%1,1)+.1));brilloC(1.3)
        if n in('despide','tuya','nunca'):
            L+=['brillitos'];brillos((0,y,.1),T_,.95);brilloC(1.6);A['s4'].data.energy=130
            if n!='nunca':L+=['llave'];h=A['llave'];h.parent=C.r;h.location=(.0,-.72,1.32);h.rotation_euler=(0,0,t*2.2)
            fant(t,0,y,.38,cab=(.04 if n!='nunca' else .14,.05*sin(t*2),0),inc=.12 if n=='nunca' else 0,R=(-.0,-.66,1.10) if n!='nunca' else (-.3,-.55,1.35),mR='puno' if n!='nunca' else 'punta',cara=car('chuy',T_,.9 if n!='nunca' else .75,'sonrie',br=-.4 if n!='nunca' else 1.))
        ver(*L);C_=(0,y,.35);kk=A['s4'].data.energy;luces('sala',C_,pi,kc='cfe4ff',**ca);A['s4'].data.energy=kk
        if n=='bigote':
            q=sv(.9,2.1,t);cam((.2,2.0-.2*q,2.1-1.1*q),(0,y,2.05-1.55*q),48)
        elif n in('voz','nunca'):cam((.0,1.05,1.9),(0,y,2.12),45)
        elif n in('come','despide','tuya'):cam((.25,1.95,1.95),(0,y,1.98),46)
        else:cam((-.1,1.45,2.0),(0,y,2.06),46)
    elif n in('flota','pedi2','brilla'):
        q='abierta' if n=='brilla' else 'caja';ver('sala','beto',q,'chuy',*(['brillitos'] if n=='brilla' else []));k=dict(R=(-.45,-.45,1.35),L=(.45,-.45,1.35)) if n!='pedi2' else dict(R=(-.1,-.62,1.05),mR='punta',L=(.45,-.2,.9))
        B.pon((-.78,.6,0),-.25,(-.12,0,-.12),cad=w,cara=car('beto',T_),**cajita(q=q));e=sv(0,1.2,t)*.4 if n=='brilla' else 0
        fant(t,.62,-1.3,.6+e,cab=(.05,.06*sin(t*3),0),cara=car('chuy',T_,.9,'x' if n!='brilla' else 'feliz',br=-.5 if n=='pedi2' else 0),**k);luces('sala',(.2,-.6,.4),pi,1.,1.,kc='cfe4ff')
        if n=='brilla':brilloC(1+3.0*sv(0,1.3,t));brillos((.62,-1.3,.3),T_,1.0,.9)
        A['s4'].data.energy=130+(500*sv(0,1.3,t) if n=='brilla' else 0);cam((-.25,4.15,1.85),(0,-.8,1.62),36)
    elif n in('grito1','pizzano','nosabo','oye','quehago','ustedes'):
        L=['sala','beto'];a=b=0;y=-.3;kw={}
        if n=='grito1':a,b=temblor(t,.03);kw=dict(cab=(-.12,b,0),cara=car('beto',T_,1.45,fija='S',br=-1.,bh=1.2),**cajita(1.05+b));L+=['caja']
        if n=='pizzano':kw=dict(cab=(.12*sv(.1,.35,t)*(1-sv(.9,1.1,t)),0,0),cara=car('beto',T_,.7,'x',gy=.8 if .1<t<1.0 else 0,br=.1),**cajita(q='abierta'));L+=['abierta']
        if n=='nosabo':kw=dict(cab=(0,.16*sin(t*1.6),0),R=(-.55,-.42,1.22+.05*sv(.6,.9,t)),L=(.55,-.42,1.22+.05*sv(.6,.9,t)),cara=car('beto',T_,1.1,'chueca',br=-.6,gx=.7*sin(t*3),bh=.5),cad=.03*sv(.6,.9,t))
        if n=='oye':kw=dict(cab=(0,.08,.6*sv(1.1,1.5,t)),L=(.18,-.5,1.2),mL='puno',cara=car('beto',T_,1.2,'x',br=-.7,gx=.9*sv(.6,.9,t)));L+=['llave'];h=A['llave'];h.parent=B.r;h.location=(.18,-.56,1.42)
        if n=='quehago':a,b=temblor(t,.008);kw=dict(cab=(b,.08*sin(t*7),.2*sin(t*5)),R=(-.52,-.12,1.62),L=(.52,-.12,1.62),cara=car('beto',T_,1.35,'x',br=-1.,bh=.8,gx=.6*sin(t*5)))
        if n=='ustedes':kw=dict(cab=(.03*sin(t*7),.07*sin(t*3),0),R=(-.34,-.62,1.42+.04*sin(t*8)),mR='punta',L=(.5,-.3,1.0),cara=car('beto',T_,1.05,'chueca',br=.3,bh=.4))
        ver(*L);B.pon((a,y,0),0,**{'cad':w,**kw});luces('sala',(0,y,0),0)
        if n=='ustedes':cam((.0,-3.95,1.75),(0,y,1.55),42)
        else:cam((.15,-3.35,1.75),(0,y,1.68),47)
    elif n=='grito2':
        ver('sala','chuy');a,b=temblor(t,.03);fant(t,a,-1.6,.4,cab=(-.1,b,0),R=(-.55,-.2,1.75),L=(.55,-.2,1.75),cara=car('chuy',T_,1.45,fija='S',br=-1.,bh=1.2));luces('sala',(0,-1.6,.4),pi,.8,kc='cfe4ff');A['s4'].data.energy=140;cam((0,1.45,1.95),(0,-1.6,2.05),45)
    elif n in('grito3','abrecaja'):
        ver('sala','abierta','beto') if n=='abrecaja' else ver('sala','abierta','beto');h=dict(cajita(1.0,-.55,q='abierta'));g=n=='grito3';a,b=temblor(t,.012 if g else 0)
        B.pon((0,-.3,0),0,(.25,0,0),cara=car('beto',T_,1.3 if g else 1.,br=-.8,gy=.8),**h);A['abierta'].location.x+=a;A['abierta'].location.z+=b;A['abierta'].rotation_euler=(0,0,pi if not g else pi);A['cpizza'].hide_render=not g;A['cpizza'].rotation_euler=(-pi/2,0,0)
        if not g:A['abierta'].rotation_euler=(0,0,0)
        A['abierta'].rotation_euler.z=0
        luces('sala',(0,-.8,0),0,.9,.6);cam((0,-2.05,2.30),(0,-.80,1.03),45)
    elif n=='llave':
        ver('sala','llave','beto');k=sv(0,.35,t);h=A['llave'];B.pon((0,.2,0),0,(.15,0,0),R=(-.02,-.62,1.12),L=(.16,-.5,1.02),cara=car('beto',T_,1.2));h.parent=B.r;h.location=(-.02,-.70,1.28+(1-k)*.4);h.scale=(.95,)*3;h.rotation_euler=(0,0,t*2.4);brillos((0,-.5,.5),T_,.42,.4);luces('sala',(0,-.4,0),0,1.0,1.);cam((0,-2.2,1.7),(0,-.4,1.30),46)
    elif n in('tocan','sotano','puerta'):
        ver('sala',*[]);T0=fin('a13');g=0
        for x in([W('a13','toca'),W('a13','toca')+.3,W('a13','toca')+.6] if n=='tocan' else [T0+.08,T0+.34,T0+.6]):
            if 0<=T_-x<.22:g=math.exp(-(T_-x)*14)
        A['sotano'].location=(.012*g*sin(t*90),4.40-.05*g,.0);A['sotano'].rotation_euler=(.0,.012*g,-.02*g);A['rend'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=5+16*g
        luces('sala',(0,3.2,0),0,.35,.0);A['s2'].data.energy=0;lz(A['s3'],(0,3.6,.35),(0,4.4,.3),25+60*g);A['s3'].data.color=rgb('ff3b2a')[:3]
        if n=='puerta':cam((.15,-.6,1.45),(0.02,4.4,1.25),42)
        elif n=='tocan':cam((-.5,-1.2,1.0),(0,4.4,1.32),38,.04)
        else:cam((.2,1.5,1.0),(0.05,4.4,1.25),42,-.04)
    elif n=='motofin':
        ver('calle','moto');A['moto'].location=(.2,-8.0,-.05);A['moto'].rotation_euler=(0,.09,-.65);A['faro'].data.energy=60
        for h,s in A['hojas']:h.rotation_euler.z=-s*1.75
        luces('calle',(.2,-7.4,-.7),0,.9,1);cam((-.7,-12.2,1.05),(.2,-7.4,1.15),45)
    if n not in('tocan','sotano','puerta'):A['s3'].data.color=rgb('ff7a3a')[:3]
for m in list(MAT.values())+[x.data.materials[0] for x in bpy.data.objects if x.name.startswith('cara')]:
    if m in(B.piel,J.piel) or m.name.startswith('cara'):
        b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.55;b.inputs['Specular IOR Level'].default_value=.18
E_=SC.eevee;SC.render.engine='BLENDER_EEVEE';SC.view_settings.view_transform='AgX';SC.view_settings.look='AgX - Medium High Contrast';SC.view_settings.exposure=.45
SC.render.use_persistent_data=True;SC.render.image_settings.file_format='JPEG';SC.render.image_settings.quality=95
def cuadro(T_,f,w=1080,h=1920,m=3):
    i=max(k for k,x in enumerate(T) if x[0]<=T_+1e-6);n=T[i][1];d=FIN[i]-T[i][0];t=T_-T[i][0];toma(n,t,t/d,T_)
    SC.render.resolution_x=w;SC.render.resolution_y=h;E_.taa_render_samples=m;SC.render.filepath=f+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(f+'.tmp.jpg',f);return n
