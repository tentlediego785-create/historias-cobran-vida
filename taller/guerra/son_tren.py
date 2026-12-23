# El tren y el tablero: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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


aY=at('y');aPr=at('por',aY);aA=at('a',aY);aTr=at('tres',nr(1)+2.8);aM=tI('maq');aAq=at('aquí',aM);aTp=at('trampa');aTa=at('taparon');aEn=at('y',aTa);aJ=tI('jefe');aSu=at('suban');aVa=at('y',nr(3));aL=tI('ladron');aMa=at('más',nr(4));aQ=at('y',nr(5));aJu=at('juegan');aCo=at('con',aJu);aL2=tI('ladron',1);aJ2=tI('jefe',1);aVm=at('vámonos');aPe=at('pero',nr(6));aDe=tI('dete');aEn2=at('en',aDe);aAm=at('a',nr(7));aPu=at('pero',aAm);aSa=at('saltó');aHu=at('y',aPu)
base(0,aQ-.1);base(aCo,D-.2)
ritmo(0,aY-.1,.14);ritmo(aY,aPr-.25,.115);corazon(aA,nr(1),.6);ritmo(nr(1),aM-.25,.15,.45);corazon(aM,nr(2),.45);ritmo(nr(2),aJ-.25,.14,.5);ritmo(aJ,nr(3),.112);ritmo(aVa,nr(4)-.1,.128);corazon(nr(4),aMa-.2,.4);ritmo(aMa,nr(5),.13,.6,3);corazon(nr(5),aQ,.55)
cancion(aQ,aJ2-.25);ritmo(aJ2,nr(6),.112);corazon(nr(6),aEn2-.2,.65);corazon(nr(7),aAm,.45);ritmo(aPu,aHu,.122);cancion(aHu,nr(8)-.3);corazon(nr(8),D-1.9,.8)
tenso(aM,nr(2),69,.13);tenso(nr(3),aVa,64,.14);tenso(nr(5),aQ,66);tenso(nr(6),aEn2-.25,68,.14);tenso(nr(7),aAm-.1,65)
def pito(d=1.1): t_=T(d);return sum(np.sin(2*np.pi*f*t_) for f in(311,370,466))*np.minimum(1,t_/.06)*np.minimum(1,(d-t_)/.25)*.33
def vias(a,z,g=.16):
    q=a
    while q<z:
        for o in(0,.11): put(fx,piedra()*.6,q+o,g)
        q+=.46
H(.02,.5);put(fx,pito(),.05,.09);vias(.1,aY-.1);H(at('lleno'),.35);fiesta(at('dinero'));H(aY,.55);H(aPr,.55);put(fx,tono(hz(45),.7,4),aPr,.25);H(aA,.45)
vias(nr(1),aM-.2,.13);put(fx,pito(.9),nr(1)+.4,.06);H(at('mil',nr(1)),.35);H(aTr,.35)
put(fx,rasca(),aM,.3);put(fx,rasca(),aM+.25,.3);H(aM,.45);H(aAq,.5);H(aTp,.6);put(fx,ruido(.3,200,1500)*np.exp(-T(.3)*12),at('guante'),.35);H(at('guante'),.35);suena(at('baterías'),at('baterías')+.4,.08,tic,.8);H(at('baterías'),.45)
H(aJ,.7);H(aSu,.6);suena(aJ+.1,nr(3)-.1,.15,paso,.18);H(at('maquinista'),.65);put(fx,piedra(),at('maquinista'),.6)
suena(aVa,aL,.27,piedra,.22);fiesta(aL);H(aL,.4)
for i in range(8): put(fx,tic(),at('ciento',aL)-.2+i*.09,.4)
H(aMa,.55);fiesta(aMa)
for i in range(9): put(fx,moneda,aMa+i*.18,.07)
suena(nr(5),aQ-.1,.22,paso,.12);H(aQ,.3)
for i in range(5): put(fx,tic(),aJu+.2+i*.07,.7)
H(aCo,.5);fiesta(aCo,(72,76,79,84));fiesta(at('compro'),(76,79,83,88))
H(aJ2,.65);put(fx,(sirena(nr(6)-aJ2) if callable(sirena) else sirena[:int((nr(6)-aJ2)*SR)]),aJ2,.05);suena(aVm,nr(6)+.1,.12,paso,.2)
suena(nr(6)+.1,aPe-.2,.3,rasca,.05);H(at('algo'),.5);H(aDe,.4);H(aEn2,.7);put(fx,sello,aEn2,.3)
put(fx,metal(),aAm+.12,.55);H(aAm+.12,.55);H(aSa,.5);put(fx,tono(hz(84),.5,6),aSa,.13);w=agua(nr(8)-aHu);put(fx,w,aHu,.07);H(at('más',aHu),.4);H(at('habrías',nr(8)),.35);H(at('sígueme'),.3)
calla((aPr-.25,aPr-.02),(aJ-.25,aJ-.02),(aMa-.2,aMa-.02),(aEn2-.28,aEn2-.02))
