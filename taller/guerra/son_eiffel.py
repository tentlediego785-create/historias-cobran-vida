# La torre en venta: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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


aEs=at('este');aY=at('y',aEs);aUn=at('un',nr(1));aMa=at('mantener');aC1=tI('conde');aSe=at('se',nr(2));aC2=tI('conde',1);aCo=at('como',aC2);aR1=tI('rico');aC3=tI('conde',2);aUe=at('un',nr(3));aR2=tI('rico',1);aYa=at('ya',nr(4));aR3=tI('rico',2);aNn=at('no',nr(5));aC4=tI('conde',3);aLv=at('la',aC4);aPe=at('pero',nr(6));aYh=at('y',aPe);aP=tI('poli');aLo=at('lo',nr(7));aAl=at('alcatraz')
base(0,nr(1)-.1);base(aC1,aR2);base(nr(4),D-.2)
def vals(a,z,tr=0):
    q=a;j=0
    while q<z:
        b=((48,55),(45,52),(41,48),(43,50))[(j//3)%4]
        if j%3==0: put(mus,tono(hz(b[0]+tr),.8,4),q,.22)
        else:
            for n in(b[1]+5,b[1]+9): put(mus,tono(hz(n+tr),.3,10),q,.09)
        if j%2==0: put(mus,tono(hz((76,74,72,71,72,67,69,71)[(j//2)%8]+tr),.7,5),q,.09)
        q+=.24;j+=1
vals(0,aEs-.1);ritmo(aEs,nr(1)-.1,.135);vals(nr(1),aC1-.25);corazon(aC1,nr(2),.45);ritmo(nr(2),aC2,.15,.45);vals(aC2,aCo-.2);corazon(aR1,nr(3),.55);ritmo(nr(3),aR2-.1,.14,.5);vals(aR2,nr(4)-.3)
corazon(nr(4),aYa-.25,.45);ritmo(aYa,aR3,.125,.6,3);corazon(aR3,aC4-.2,.7);ritmo(aC4,aPe-.2,.13,.6,3);ritmo(aPe,aYh,.115);ritmo(aYh,aP-.25,.135);ritmo(aP,nr(7),.112);corazon(nr(7),aLo,.5);ritmo(aLo,aAl-.3,.135);corazon(aAl,nr(8),.7);vals(nr(8),D-1.6)
tenso(aC1,nr(2),68);tenso(aC3,nr(3),65,.14);tenso(nr(4),aYa-.25,69);tenso(aR3,aC4-.2,64);tenso(nr(7),aLo,67)
H(.02,.4);put(fx,piedra(),.4,.5);H(aEs,.5);fiesta(at('vendió'));H(aY,.6);H(at('mil',nr(1)),.35);put(fx,rasca(),aUn+.2,.25);put(fx,rasca(),aUn+.45,.2);H(at('cuesta'),.45)
put(fx,tono(hz(91),1.2,3),aC1+.5,.17);put(fx,tono(hz(96),1.2,3),aC1+.6,.12);H(aSe,.45);H(aCo,.5);H(aR1,.65);H(aC3,.3);H(aUe,.5);fiesta(aUe)
for i in range(9): put(fx,moneda,aUe+i*.17,.07)
fiesta(aR2,(76,79,83,88,91));H(aR2,.4);H(aYa,.65)
def vias(a,z,g=.16):
    q=a
    while q<z:
        for o in(0,.11): put(fx,piedra()*.6,q+o,g)
        q+=.46
vias(nr(4)+.2,aR3-.1);put(fx,tono(hz(63),1.0,2),aR3,.18);put(fx,tono(hz(60),1.2,2),aR3+.4,.18);H(aNn,.4)
H(aLv,.6);fiesta(aLv);suena(nr(6)+.05,nr(6)+1.0,.25,paso,.18);H(aPe,.6)
sir=lambda d:(sirena(d) if callable(sirena) else sirena[:int(d*SR)])
put(fx,sir(aYh-aPe),aPe,.04);put(fx,tono(hz(41),1.5,1.2),aYh,.3);put(fx,agua(aP-aYh),aYh,.07);H(aP,.65);put(fx,metal(),at('queda',aP)+.1,.4);H(at('queda',aP),.45)
suena(aLo,at('y',aLo),.45,metal,.12);H(at('billetes'),.4);H(aAl,.65);put(fx,metal(),aAl,.35);H(at('habrías',nr(8)),.35);H(at('sígueme'),.3)
calla((aCo-.18,aCo-.02),(aYa-.25,aYa-.02),(aLv-.25,aLv-.02),(aPe-.2,aPe-.02),(aAl-.25,aAl-.02))
