# El robo sin armas: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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


aRo=at('y');aEl=at('ellos');aUna=at('una',nr(1));aJ=tI('jefe');aPo=tI('poli');aJ2=tI('jefe',1);aMi=at('mientras');aAb=at('abajo');aS=tI('socio');aSi=at('silencio');aLa=at('la',aSi);aEt=at('entra',aLa);aP2=tI('poli',1);aNo=at('no',aP2);aNt=at('y',nr(5));aSin=at('sin',aNt);aPor=at('por',nr(6));aBo=at('y',aPor);aLe=at('la',nr(7)+.5);aE=tI('esposa');aCy=at('cayó',nr(8));aYd=at('y',nr(8)+.5);aEs=at('esfumó')
base(0,aJ2);base(aMi,aSi);base(aP2,aE);base(nr(8),D-.2)
ritmo(0,aRo-.1,.145,.55);ritmo(aRo,aEl,.12);corazon(aEl,nr(1),.6);ritmo(nr(1),aJ-.25,.14);ritmo(aJ,nr(2),.115);ritmo(nr(2),aJ2-.3,.125)
cancion(aJ2,aMi-.3);corazon(aMi,aAb-.2,.5);ritmo(aAb,aS,.135);ritmo(aS,nr(4)-.2,.125,.6,3);corazon(nr(4),aEt-.25,.7);corazon(aP2,aNo,.4);ritmo(aNo,nr(5),.12);corazon(nr(5),nr(6),.62)
corazon(nr(6),aPor-.25,.45);ritmo(aPor,nr(7),.128,.6,3);corazon(nr(7),aE,.6);ritmo(aE,aCy,.13);corazon(aCy,D-1.9,.8)
tenso(aRo,aEl,68);tenso(nr(2),aJ2-.3,66);tenso(aMi,aAb,65,.14);tenso(nr(4),aEt-.2,69,.14);tenso(nr(5),aSin,65);tenso(nr(7),aLe-.3,67);tenso(aYd,aEs-.3,69)
sir=lambda d:(sirena(d) if callable(sirena) else sirena[:int(d*SR)])
H(.02,.45);H(at('pistolas'),.4);put(fx,tono(hz(84),.5,8),at('juguete'),.16);put(fx,tono(hz(79),.6,8),at('juguete')+.12,.16)
put(fx,sir(aEl-aRo),aRo,.045);H(aRo,.5);H(aEl,.45);H(aUna,.5);suena(aUna+.1,aJ-.2,.21,paso,.12);H(at('veintitrés'),.45)
H(aJ,.65);H(at('esto',aJ),.45);put(fx,sir(aJ2-nr(2)-.3),nr(2),.05);H(at('rodea',nr(2)),.4);H(aPo,.5);H(at('salgan'),.45)
put(fx,tono(hz(88),.5,7),at('mándenos'),.13);H(nr(3),.3);subir(aAb,.6,.13);H(aAb,.65);suena(aAb+.1,aS,.24,metal,.12);suena(aAb,aS,.12,tic,.4)
fiesta(aS);H(aS,.45)
for i in range(9): put(fx,moneda,aS+i*.17,.07)
suena(nr(4)+.05,aLa,.5,tic,.7);H(aEt,.6);put(fx,piedra(),aEt,.5);H(aP2,.45);H(aNo,.65)
for z,q in((.3,.35),(.6,.3),(.95,.35)): put(fx,metal(),nr(5)+z,q*.6)
H(at('juguete',nr(5)),.4);put(fx,ruido(.4,1500,8000)*np.exp(-T(.4)*9),aNt,.16);H(aSin,.5)
H(aPor,.65);put(fx,piedra(),aPor,.6);put(fx,piedra(),aPor+.2,.4)
w=agua(nr(7)-aBo);put(fx,w,aBo,.12);H(at('bote'),.45);fiesta(at('bote'),(72,76,79,84))
H(aLe,.6);H(aE,.5);H(at('voy',aE),.55);put(fx,metal(),aCy+.12,.55);H(aCy+.12,.6)
H(aEs,.6);put(fx,sello,aEs,.45);put(fx,sir(1.6),nr(9),.025);H(at('tú'),.4);H(at('sígueme'),.3)
calla((aAb-.25,aAb-.02),(aEt-.28,aEt-.02),(aNo-.2,aNo-.02),(aPor-.27,aPor-.02),(aEs-.3,aEs-.02))
