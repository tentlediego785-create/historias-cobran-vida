# El túnel al banco: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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

aRob=at('para');aEs=at('esta');aAb=at('abren');aPe=at('pero');aV=tI('vecina');aJ=tI('jefe');aUn=at('un',nr(2));aTr=at('tres',aUn);aT1=tI('topo');aAq=at('aquí',aT1);aJ2=tI('jefe',1);aRo=at('rómpelo');aRm=at('rompen');aPi=at('piso');aT2=tI('topo',1);aMa=at('más',nr(4));aB=tI('banco');aAm=at('a',nr(6));aYd=at('y',aAm);aNu=at('nunca')
base(0,aAb-.2);base(aPe,aT2);base(aT2,D-.2)
ritmo(0,aRob-.2,.14);ritmo(aEs,nr(1),.14);cancion(aAb,aPe-.3);cancion(aV,nr(2)-.35)
corazon(aPe,aV-.2,.6);ritmo(aUn,aT1-.1,.142);corazon(aT1,aJ2,.45);ritmo(aJ2,aRo-.25,.12);corazon(nr(3),aRm,.62);ritmo(aT2,nr(5)-.2,.13,.6,3);corazon(nr(5),aB-.2,.5);ritmo(aB,aAm,.122);ritmo(aAm,aYd,.14);corazon(aYd,D-1.9,.8)
tenso(aPe,aV-.2);tenso(aT1,aJ2,67);tenso(nr(3),aPi-.3,65);tenso(nr(5),aB-.3,69,.14);tenso(aYd,aNu-.3,65)
H(.02,.5);suena(.1,aRob-.3,.3,rasca,.12);H(at('ochenta'),.4);subir(aRob,.7,.14);H(aRob,.55);fiesta(at('banco'));H(aEs,.5);H(at('hizo'),.4)
H(aPe,.55);suena(aV,aJ,.45,paso,.08);put(fx,tono(hz(88),.6,6),aJ,.1)
subir(aUn,1.0,.14);H(aUn,.65);suena(aUn,aTr,.16,piedra,.13)
suena(aTr+.1,aT1-.1,.57,piedra,.4);suena(aTr+.3,aT1-.1,.29,rasca,.1)
put(fx,metal(),aAq-.02,.3);H(aAq,.5);H(aJ2,.35);H(aRo,.7);put(fx,piedra(),aRo,.6);put(fx,piedra(),aRo+.35,.5)
suena(aRm,aPi-.3,.22,rasca,.13);put(fx,piedra(),aPi,.8);put(fx,piedra(),aPi+.14,.5);H(aPi,.65)
fiesta(aT2);H(aT2,.4)
for i in range(9): put(fx,moneda,aT2+i*.17,.07)
H(nr(4),.35)
for i in range(9): put(fx,tic(),aMa+i*.1,.3)
H(aMa+1.0,.5);fiesta(aMa+1.0)
put(fx,metal(),nr(5)+.1,.2);suena(nr(5)+.3,nr(5)+.9,.12,tic,.4);put(fx,metal(),nr(5)+.95,.45);put(fx,ruido(.9,60,500)*np.exp(-T(.9)*3),nr(5)+.95,.3)
H(aB,.65);put(fx,alarm(nr(6)-aB-.1),aB,.05)
put(fx,sirena(aYd-nr(6)) if callable(sirena) else sirena[:int((aYd-nr(6))*SR)],nr(6),.035);put(fx,metal(),aAm,.25);H(aAm,.5)
H(aNu,.6);put(fx,sello,aNu,.45);suena(nr(7)+.2,at('te',nr(7)),.7,piedra,.15);H(nr(7),.3);H(at('sígueme'),.3)
calla((aRob-.25,aRob-.02),(aUn-.35,aUn-.02),(aRo-.25,aRo-.02),(aPi-.28,aPi-.02),(aB-.3,aB-.02),(aNu-.32,aNu-.02))
