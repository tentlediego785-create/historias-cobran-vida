# base_ia.py : lo comun de los capitulos hechos con dibujos de IA. Cada capitulo: from base_ia import * y llamadas a p(...)
import json,os
T=json.load(open(os.environ['OBRA']+'/tiempos.json'));F=T['frases'];I=lambda i:F[i]['ini'];E=lambda i:F[i]['fin'];DUR=T['dur'];FPS=24
def pal(i,w):
    s=''.join(l[0] for l in F[i]['letras']).lower();return F[i]['letras'][s.index(w)][1]
PLANOS=[]
def p(t1,z,*capas,**k):t0=PLANOS[-1]['t1'] if PLANOS else 0;PLANOS.append(dict(t0=t0,t1=min(t1,DUR),z=z,capas=capas,**k))
TODO=(0,0,1080,1920);ARR=(0,0,1080,955);ABA=(0,965,1080,1920)
M=dict(doble=(400,712,1.36),licua=(395,690,1.38),limon=(395,650,1.6),cereza=(405,740,1.55),kiwi=(396,740,1.6),naranja=(400,690,1.45),aguacate=(410,740,1.5),eco=(400,712,1.36),fresa=(388,520,1.62),platano=(392,522,1.62),pina=(396,560,1.6),mango=(400,520,1.62),velo=(410,800,1.6),coco=(396,520,1.6),manzana=(390,530,1.62),novia=(400,712,1.36),boda=(400,712,1.36))
def c(n,z=None,m=None,**g):return (n,z or TODO,m or M[n],g)
amor=dict(tri=-.45,cej=.7);triste=dict(tri=.75,ang=.5,cej=.5,lag=1);furia=dict(ang=-.5,cej=-.5);susto=dict(cej=2.0,ang=.25,tri=.7,abr=.4);galan=dict(cej=.4,vai=1.3);malo=dict(ang=-.35,cej=-.2)
par=lambda a,b,ga,gb:(c(a,ARR,(M[a][0],M[a][1]-105,M[a][2]),**ga),c(b,ABA,(M[b][0],M[b][1]-105,M[b][2]),**gb))
