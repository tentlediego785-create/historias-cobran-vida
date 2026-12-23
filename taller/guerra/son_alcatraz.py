# La fuga de Alcatraz: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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
aCu=at('cuchara');aEst=at('estos');aAlc=at('alcatraz');aCar=at('cárcel')-.2;aNad=at('nadie');aM1=tI('morris');aRom=at('se',aM1);aJ1=tI('john');aM2=tI('morris',1);aCav=at('cava');aCom=at('cómo')-.2;aCab=at('con',aCom+.5);aPel=at('pelo');aG1=tI('guardia');aEsa=at('esa');aTre=at('trepan');aBaj=at('y',aTre);aMar=at('mar');aQue=at('en',aMar);aBal=at('en',aQue+.5);aJ2=tI('john',1);aAma=at('al',aJ2);aRue=at('y',aAma);aG2=tI('guardia',1);aEnc=at('los',aG2+2);aJam=at('jamás');aNi=at('ni');aNi2=at('ni',aNi+.5);aTu=at('y',aNi2+.5);aLle=at('llegaron')
q=0;i=0
while q<D-.3:
    if not(aM2-.2<q<aCom-.2): put(mus,grave(hz((33,33,36,32)[i%4]),min(3.1,D-q)),q,.4)
    i+=1;q+=2.7
def ritmo(a,z,p,g=.6):
    q=a;j=0
    while q<z:
        put(mus,pulso(hz([33,33,36,33,40,33,39,36][j%8])),q,g);put(mus,tic(),q,.28 if j%2 else .15)
        if j%4==0: put(mus,latido()[:int(.3*SR)],q,.9)
        q+=p;j+=1
def corazon(a,z,p):
    q=a
    while q<z: put(mus,latido(),q,1.05);q+=p
ritmo(0,aCu-.3,.15,.5);ritmo(aEst,aNad-.2,.142);corazon(aM1,aM2-.2,.72);ritmo(aCom,aG1-.2,.15,.45);corazon(aG1,aEsa-.1,.6);ritmo(aEsa,aJ2-.1,.135);ritmo(aJ2,aAma-.15,.108,.7);corazon(aAma,aRue-.15,.52);ritmo(aG2,aJam-.35,.122);corazon(aJam+.3,D-1.9,.85)
for f in(65,66): put(mus,trem(hz(f),aM2-aM1),aM1,.12);put(mus,trem(hz(f+2),aEsa-aG1),aG1,.13);put(mus,trem(hz(f+4),aRue-aAma-.15),aAma,.14)
# acordeón: vals propio, con lengüetas desafinadas
def acor(f,d):
    t=T(d);x=0
    for df in(.994,1.0,1.007):
        for n in range(1,9): x=x+np.sin(2*np.pi*f*df*n*t+n)/n**1.15
    return x*.16*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)*(.85+.15*np.sin(2*np.pi*5.5*t))
q=aM2-.05;j=0
MEL=(69,72,76,75,76,72,71,74,77,76,74,71)
while q<aCom-.1:
    put(fx,acor(hz(MEL[j%12]),.24),q,.085)
    if j%3==0: put(fx,acor(hz((45,40)[(j//6)%2]),.22),q,.1)
    else:
        for n in ((57,60,64),(56,59,64))[(j//6)%2]: put(fx,acor(hz(n),.13),q,.035)
    q+=.255;j+=1
G_=golpeC()
def H(t,g=.45): put(fx,G_,t-.02,g)
def mar(d,g=.3): t=T(d);return ruido(d,120,1400)*(.55+.45*np.sin(2*np.pi*.33*t-1.2))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def agua(d): t=T(d);return ruido(d,350,3200)*np.minimum(1,t/.05)*np.exp(-t*3.2/d)
def rasca(): d=.16;t=T(d);return ruido(d,1500,6500)*np.sin(np.pi*t/d)*(.6+.4*np.sign(np.sin(2*np.pi*70*t)))
def reja(): d=.9;t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((310,6),(733,8),(1190,11),(1870,15)))*.3+ruido(d,100,2500)*np.exp(-t*24)
def paso(): return ruido(.09,120,1100)*np.exp(-T(.09)*38)
put(fx,mar(aEst),0,.15);H(.02,.35);put(fx,tono(hz(96),.8,5),aCu-.05,.13);H(aCu,.4)
H(aEst,.5);put(fx,reja(),aEst,.2);put(fx,mar(aCar-aAlc),aAlc,.15);H(aAlc,.45)
for i in range(4): put(fx,paso(),aCar+i*.27,.3)
put(fx,reja(),aNad-.03,.5);H(aNad,.5)
q=aRom
while q<aJ1-.1: put(fx,rasca(),q,.13);q+=.21
for i in range(3): put(fx,paso(),aJ1+.1+i*.42,.12)
q=aM2+.1
while q<aCom-.2: put(fx,rasca(),q,.06);q+=.255
H(aCav,.4)
for i in range(int((aCab-aCom)/.3)): put(fx,paso(),aCom+i*.3,.25)
subir(aCab,.7,.1);H(aCab,.5);H(aPel,.55)
put(fx,ruido(.5,200,900)*np.sin(np.pi*T(.5)/.5),at('dormidos'),.07);put(fx,paso(),aG1+.1,.3);put(fx,paso(),at('todo'),.3)
for i in range(8): put(fx,paso(),aEsa+i*.17,.16)
for i in range(6): put(fx,paso(),aTre+i*.19,.28)
H(aTre,.3);put(fx,mar(aAma-aBaj),aBaj,.2);put(fx,ruido(aQue-aBaj,900,3500)*.5,aBaj,.05);put(fx,agua(.9),aMar,.25);H(aMar,.35)
H(aBal,.4);subir(aJ2,.8,.13);H(aJ2,.6)
q=aBal+.2
while q<aAma-.2: put(fx,agua(.45),q,.2 if q<aJ2 else .3);q+=.62 if q<aJ2 else .34
H(aAma,.25);put(fx,paso(),at('toca'),.2)
put(fx,sello,aRue+.42,.35);H(aRue+.44,.6);put(fx,paso(),aRue+.75,.35);put(fx,paso(),aRue+.92,.22)
H(aG2,.6);put(fx,alarm(aJam-aG2-.3),aG2+.05,.05);H(at('suenen'),.4)
put(fx,heli(aNi-aEnc),aEnc,.1);H(aJam,.6);put(fx,sello,aJam,.4)
put(fx,mar(D-aNi-.05),aNi,.16);H(aNi,.35);H(aNi2,.5);H(aTu,.25);H(at('sígueme'),.25)
for j,n in enumerate((69,72,76,81)): put(mus,tono(hz(n),1.2,3),aLle+j*.22,.13)
s=np.ones(N)
for a,z in((aCu-.3,aCu-.03),(aCab-.25,aCab-.02),(aRue-.15,aRue+.38),(aJam-.32,aJam-.02)): s[int(a*SR):int(z*SR)]=.06
mus*=np.convolve(s,np.ones(1200)/1200,'same')
