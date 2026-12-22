# cap1.py : planos del capitulo 1. Cada plano: t0,t1,decorado,luz,camara(pos,mira,alto visible),zoom(t),personajes
import json,os
T=json.load(open(os.environ['OBRA']+'/tiempos.json'));F=T['frases'];I=lambda i:F[i]['ini'];E=lambda i:F[i]['fin'];DUR=T['dur']
def pal(i,w):
    s=''.join(l[0] for l in F[i]['letras']).lower();return F[i]['letras'][s.index(w)][1]
def lento(a,b):return lambda k:a+(b-a)*k
def golpes(ts,t0,t1,zs):
    # zoom de telenovela: golpes secos
    def f(k):
        t=t0+(t1-t0)*k;z=zs[0]
        for a,q in zip(ts,zs[1:]):
            u=max(0,min(1,(t-a)/.16));u=1-(1-u)**3;z+=(q-z)*u
        return z
    return f
amor=dict(so=1,lid=.22,ceja=.4,cang=-.12);susto=dict(ab=.55,an=.75,so=-.3,lid=-.08,ceja=1.3,cang=-.15);furia=dict(so=-.8,cang=.5,linc=.3,lid=.25,lidb=.3,ceja=-.4);triste=dict(so=-.9,cang=-.45,ceja=.6,lid=.22,lidb=.35,lagr=1);galan=dict(so=.8,lid=.42,ceja=.4,cang=.1);malo=dict(so=.35,lid=.4,cang=.35,linc=.22,lidb=.3)
def m(*d,**k):
    r={}
    for x in d:r.update(x)
    r.update(k);return r
def P(q,x,y,z,*keys):return dict(q=q,pos=(x,y,z),keys=keys)
rez=dict(mL=(-.36,-.98,.68),mR=(.36,-.98,.68))
g1,g2=I(4)-.55,E(4)+.12
fr=pal(6,'refrigerador')-.35;pu=[]
A=[]
def plano(t1,dec,luz,cam,zoom,pers,**k):
    if cam[2]<4:cam=(cam[0],cam[1],cam[2]*1.13)
    t0=A[-1]['t1'] if A else 0;t1=min(t1,DUR);A.append(dict(t0=t0,t1=t1,dec=dec,luz=luz,cam=cam,zoom=zoom if callable(zoom) else lento(*zoom),pers=pers,**k))
GEN=((0,-9.5,2.5),(0,.4,2.0),6.7)
def general(ps,t1,z=(1,1.1),**k):plano(t1,'boda','boda',GEN,z,ps,sombra=.035,**k)
bodaP=lambda:[P('coco',0,1.55,.62,(0,m(so=.6,**rez))),P('fresa',-1.02,.3,0,(0,m(amor,giro=.55,gx=.5,mR=(.8,-.85,1.1),mL=(-.7,-.6,.95)))),P('platano',1.02,.3,0,(0,m(amor,giro=-.5,gx=-.5,mL=(-.95,-.45,1.15),mR=(.75,-.6,.95))))]
general(bodaP(),3.0)
plano(pal(0,'traici')-.55,'boda','boda',((-2.2,-7,2.1),(.35,.3,1.75),3.7),(1,1.08),[P('platano',.95,.3,0,(0,m(amor,giro=-.6,gx=-.4,mL=(-.8,-.6,1.2)))),P('fresa',-.45,.3,0,(0,m(amor,giro=.35,gx=.6,mR=(.8,-.85,1.1))))])
plano(I(1)-.1,'puerta','misterio',((1.2,-7,1.9),(0,0,1.65),3.3),(1,1.14),[P('mango',0,0,0,(0,m(galan,gx=.1,mR=(.55,-.9,1.05),mL=(-.7,-.7,.9))),(5.3,m(malo,so=.9,gx=-.6,ceja=.8,mR=(.74,-.92,1.3),rR=(.4,-.5,0))))])
plano(I(2)-.12,'boda','boda',((0,-6.8,1.9),(0,0,1.45),3.2),(1,1.07),[P('coco',0,0,0,(0,m(so=.4,gx=-.6,**rez)),(pal(1,'plátano')-.1,m(so=.4,gx=.6,mL=(-1,-.7,1.3),mR=(1,-.7,1.3))))])
d=pal(2,'desde')
plano(I(3)-.12,'boda','boda',((1.6,-6.6,2.0),(0,0,1.6),3.2),(1,1.1),[P('fresa',0,0,0,(0,m(amor,gx=.5,giro=.2,mL=(-.4,-.85,1.0),mR=(.4,-.85,1.0))),(pal(2,'acepto')-.1,m(amor,so=1.1,gx=.4,giro=.2,ceja=.9,mL=(-.95,-.6,1.6),mR=(.95,-.6,1.6))),(d,m(amor,lid=.5,giro=.25,gx=.5,incl=.09,mL=(-.3,-.95,1.05),mR=(.3,-.95,1.05))))])
plano(pal(3,'... o que')if 0 else pal(3,'hable')-.1,'boda','boda',((-1.3,-6.8,1.9),(0,0,1.45),3.3),(1,1.06),[P('coco',0,0,0,(0,m(so=.1,gx=.3,mL=(-1,-.6,1.1),mR=(1,-.6,1.1))))])
plano(g1+.02,'boda','boda',((-.3,-6.3,1.8),(0,0,1.45),2.75),(1,1.16),[P('coco',0,0,0,(0,m(malo,so=0,mL=(-.6,-.9,.75),mR=(.95,-.75,1.5),rR=(.1,-.1,0))),(E(3)-.1,m(so=.2,gx=-.8,ceja=.8,mL=(-.6,-.9,.75),mR=(.6,-.95,.75))),(E(3)+.18,m(so=.2,gx=.8,ceja=.8,mL=(-.6,-.9,.75),mR=(.6,-.95,.75))))])
plano(E(4)+.2,'puerta','puerta',((0,-9.5,2.2),(0,0,2.0),5.4),golpes([I(4)-.02,I(4)+.55],g1,E(4)+.2,[1,1.3,1.6]),[P('pina',0,0,0,(0,m(furia,mL=(-1.0,-.4,.9),mR=(1.0,-.4,.9),cab=.1)),(I(4)-.05,m(furia,so=-.6,mL=(-1.0,-.3,.85),mR=(.98,-.9,1.75),rR=(.5,.1,0))))],sombra=.035,entra=(1.9,.5))
plano(I(5)-.05,'boda','boda',GEN,(1.12,1.25),[P('coco',0,1.55,.62,(0,m(susto,mL=(-.8,-.6,1.5),mR=(.8,-.6,1.5)))),P('fresa',-1.02,.3,0,(0,m(susto,giro=.1,mL=(-.75,-.75,1.25),mR=(.75,-.75,1.25)))),P('platano',1.02,.3,0,(0,m(susto,giro=-.1,mL=(-.9,-.6,1.6),mR=(.9,-.6,1.6))))],sombra=.035)
plano(I(6)-.08,'boda','boda',((-1,-7,2.2),(0,0,1.9),3.3),(1,1.1),[P('platano',0,0,0,(0,m(susto,mL=(-.8,-.8,1.5),mR=(.8,-.8,1.5))),(pal(5,'qué')-.1,m(susto,cang=-.3,incl=-.07,mL=(-1.0,-.6,1.35),mR=(1.0,-.6,1.35))))])
plano(fr,'puerta','puerta',((1.1,-6.8,2.0),(0,0,1.8),3.4),(1,1.12),[P('pina',0,0,0,(0,m(furia,gx=-.2,giro=.1,mL=(-.9,-.5,.9),mR=(1.0,-.95,1.35),rR=(1.25,0,0))),(pal(6,'la vi')-.1,m(malo,so=-.3,giro=-.05,mL=(-.75,-.8,1.1),mR=(.75,-.8,1.75))))])
plano(I(7)-.25,'refri','refri',((0,-8.5,2.0),(0,0,1.85),5.7),(1,1.16),[P('fresa',-.88,0,0,(0,m(amor,giro=.4,gx=.7,mR=(.95,-.6,1.2),mL=(-.7,-.7,1.0)))),P('mango',.92,0,0,(0,m(galan,giro=-.45,gx=-.6,mL=(-.8,-.7,1.35),mR=(.8,-.6,1.0))),(pal(6,'mango'),m(galan,so=1,gx=.3,ceja=1,giro=-.15,lid=.3,mL=(-.8,-.7,1.35),mR=(.9,-.8,1.35))))],sombra=.005,recuerdo=1)
plano(I(8)-.12,'boda','boda',((1.2,-6.6,2.0),(0,0,1.6),3.1),(1,1.12),[P('fresa',0,0,0,(0,m(triste,ab=.2,gx=.3,giro=.15,mL=(-.72,-.8,1.2),mR=(.72,-.8,1.2))),(pal(7,'yo')-.1,m(triste,giro=-.05,cab=-.05,mL=(-.95,-.6,1.35),mR=(.95,-.6,1.35))))])
plano(I(9)-.18,'boda','boda',((-1.2,-6.8,2.2),(0,0,1.9),3.2),(1,1.1),[P('platano',0,0,0,(0,m(triste,lagr=0,gx=-.3,mL=(-.8,-.6,.9),mR=(.3,-.95,1.15))),(pal(8,'¿mi')-.1,m(triste,gx=.4,incl=.09,mL=(-.8,-.6,.9),mR=(.22,-.98,1.2))))])
az=pal(9,'le sube')
plano(I(10)-.2,'puerta','misterio',((.9,-6.8,1.9),(0,0,1.65),3.3),(1,1.15),[P('mango',0,0,0,(0,m(galan,so=.1,cang=-.25,gx=-.3,mL=(-.3,-.98,.8),mR=(.8,-.6,.9))),(pal(9,'es que')-.1,m(galan,giro=.12,mL=(-.95,-.6,1.2),mR=(.95,-.6,1.2))),(az-.1,m(galan,ceja=1,incl=-.08,giro=-.05,mL=(-.8,-.6,.9),mR=(1.0,-.75,1.6),rR=(.2,-.2,0))))])
plano(I(11)-.15,'boda','boda',((0,-6.8,2.2),(0,0,1.85),3.5),(1,1.1),[P('platano',0,0,0,(0,m(triste,cab=-.12,ceja=1,mL=(-.75,-.5,2.05),mR=(.95,-.5,2.05))),(pal(10,'se me')-.1,m(triste,incl=.17,mL=(-1.0,-.5,1.5),mR=(1.0,-.5,1.2))),(pal(10,'vida')-.2,m(triste,incl=-.2,mL=(-1.0,-.5,1.2),mR=(1.0,-.5,1.5))))])
tu=pal(11,'tú')
plano(E(11)+.12,'puerta','misterio',((-.9,-6.6,1.9),(0,0,1.7),3.2),lambda k:1+.3*k*k,[P('pina',0,0,0,(0,m(malo,so=-.2,gx=.3,giro=-.12,mL=(-.8,-.7,1.0),mR=(.8,-.7,1.0))),(pal(11,'plátano')-.1,m(malo,giro=0,lid=.3,mL=(-.8,-.7,1.0),mR=(.98,-.9,1.35),rR=(1.25,0,0))),(E(11)-.05,m(malo,so=.7,lid=.42,mL=(-.8,-.7,1.0),mR=(.8,-.7,1.0))))])
t0=E(11)+.12
plano(I(13)-.65,'boda','boda',((0,-6.8,2.2),(0,0,1.95),3.6),golpes([t0+.12,t0+.45,t0+.78,pal(12,'entonces')],t0,I(13)-.65,[1,1.2,1.42,1.7,1.12]),[P('platano',0,0,0,(0,m(susto,mL=(-.8,-.8,1.4),mR=(.8,-.8,1.4))),(I(12)-.1,m(susto,ab=0,an=1.1,lid=-.12,cab=.06,mL=(-.75,-.5,2.05),mR=(.95,-.5,2.05))),(pal(12,'entonces')-.1,m(triste,lagr=1,ceja=1.1,mL=(-1.0,-.6,1.4),mR=(1.0,-.6,1.4))))])
plano(E(13)+.3,'puerta','misterio',((.4,-7.2,1.7),(0,0,1.6),3.7),(1,1.22),[P('manzana',0,0,0,(0,m(so=0,lid=.95,cab=.28,ceja=-.3,mL=(-.4,-.95,.9),mR=(.4,-.95,.9))),(I(13)-.25,m(so=.1,lid=.28,cab=0,ceja=.3,mL=(-.4,-.95,.9),mR=(.4,-.95,.9))),(pal(13,'soy')-.1,m(so=.2,lid=.2,cang=-.25,ceja=.6,lagr=0,mL=(-.4,-.95,.9),mR=(.12,-1.1,.8))))],oscuro=1)
plano(pal(14,'desconocida')-.75,'boda','boda',GEN,(1.15,1.32),[P('coco',0,1.55,.62,(0,m(susto,mL=(-.8,-.6,1.5),mR=(.8,-.6,1.5)))),P('fresa',-1.02,.3,0,(0,m(susto,giro=.1,mL=(-.75,-.75,1.25),mR=(.75,-.75,1.25)))),P('platano',1.02,.3,0,(0,m(susto,giro=-.1,mL=(-.75,-.5,2.05),mR=(.95,-.5,2.05))))],sombra=.035)
plano(pal(14,'¿y qué')-.05,'puerta','misterio',((.4,-7.2,1.7),(0,0,1.65),3.0),(1,1.08),[P('manzana',0,0,0,(0,m(malo,lid=.35,mL=(-.4,-.95,.9),mR=(.4,-.95,.9))))],oscuro=1)
plano(pal(14,'¡s')-.05,'refri','refri',((0,-8.5,2.0),(0,0,1.85),5.4),(1,1.1),[P('fresa',-.88,0,0,(0,m(susto,giro=.1,mL=(-.75,-.75,1.25),mR=(.75,-.75,1.25)))),P('mango',.92,0,0,(0,m(susto,giro=-.1,mL=(-.8,-.8,1.5),mR=(.8,-.8,1.5))))],sombra=.005,recuerdo=1)
plano(DUR,'boda','boda',((0,-9.5,2.5),(0,.4,2.1),6.5),(1,1.07),[P('fresa',-1.02,.3,0,(0,m(amor,mL=(-.95,-.6,1.6),mR=(.6,-.8,1.1)))),P('platano',1.02,.3,0,(0,m(amor,so=.9,mL=(-.6,-.8,1.1),mR=(.95,-.6,1.9))))],sombra=.035,cierre=1)
PLANOS=A
