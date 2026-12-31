# El globo de la libertad: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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
def vals(a,z,tr=0):
    q=a;j=0
    while q<z:
        b=((48,55),(45,52),(41,48),(43,50))[(j//3)%4]
        if j%3==0: put(mus,tono(hz(b[0]+tr),.8,4),q,.22)
        else:
            for n in(b[1]+5,b[1]+9): put(mus,tono(hz(n+tr),.3,10),q,.09)
        if j%2==0: put(mus,tono(hz((76,74,72,71,72,67,69,71)[(j//2)%8]+tr),.7,5),q,.09)
        q+=.24;j+=1

def viento(a,z,g=.1):
    d=z-a;t=T(d);put(fx,ruido(d,150,900)*(.6+.4*np.sin(2*np.pi*.35*t))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3),a,g)
def fuego(a,d,g=.12): put(fx,ruido(d,120,2200)*np.minimum(1,T(d)/.08)*np.minimum(1,(d-T(d))/.15),a,g)
aEn=at('en',at('mundo')-.1);aFa=at('esta');aIr=at('irse');aM=tI('mama');aP=tI('papa');aNv=at('nos',aP);aCo=at('cosen');aUn=at('pero',nr(3));aK=tI('nino');aNo=at('no',nr(4));aHu=at('huyeron');aJ=tI('jefe');aAh=at('ahora',nr(5));aM2=tI('mama',1);aP2=tI('papa',1);aMa=at('más',aP2);aPa=at('para',nr(6));aOc=at('ocho');aP3=tI('papa',2);aB=at('bajan');aK2=tI('nino',1);aSe=at('se',nr(9));aP4=tI('papa',3);aO=tI('poli');aM3=tI('mama',2)
base(0,aM);base(aP,aP2);base(nr(6),aO-.3)
corazon(0,aEn,.5);ritmo(aEn,nr(1)-.1,.135);ritmo(nr(1),aM-.1,.15,.5);corazon(aM,aNv-.2,.7);ritmo(aNv,nr(3)-.1,.14,.5);ritmo(nr(3),aUn,.13);ritmo(aUn,nr(4)-.2,.112,.6,3);corazon(nr(4),aNo-.1,.4);ritmo(aHu,aJ,.115);ritmo(aJ,aM2,.12,.6,3);corazon(aM2,aP2,.45);ritmo(aP2,nr(6),.135);ritmo(nr(6),nr(7)-.1,.15,.45);corazon(nr(7),aOc,.5);ritmo(aOc,aP3-.2,.14);ritmo(aP3,aB-.3,.12,.6,3);corazon(aB,nr(9),.7);corazon(nr(9),aO-.35,.5)
tenso(0,aEn,65);tenso(aM,aNv-.2,64);tenso(aUn,aK,69,.14);tenso(nr(4),aNo-.1,67);tenso(aM2,aP2,68);tenso(nr(7),aOc,65);tenso(aB,nr(9),64);tenso(nr(9),aO-.35,69,.14)
vals(aO+.1,D-1.6,0)
viento(0,aFa,.09);viento(nr(3),nr(4),.13);viento(aP3,aK2,.12);viento(nr(10),D-1,.07)
fuego(.1,1.2);fuego(at('despegan'),1.3,.14);fuego(aOc,1.0);fuego(aP3+.7,1.6,.15);fuego(at('vuelan')+.2,1.0,.1)
H(.02,.5);H(at('hecho'),.5);H(aFa,.4);H(aIr,.5);put(fx,metal(),at('prohibido'),.4);H(aNv,.45);fiesta(at('volando',aP),(72,76,79))
i=0;q=aCo-.3
while q<nr(3)-.2: put(fx,tic(),q,.5);q+=.07
H(aUn,.6);put(fx,agua(1.4),aUn+.2,.16);H(aK,.6);put(fx,tono(hz(60),1.3,1.2),aK+.2,.16);H(aNo,.7);put(fx,piedra(),aNo+.1,.8);suena(aHu,aJ-.05,.16,paso,.25);H(aJ,.6);H(nr(5),.35);put(fx,motor(aM2-aAh-.1),aAh,.1);H(aMa,.5)
for z in(at('tela',nr(6)),at('ciudades'),aPa): put(fx,rasca(),z,.25)
put(fx,tono(hz(52),2.0,1.2),nr(7)+.1,.25);put(fx,tono(hz(52),2.0,1.2),nr(7)+1.0,.25)
suena(aOc,aP3-.1,.21,paso,.18);H(aP3,.65);put(fx,rasca(),at('cuerdas'),.4);H(aB,.65);put(fx,piedra(),aK2-.35,.7);H(aSe,.5);put(fx,sir(1.6),aSe+.1,.035);put(fx,motor(1.2),aSe,.08)
H(aO,.4);fiesta(at('claro',aO));fiesta(aM3+.1,(72,76,79,84,88,91));H(aM3,.4)
for z in range(5): put(fx,golpeC(.7),aM3+.2+z*.45,.16)
H(at('habrías'),.35);H(at('sígueme'),.3)
calla((aNv-.2,aNv-.02),(aUn-.15,aUn-.02),(aNo-.12,aNo-.02),(aP3-.2,aP3-.02),(aB-.25,aB-.02),(aO-.33,aO-.02))
