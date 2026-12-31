# El museo vacío: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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

sir=lambda d:(sirena(d) if callable(sirena) else sirena[:int(d*SR)])

aEs=at('este');aYf=at('y',aEs);aDg=at('dos',nr(1));aL=tI('ladron');aG=tI('guardia');aL2=tI('ladron',1);aLe=at('les',nr(2));aL3=tI('ladron',2);aEt=at('esto');aG2=tI('guardia',1);aLo=at('los',nr(3));aS=tI('socio');aRe=at('es',aS);aOc=at('ochenta');aSi=at('sin',aOc);aL4=tI('ladron',3);aVa=at('valen');aD=tI('dire');aNo=at('no',nr(8));aAp=at('aparecieron');aNi=at('ni',aAp);aT=tI('dete');aEl=at('el',nr(9));aLm=at('los',at('paredes'));aVc=at('vacíos')
base(0,nr(1)-.1);base(aL,nr(4));base(aS,nr(7)-.1);base(aD,D-.2)
ritmo(0,aYf-.1,.14);corazon(aYf,nr(1)-.2,.5);cancion(nr(1),aL-.2);ritmo(aL,aG,.125);corazon(aG,aL2,.5);corazon(aL2,nr(2),.6);ritmo(nr(2),aLe-.2,.13);corazon(aLe,aEt-.2,.45);ritmo(aEt,nr(3),.115,.6,3);ritmo(nr(3),nr(4)-.1,.125);cancion(nr(4),aS-.15);ritmo(aS,nr(5),.125);ritmo(nr(5),aOc,.13);ritmo(aOc,aL4,.14,.5);ritmo(aL4,aVa,.125,.6,3);ritmo(aVa,nr(7)-.2,.12)
corazon(aD,nr(8),.4);ritmo(nr(8),aNi-.2,.13);corazon(aNi,aT,.7);ritmo(aT,nr(9),.14);corazon(nr(9),aVc-.3,.8);corazon(aVc,nr(11),1.0);ritmo(nr(11),D-1.8,.14,.45)
tenso(aYf,nr(1)-.2,65);tenso(aG,nr(2),67,.13);tenso(aLe,aEt-.2,69,.15);tenso(aD,nr(8),68);tenso(aNi,aT,64);tenso(nr(9),aVc-.3,66);tenso(aVc,nr(11),64)
H(.02,.5);put(fx,sir(1.4),.05,.03);H(aEs,.35);H(aYf,.6);H(aDg,.3);put(fx,sir(1.6),aL,.035);H(aL,.55)
for i in range(3): put(fx,piedra(),aL+.05+i*.16,.6);put(fx,piedra(),at('abra')-.32+i*.13,.5)
H(aL2,.35);H(aLe,.6);put(fx,metal(),aLe-.05,.4);H(aEt,.7);H(aG2,.65);H(nr(3),.5);put(fx,metal(),aLo+.25,.5);put(fx,metal(),at('sótano')+.1,.5)
suena(nr(4),aS-.3,.2,paso,.16);H(aS,.45)
for i in range(5): put(fx,rasca(),aS+.2+i*.3,.32)
H(aRe,.4);suena(nr(5)+.1,aSi,.25,tic,.8);H(aOc,.6);H(aSi,.35);H(aL4,.4);put(fx,motor(aVa-nr(6)),nr(6),.11);H(aVa,.6);fiesta(at('quinientos'))
for i in range(12): put(fx,moneda,aVa+i*.16,.06)
for i in range(4): put(fx,tono(hz((88,91,95,91)[i]),.4,8),nr(7)+i*.16,.07)
H(aD,.65);H(at('no',aD),.6);put(fx,sir(1.3),nr(8),.03);H(aNo,.5);H(aAp,.35);H(aNi,.6);H(aT,.45);fiesta(at('millones',aT));H(aEl,.45);H(aLm,.4);H(aVc,.7);H(at('dónde',nr(11)),.35);H(at('sígueme'),.3)
calla((aYf-.15,aYf-.02),(aLe-.2,aLe-.02),(aEt-.22,aEt-.02),(aD-.2,aD-.02),(aNi-.2,aNi-.02),(aVc-.28,aVc-.02))
