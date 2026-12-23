# El hombre que saltó del avión: música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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
aEste=at('este');aNov=at('noviembre');aPas=at('un',aNov+1);aSen=at('señorita');aUna=at('una',aSen);aBom=at('bomba');aQui=at('quiero');aCua=at('cuatro');aAv=at('el',aCua);aLe=at('le',aAv);aSu=at('y',aLe);aQ=at('y',aSu+1);aDes=at('despeguen');aAho=at('ahora',aDes);aMil=at('aviones');aPero=at('pero');aSal=at('salta');aRad=at('no',aSal);aAtr=at('lo',aRad+1.5);aNun=at('nunca');aBus=at('buscaron');aNad=at('nada');aDin=at('y',aNad);aNue=at('nueve');aKid=at('papá');aEsD=at('es',aKid);aEra=at('era');aTu=at('y',aEra);aSob=at('sobrevivió')
q=0;i=0
while q<aNue-.2: put(mus,grave(hz((32,32,35,31)[i%4]),min(3.1,aNue-q)),q,.42);i+=1;q+=2.7
def ritmo(a,z,p,g=.6):
    q=a;j=0
    while q<z:
        put(mus,pulso(hz([32,32,35,32,39,32,38,35][j%8])),q,g);put(mus,tic(),q,.28 if j%2 else .15)
        if j%4==0: put(mus,latido()[:int(.3*SR)],q,.9)
        q+=p;j+=1
def corazon(a,z,p):
    q=a
    while q<z: put(mus,latido(),q,1.05);q+=p
ritmo(0,aNov-.3,.135);corazon(aNov,aBom-.3,.8);corazon(aBom,aAv-.2,.58);ritmo(aAv,aQ-.1,.16,.45);corazon(aQ,aDes-.2,.6);ritmo(aDes,aSal-.35,.122);ritmo(aSal+.3,aAtr,.122,.5);corazon(aAtr,aNue-.2,.66)
for f in(65,66): put(mus,trem(hz(f),aSen-aPas),aPas,.12);put(mus,trem(hz(f+2),aAv-aBom),aBom,.13);put(mus,trem(hz(f),aDes-aQ),aQ,.14);put(mus,trem(hz(f+4),aSal-aPero-.3),aPero,.13)
# el hallazgo del niño: notas de asombro
for j,n in enumerate((57,64,69,72,76,72,69,64,57,64,69,72,76,81)): put(mus,tono(hz(n),1.1,3.4),aNue+j*.5,.16)
put(mus,grave(hz(33),aTu-aNue),aNue,.25)
q=aTu;i=0
while q<D-.3: put(mus,grave(hz((32,35)[i%2]),min(3.1,D-q)),q,.4);i+=1;q+=2.6
corazon(aTu,aSob+1.2,.85)
G_=golpeC()
def H(t,g=.45): put(fx,G_,t-.02,g)
def viento(d,g=1): x=ruido(d,150,1500);t=T(d);return x*(.6+.4*np.sin(2*np.pi*.7*t))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.3)
def turb(d): t=T(d);return (ruido(d,60,700)+.25*np.sin(2*np.pi*(410*t+9*np.sin(t*2)))*.3)*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def trueno(): return ruido(1.9,40,900)*np.exp(-T(1.9)*2.1)
put(fx,turb(aEste),0,.12);put(fx,trueno(),.02,.32);put(fx,trueno(),at('lluvia'),.28);H(at('doscientos'),.3);put(fx,moneda,at('dólares'),.08)
subir(aEste,.9,.13);H(aEste,.55);put(fx,viento(aNov-aEste),aEste,.2);put(fx,turb(aPas-aNov),aNov,.1);H(aNov,.3)
put(fx,ruido(.25,2000,7000)*np.exp(-T(.25)*16),at('nota'),.09);H(aSen,.3);subir(aBom,.8,.14);H(aBom,.6);H(aCua,.4);H(at('doscientos',aQui),.3)
for i in range(4): put(fx,ruido(.12,100,900)*np.exp(-T(.12)*28),aCua+i*.13,.3)
put(fx,turb(aLe-aAv),aAv,.12)
for z in(.75,.86): put(fx,ruido(.3,1300,5000)*np.exp(-T(.3)*11),aAv+z,.12)
put(fx,moneda,at('todo'),.09)
for i in range(9): put(fx,ruido(.06,150,900)*np.exp(-T(.06)*50),aSu+i*.21,.25)
H(aQ,.35);H(aDes,.4);H(aAho,.5);put(fx,turb(aMil-aAho),aAho,.2);subir(aMil,.7,.1)
put(fx,turb(aPero-aMil),aMil,.17);put(fx,soplo(.9),aMil+.05,.2);H(aMil,.35)
put(fx,viento(aSal-aPero+.1),aPero,.22);put(fx,alarm(aSal-aPero-.3),aPero+.1,.022);put(fx,ruido(.6,80,700)*np.exp(-T(.6)*5),at('abre'),.35)
subir(aSal,1.2,.15);H(aSal,.65);put(fx,viento(aRad-aSal+.1),aSal,.26)
for z in(aRad-.1,aAtr-.32): put(fx,ruido(.09,1200,5000)*np.exp(-T(.09)*20),z,.12)
put(fx,turb(aAtr-aRad),aRad,.09);H(aAtr,.3);H(aNun,.55);put(fx,sello,aNun,.4)
for i in range(7): put(fx,ruido(.05,900,5000)*np.exp(-T(.05)*50),aBus+i*.27,.1)
H(aNad,.45);H(aDin,.3);put(fx,moneda,at('dinero',aDin),.1)
put(fx,ruido(aEra-aNue,400,2400)*(.5+.5*np.sin(2*np.pi*.45*T(aEra-aNue))),aNue,.035)
for i in range(9): put(fx,ruido(.09,700,3800)*np.exp(-T(.09)*26),at('niño')-.9+i*.26,.08)
for j,n in enumerate((72,76,79,84)): put(fx,tono(hz(n),.9,4),aEsD+j*.07,.12)
put(fx,moneda,aEsD+.05,.13);H(aTu,.35);put(fx,viento(aSob+1.6-aTu),aTu,.09);H(at('sígueme'),.25)
s=np.ones(N)
for a,z in((aEste-.25,aEste-.02),(aBom-.3,aBom-.02),(aSal-.32,aSal-.02),(aNun-.3,aNun-.03)): s[int(a*SR):int(z*SR)]=.06
mus*=np.convolve(s,np.ones(1200)/1200,'same')
