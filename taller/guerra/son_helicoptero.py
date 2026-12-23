# Fuga por el aire: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
mus=np.zeros(N)
def ruido(d,a,b):
    x=rg.normal(size=len(T(d)));return lp(x,b)-lp(x,a)
def golpeC(d=1.7):
    t=T(d);return (np.tanh(2.2*np.sin(2*np.pi*(38*t+5*(1-np.exp(-t*22)))))*np.exp(-t*2.6)+.35*ruido(d,40,900)*np.exp(-t*7))
def latido():
    t=T(.55);g=lambda a:np.where(t>a,np.sin(2*np.pi*(46*(t-a)+2*(1-np.exp(-(t-a)*30))))*np.exp(-np.maximum(0,t-a)*16),0);return g(0)+.7*g(.2)
def sube(d):
    t=T(d);f=180*2**(t/d*2.2);p=2*np.pi*np.cumsum(f)/SR;e=(t/d)**2.4;return (.35*np.sin(p)+.25*np.sin(p*1.007)+.7*ruido(d,500,5200))*e
def grave(f,d):
    t=T(d);x=sum(((f*c*t+q)%1)*2-1 for c,q in((.996,.1),(1,.4),(1.005,.8),(.5,.2)));return lp(x,380)*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4)
def trem(f,d):
    t=T(d);x=sum(((f*c*t+q)%1)*2-1 for c,q in((.997,.1),(1,.5),(1.004,.7)));return lp(x,1900)*(.55+.45*np.sin(2*np.pi*11*t))*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.12)
def tic(): return ruido(.05,1800,8000)*np.exp(-T(.05)*110)
def pulso(f,d=.17): t=T(d);return np.tanh(2.5*np.sin(2*np.pi*f*t))*np.exp(-t*15)
def motor(d):
    t=T(d);f=80+95*np.minimum(1,t/1.0)+6*np.sin(t*9);p=2*np.pi*np.cumsum(f)/SR;return lp(sum(np.sin(p*k)/k**.8 for k in range(1,7)),1500)*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.25)
def sirena(d):
    t=T(d);f=700+230*np.sign(np.sin(2*np.pi*1.7*t));return lp(np.sin(2*np.pi*np.cumsum(f)/SR),2200)*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3)
def alarm(d):
    t=T(d);f=620+260*((t*1.2)%1);return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),1800)*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.15)
def heli(d):
    t=T(d);return lp(rg.normal(size=len(t)),700)*(np.maximum(0,np.sin(2*np.pi*13*t))**3)*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3)

def subir(fin,d,g=.2): put(fx,sube(d),fin-d,g)
import re as _re,json as _js
_Q=_js.loads(_re.search(r'QUIEN=(.*);',open('mapa.js').read()).group(1))
def tI(q,n=0): return [z for z in _Q if z[2]==q][n][0]
def nr(n): return tI('nar',n)
G_=golpeC()
def H(t,g=.45): put(fx,G_,t-.02,g)
def agua(d): t=T(d);return ruido(d,350,3200)*np.minimum(1,t/.05)*np.exp(-t*3.2/d)
def rasca(): d=.16;t=T(d);return ruido(d,1500,6500)*np.sin(np.pi*t/d)*(.6+.4*np.sign(np.sin(2*np.pi*70*t)))
def paso(): return ruido(.09,120,1100)*np.exp(-T(.09)*38)
def corazon(a,z,p):
    q=a
    while q<z: put(mus,latido(),q,1.05);q+=p
def ritmo(a,z,p,g=.6,tr=0):
    q=a;j=0
    while q<z:
        put(mus,pulso(hz([33,33,36,33,40,33,39,36][j%8]+tr)),q,g);put(mus,tic(),q,.28 if j%2 else .15)
        if j%4==0: put(mus,latido()[:int(.3*SR)],q,.9)
        q+=p;j+=1
def base(a,z,tr=0,g=.4):
    q=a;i=0
    while q<z-.1: put(mus,grave(hz((33,33,36,32)[i%4]+tr),min(3.1,z-q)),q,g);i+=1;q+=2.7
def tenso(a,z,n=65,g=.12):
    for f in(n,n+1): put(mus,trem(hz(f),z-a),a,g)
def metal(): d=1.1;t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((96,4),(233,6),(517,9),(1130,13)))*.35+ruido(d,80,1800)*np.exp(-t*20)
def piedra(): d=.5;return ruido(d,90,2600)*np.exp(-T(d)*11)
def fiesta(a,ns=(72,76,79,84,88)):
    for j,n in enumerate(ns): put(fx,tono(hz(n),1.0,3.6),a+j*.08,.12)
def suena(a,z,p,f,g):
    q=a
    while q<z: put(fx,f() if callable(f) else f,q,g);q+=p
def calla(*L):
    global mus
    s=np.ones(N)
    for a,z in L: s[int(a*SR):int(z*SR)]=.06
    mus*=np.convolve(s,np.ones(1200)/1200,'same')
def cancion(a,z):
    q=a;j=0
    while q<z:
        put(mus,tono(hz((60,64,67,72,69,67,64,62)[j%8]),.5,7),q,.13)
        if j%4==0: put(mus,tono(hz((48,41)[(j//4)%2]),.8,4),q,.2)
        q+=.21;j+=1


aEs=at('este');aD2v=at('dos',aEs);aTo=at('todo');aG=tI('guardia');aBa=at('baja');aP=tI('preso');aDo=at('dos',nr(3));aYs=at('y',aDo);aG2=tI('guardia',1);aAt=at('atrapan');aYl=at('y',nr(4));aD=tI('dire');aP2=tI('preso',1);aTf=at('toda');aPi=tI('piloto');aCu=at('cuánto');aCi=at('cinco');aD2=tI('dire',1);aEn=at('en',nr(8));aDm=at('dos',aEn);aAc=at('se',aDm);aPo=tI('poli')
base(0,nr(1)-.1);base(nr(2),nr(5));base(nr(6),aEn);base(aDm,D-.2)
ritmo(0,aD2v-.2,.13);ritmo(aD2v,nr(1)-.1,.125);cancion(nr(1),aG-.2);corazon(aG,nr(2)-.25,.4);ritmo(nr(2),aP,.115);ritmo(aP,nr(3),.112,.6,3);corazon(nr(3),aDo,.4);ritmo(aDo,aYs-.2,.145,.45);ritmo(aYs,aG2,.12,.6,3);ritmo(aG2,nr(4),.115);corazon(nr(4),aYl,.5);ritmo(aYl,aD-.2,.14,.5);corazon(aD,aP2,.6);corazon(aP2,nr(5)-.3,.9)
cancion(nr(5),nr(6)-.25);ritmo(nr(6),aPi,.125);ritmo(aPi,nr(7),.115);ritmo(nr(7),aCi-.25,.112);ritmo(aCi,aD2,.11,.6,3);ritmo(aD2,nr(8),.122);corazon(nr(8),aEn-.05,.4);cancion(aEn,aAc-.3);corazon(aAc,D-1.9,.8)
tenso(aG,nr(2)-.25,68,.14);tenso(nr(4),aYl,65);tenso(aD,aP2,64);tenso(aP2,nr(5)-.3,69,.13);tenso(nr(7),aCi-.25,68)
def hel(a,z,g=.5):
    if z-a>.7: put(fx,heli(z-a),a,g)
hel(.02,aEs,.45);hel(aD2v,nr(1),.35);hel(aG,nr(2),.2);hel(nr(2)+.02,nr(3)-.05,.5);hel(aYs,aG2+.6,.45);hel(nr(6),aPi,.35);hel(aPi,nr(7),.22);hel(nr(7),aD2,.45)
sir=lambda d:(sirena(d) if callable(sirena) else sirena[:int(d*SR)])
H(.02,.5);H(aEs,.4);H(aD2v,.65);H(nr(1),.3);suena(aTo,aG-.1,.45,paso,.14);H(aG,.4);H(nr(2),.7);H(aBa,.5);put(fx,alarm(aP-aBa),aBa,.04);H(aP,.55);H(at('arriba'),.5);H(aDo,.4);H(aYs,.6);H(aG2,.6)
put(fx,metal(),aAt,.55);H(aAt,.6);put(fx,sir(aD-aYl-.2),aYl,.035)
for i in range(6): put(fx,piedra(),aYl+i*.25,.2)
H(aD,.5);put(fx,metal(),aP2+.1,.12)
i=0;q=nr(5)+.1
while q<nr(6)-.3:
    put(fx,golpeC(.7),q,.2);put(fx,ruido(.5,2500,9000)*np.exp(-T(.5)*7),q+.06,.13);q+=.52
H(nr(6),.6);H(aPi,.55);H(at('techo'),.5);suena(at('techo')+.2,aCu,.12,paso,.18);suena(aCu,aCi-.25,.14,tic,.9);H(aCi,.7);fiesta(aCi)
H(aD2,.6);put(fx,alarm(nr(8)-aD2-.1),aD2,.05);H(at('otra',aD2),.55);H(aEn,.4);put(fx,agua(aDm-aEn),aEn,.07);H(aAc,.65);put(fx,sir(1.8),aPo,.03);put(fx,metal(),aPo,.3);H(aPo,.4);H(at('dónde',nr(9)),.35);H(at('sígueme'),.3)
calla((aD2v-.18,aD2v-.02),(nr(2)-.22,nr(2)-.02),(aYs-.18,aYs-.02),(nr(6)-.2,nr(6)-.02),(aCi-.24,aCi-.02),(aAc-.28,aAc-.02))
