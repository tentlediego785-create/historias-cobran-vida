# Operación Cisne Negro: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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
aL=at('la',at('madrugada'));aEn=at('entran');aD=at('dónde');aDet=at('detrás');aTu=at('y',at('secreta'));aSal=at('y',at('drenaje'));aAl=at('alcantarilla');aRo=at('roba');aLu=at('y',aRo);aCr=at('crees',aRo);aCa=at('casi');aPo=at('dos',aCa);aEl=at('él',aPo);aLe=at('les');aNo=at('no',aLe);aSe=at('se',aNo);aMa=at('marina',aSe);aT=at('y',aMa)
q=0;i=0
while q<D-.2: put(mus,grave(hz((31,31,34,30)[i%4]),min(3.1,D-q)),q,.42);i+=1;q+=2.7
def ritmo(a,z,p,g=.6):
    q=a;j=0
    while q<z:
        put(mus,pulso(hz([31,31,34,31,38,31,37,34][j%8])),q,g);put(mus,tic(),q,.28 if j%2 else .15)
        if j%4==0: put(mus,latido()[:int(.3*SR)],q,.9)
        q+=p;j+=1
def corazon(a,z,p):
    q=a
    while q<z: put(mus,latido(),q,1.05);q+=p
ritmo(.0,at('ocho')-.3,.13);corazon(at('ocho'),aEn-.3,.84);ritmo(aL,at('es')-.1,.17,.45);corazon(aD,aTu-.1,.66);ritmo(aTu,aAl-.35,.13);ritmo(aRo-.05,aCa-.1,.118);corazon(aPo,aNo-.35,.62);ritmo(aSe,aMa,.15,.5);corazon(aT,at('comentarios')+.6,.9)
for f in(67,68): put(mus,trem(hz(f),at('casa')-at('en')),at('en'),.14);put(mus,trem(hz(f+3),aDet-aD+.1),aD,.15);put(mus,trem(hz(f-2),aEl-aPo),aPo,.13)
G_=golpeC()
def H(t,g=.45): put(fx,G_,t-.02,g)
H(0,.35);H(at('por'),.35);H(at('ocho')-.15,.4);put(fx,ruido(1.6,60,1500)*np.exp(-T(1.6)*2.4),at('ocho'),.2);H(at('los')-.05,.25)
put(fx,soplo(1.4),at('es'),.12);H(at('cisne'),.35);put(fx,sum(tono(f,2.0,2.2) for f in(147,220,294,349)),at('cisne'),.05)
subir(aEn,1.0,.14);H(aEn+.05,.55);put(fx,ruido(.35,120,2600)*np.exp(-T(.35)*14),aEn+.03,.35);H(at('no',aEn),.45)
subir(at('había'),1.2,.12);put(fx,sum(tono(f,1.2,4) for f in(1480,1865,2217)),at('espejo'),.03);put(fx,ruido(1.0,120,900)*np.sin(np.pi*T(1.0)),at('había'),.16);H(at('puerta'),.35)
def agua(d): x=ruido(d,500,3600);t=T(d);return x*(.35+.65*np.maximum(0,np.sin(2*np.pi*5.7*t))**2)*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.2)
put(fx,agua(aSal-aTu),aTu-.05,.13)
for z in(.25,.6,.9): put(fx,sum(tono(f,.3,14) for f in(410,655,980)),aSal+z,.05)
subir(aAl,.8,.12);H(aAl,.5);put(fx,sum(tono(f,.9,5) for f in(311,467,742,1187)),aAl,.07)
put(fx,motor(at('casi')-aRo+.3),aRo-.05,.07);put(fx,motor(at('ocho')-.1),0,.055);put(fx,ruido(.4,900,4200)*np.exp(-T(.4)*6),aLu,.12);put(fx,sirena(at('ocho')-.6),.4,.022);put(fx,sirena(1.1),aCa-.3,.028)
put(fx,ruido(.7,1200,4200)*np.exp(-T(.7)*4),aPo-.05,.14);H(aCa,.35);subir(aEl,1.1,.14);H(aEl,.6)
for i in range(5): put(fx,ruido(.05,2000,8000)*np.exp(-T(.05)*50),at('ofrece')+i*.09,.1)
put(fx,moneda,at('dinero'),.1);put(fx,sello,aNo+.02,.45);H(aNo,.5)
subir(aMa,.9,.13);put(fx,sello,aMa+.02,.35);H(aMa,.55);put(fx,sirena(.9),aMa+.1,.02);H(aT,.25);H(at('sígueme'),.25)
s=np.ones(N)
for a,z in((aEn-.3,aEn-.02),(at('entran')+.5,at('no',aEn)-.04),(aEl-.3,aEl-.03),(aNo-.32,aNo-.03)): s[int(a*SR):int(z*SR)]=.06
mus*=np.convolve(s,np.ones(1200)/1200,'same')
