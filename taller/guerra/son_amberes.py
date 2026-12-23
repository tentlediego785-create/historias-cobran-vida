# Los diamantes y el sándwich: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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

aTe=at('y');aPor=at('por');aEl=at('a',aTe);aUn=at('un',nr(1));aL1=tI('leo');aG=tI('guardia');aPa=at('pasó',nr(2));aCon=at('con',nr(3));aCi=at('y',aCon);aS1=tI('socio');aL2=tI('leo',1);aNo=at('no',aL2);aAb=at('abren');aS2=tI('socio',1);aEr=at('el',nr(5));aTi=at('tiraron');aPo=tI('poli');aSa=at('un',aPo);aAd=at('adn');aCa=at('y',nr(6));aCy=at('cayó');aYl=at('y',aCa+.5);aSi=at('siguen')
base(0,aL1,-1);base(nr(2),aL2+.3,-1);base(nr(4),D-.2)
ritmo(0,aTe-.1,.145,.55);ritmo(aTe,aPor-.25,.115);corazon(aEl,nr(1),.7);ritmo(nr(1),aL1-.2,.15,.45);cancion(aL1,nr(2)-.35);corazon(nr(2),aPa,.5);ritmo(aPa,nr(3),.15,.5);corazon(nr(3),aCon,.5);ritmo(aCon,aS1,.145,.45);corazon(aS1,aL2,.55);corazon(aL2,nr(4)-.5,.95)
ritmo(nr(4),aEr-.2,.128,.6,3);corazon(aEr,aPo,.7);corazon(aPo,aSa-.25,.5);ritmo(nr(6),aYl,.125);corazon(aYl,D-1.9,.82)
tenso(0,aTe-.1,69,.09);tenso(nr(2),aPa,65,.14);tenso(nr(3),aCon,68,.14);tenso(aS1,aL2,66);tenso(aEr,aPo,65);tenso(aYl,aSi-.3,69)
put(mus,trem(hz(76),nr(4)-aL2-.3),aL2,.08)
H(.02,.45);fiesta(.1,(76,81,88,93));H(at('bóvedas'),.4);H(aTe,.55);put(fx,alarm(aPor-aTe-.2),aTe,.045);H(aPor,.65);put(fx,tono(hz(45),.7,4),aPor,.25);H(aEl,.45)
H(nr(1),.35);suena(aUn,aUn+1.5,.27,paso,.25);put(fx,tono(hz(84),.8,5),aL1,.12);put(fx,tono(hz(79),.8,5),aG,.12)
subir(nr(2),.5,.14);H(nr(2),.7);H(at('dos',aPa),.4);suena(aPa+.2,nr(3),.4,rasca,.05)
suena(nr(3),aCon,.36,lambda:tono(hz(90),.12,18),.14);H(aCon,.35);put(fx,ruido(aCi-aCon,2500,9000)*np.minimum(1,T(aCi-aCon)/.05),aCon,.06)
put(fx,rasca(),aCi+.05,.35);put(fx,rasca(),aCi+.3,.35);H(aCi,.4);H(aS1,.3)
put(fx,tono(hz(90),.1,18),aNo+.9,.08)
H(nr(4),.55);fiesta(nr(4));suena(aAb,aAb+1.4,.1,tic,.5);suena(aAb,aAb+1.4,.23,metal,.13)
fiesta(aS2,(76,79,83,88,91));H(aS2,.45)
for i in range(10): put(fx,tono(hz(88+(i*5)%12),.5,8),aS2+i*.17,.05)
put(fx,motor(aEr-nr(5)) if callable(motor) else motor[:int((aEr-nr(5))*SR)],nr(5),.07);H(at('cien',nr(5)),.4);fiesta(at('cien',nr(5)))
H(aEr,.4)
for z in(.45,.57,.69): put(fx,piedra(),aTi+z,.35)
suena(aPo,aSa-.2,.3,paso,.15);H(aSa,.6);put(fx,tono(hz(45),.7,4),aSa,.25)
H(nr(6),.4);H(aAd,.6);put(fx,metal(),aCy+.17,.55);H(aCy+.17,.6);H(aSi,.6);put(fx,sello,aSi,.45);H(nr(7),.3);fiesta(at('dónde'),(69,72,76));H(at('sígueme'),.3)
calla((aPor-.25,aPor-.02),(nr(2)-.3,nr(2)-.02),(nr(4)-.3,nr(4)-.02),(aSa-.25,aSa-.02),(aSi-.32,aSi-.02))
