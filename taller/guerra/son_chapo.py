# música de suspenso hecha por código: latido, cuerdas graves, subidas, silencios y golpes de cine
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
AC=[(33,1),(33,1),(29,1),(28,1)];q=0;i=0
while q<D-.2:
    r=AC[i%4][0];put(mus,grave(hz(r),min(3.1,D-q)),q,.42);i+=1;q+=2.7
h0,h1=at('en')-.05,at('y',at('aire'));p0,p1=at('y',at('aire'))-.05,at('escapado')-.05
q=.1
while q<at('salir')+.4: put(mus,latido(),q,1.0);q+=.86
q=at('y',at('celda'))-.1
while q<at('con')-.2: put(mus,latido(),q,1.0);q+=.7
q=at('tú')
while q<at('vez')+.6: put(mus,latido(),q,1.15);q+=.92
q=0
while q<at('con'): put(mus,tic(),q,.2);q+=.43
# persecución: guardias, moto y búsqueda
for a,z in((at('los')-.05,at('y',at('celda'))-.15),(at('con')-.05,p1),(at('cuánto')-.05,at('y',at('meses'))-.15)):
    q=a;j=0
    while q<z:
        put(mus,pulso(hz([33,33,36,33,40,33,39,36][j%8])),q,.62);put(mus,tic(),q,.3 if j%2 else .16)
        if j%4==0: put(mus,latido()[:int(.3*SR)],q,.9)
        q+=.118 if a==at('con')-.05 and q>p0 else .15;j+=1
put(mus,trem(hz(69),at('salir')-at('y')+.7)+trem(hz(70),at('salir')-at('y')+.7),at('y')-.1,.15)
put(mus,trem(hz(64),at('hoyo')-at('en')),at('en'),.16);put(mus,trem(hz(65),at('hoyo')-at('en')),at('en'),.16)
put(mus,trem(hz(57),2.2)+trem(hz(60),2.2),at('hoy'),.13)
def subir(fin,d,g=.22): put(fx,sube(d),fin-d,g)
G_=golpeC()
put(fx,G_,.0,.3);put(fx,G_,at('once')-.2,.42);put(fx,ruido(1.6,60,1500)*np.exp(-T(1.6)*2.4),at('once')-.05,.22)
subir(at('máxima')+.05,.55,.1);put(fx,G_,at('máxima')+.05,.45);put(fx,sum(tono(f,.9,5) for f in(311,467,742,1187)),at('máxima')+.05,.05)
subir(at('vacía'),1.1,.12);put(fx,G_,at('vacía')-.02,.5)
put(fx,ruido(.7,150,1700)*np.sin(np.pi*T(.7)/.7),at('en')+.32,.09);put(fx,G_,at('hoyo')-.02,.5)
put(fx,soplo(1.5),at('diez'),.13);subir(at('medio'),1.7,.07);put(fx,G_,at('medio')-.02,.3)
for z in(0,.1,.2): put(fx,ruido(.05,900,6000)*np.exp(-T(.05)*60),at('con')+z,.16)
put(fx,tono(110,.5,8)+.4*tono(1760,.5,14),at('luz')-.05,.16);put(fx,ruido(.9,400,4200)*np.sin(np.pi*T(.9)/.9),at('con',at('luz')),.12)
def motor(d):
    t=T(d);f=80+95*np.minimum(1,t/1.0)+6*np.sin(t*9);p=2*np.pi*np.cumsum(f)/SR;return lp(sum(np.sin(p*k)/k**.8 for k in range(1,7)),1500)*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.25)
put(fx,motor(at('el',at('rieles'))-p0+.15),p0-.05,.075);subir(at('escapado'),1.0,.13);put(fx,G_,at('escapado')-.02,.55)
def sirena(d):
    t=T(d);f=700+230*np.sign(np.sin(2*np.pi*1.7*t));return lp(np.sin(2*np.pi*np.cumsum(f)/SR),2200)*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3)
def alarm(d):
    t=T(d);f=620+260*((t*1.2)%1);return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),1800)*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.15)
def heli(d):
    t=T(d);return lp(rg.normal(size=len(t)),700)*(np.maximum(0,np.sin(2*np.pi*13*t))**3)*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3)
put(fx,alarm(at('y',at('celda'))-at('los')-.05),at('los')-.05,.03);put(fx,heli(1.9),at('cuánto')-.05,.55);put(fx,sirena(1.8),at('cuánto'),.022)
for i in range(6): put(fx,prensa,at('seis')+.0+i*.158,.13)
subir(at('atrapan'),1.0,.15);put(fx,G_,at('atrapan')-.02,.6);put(fx,moneda,at('atrapan')+.06,.12);put(fx,sirena(.8),at('atrapan')+.1,.025)
put(fx,sello,at('cadena')+.02,.4);put(fx,G_,at('cadena')+.02,.3);put(fx,sum(tono(f,1.4,3.2) for f in(155,233,371,593)),at('hoy'),.05)
subir(at('vez')+.45,1.5,.09);put(fx,G_,at('vez')+.45,.4)
# silencios antes de los golpes: es lo que da el susto
s=np.ones(N)
for a,z in((at('celda')+.55,at('y',at('celda'))-.1),(at('meses')+.42,at('y',at('meses'))-.02),(at('hoyo')-.2,at('hoyo')-.03)): s[int(a*SR):int(z*SR)]=.06
mus*=np.convolve(s,np.ones(1200)/1200,'same')

put(fx,golpeC(),at('sabes')-.03,.25);put(fx,golpeC(),at('cuánto')-.03,.25)
