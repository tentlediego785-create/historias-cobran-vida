# mezcla: voces + musica (Sneaky Snitch) + efectos hechos por codigo
import numpy as np,subprocess,re
from tomas import *
SR=48000;N=int(TOT*SR);rg=np.random.default_rng(7);TT={x[1]:x[0] for x in T}
Tm=lambda d:np.arange(int(d*SR))/SR
def put(b,x,t,g=1):
    i=max(0,int(t*SR));n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
def sm(*L):
    y=np.zeros(max(map(len,L)))
    for q in L:y[:len(q)]+=q
    return y
def lp(x,f):
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(q/f)**4),len(x))
def lee(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def lu(x):
    e=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','1','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
v=np.zeros(N);NIV={};
for q in 'acno':NIV[q]=lu(np.concatenate([lee(f"v/{s['id']}.wav") for s in D['seg'] if s['id'][0]==q]))
for s in D['seg']:
    x=lee(f"v/{s['id']}.wav")*10**((-16-NIV[s['id'][0]])/20)
    if s['id'][0]=='c': # eco de esqueleto
        y=np.pad(x,(0,int(.5*SR)))
        for d,g in((.045,.28),(.09,.2),(.16,.13),(.24,.08)):k=int(d*SR);y[k:k+len(x)]+=lp(x,2600)*g
        x=y*.92
    if s['id'][0]=='o' and s['id'] in('o1','o2'): # voz por telefono
        F=np.fft.rfft(x);f_=np.fft.rfftfreq(len(x),1/SR);y=np.fft.irfft(F*(1/(1+(300/np.maximum(f_,1))**6))*(1/(1+(3400/np.maximum(f_,1))**-8)),len(x));y=np.tanh(y*5)/5;x=y*np.sqrt((x**2).mean()/max((y**2).mean(),1e-12))*.95
    if s['id'] in('a3','a4','a6','a7'): # eco del hoyo
        y=np.pad(x,(0,int(.6*SR)));c0=int(1.25*SR) if s['id']=='a3' else 0
        for d,g in((.07,.22),(.15,.16),(.27,.11),(.40,.06)):k=int(d*SR);z=x.copy();z[:c0]=0;y[k:k+len(x)]+=lp(z,2200)*g
        x=y*.95
    put(v,x,s['t'])
mus=np.tile(lee('../musica/sneaky-snitch.mp3'),2)[:N];mus=mus*10**((-30-lu(mus))/20)
fx=np.zeros(N);tono=lambda f,d,k:np.sin(2*np.pi*f*Tm(d))*np.exp(-Tm(d)*k)
def soplo(d,f=2200):t=Tm(d);return lp(rg.normal(size=len(t)),f)*np.sin(np.pi*t/d)**2
golpe=sm(tono(62,.5,9),.5*tono(120,.4,16),.3*lp(rg.normal(size=len(Tm(.4))),1500)*np.exp(-Tm(.4)*40))
ding=sum(tono(f,1.3,3.2)*g for f,g in((659*2,.5),(659*4.02,.15),(659,.2)));dong=sum(tono(f,1.6,2.8)*g for f,g in((523*2,.5),(523*4.02,.15),(523,.2)))
boom=sm(tono(45,1.6,2.6),.5*tono(68,1.4,3),.25*lp(rg.normal(size=len(Tm(1.4))),500)*np.exp(-Tm(1.4)*3))
def chirrido(d,a=310,b=520):
    t=Tm(d);f=a+(b-a)*t/d+40*np.sin(2*np.pi*3.1*t);p=2*np.pi*np.cumsum(f)/SR;return lp(np.sign(np.sin(p))*(.55+.45*np.sin(2*np.pi*19*t+3*np.sin(5*t))),1800)*np.sin(np.pi*t/d)**.6*.35
def magia(d=1.4):
    x=np.zeros(int((d+.8)*SR))
    for i in range(16):k=int(i*d/16*SR);y=tono([1568,1760,2093,2349,2637,3136][i*5%6],.7,7);x[k:k+len(y)]+=y*.16
    return x
def motor(d):
    t=Tm(d);f=62+34*np.minimum(1,t/1.2)+4*np.sin(t*5);p=2*np.pi*np.cumsum(f)/SR;return lp(sum(np.sin(p*k)/k**.8 for k in(1,2,3,4,5)),900)*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.5)*.4
grillo=np.zeros(N);t=np.arange(N)/SR;grillo=np.sin(2*np.pi*4300*t)*np.clip(np.sin(2*np.pi*23*t),0,1)*np.clip(np.sin(2*np.pi*.9*t)*3,0,1)
fue=np.zeros(N)
fue[:]=1;fue[int(TT['caigo7']*SR):]=0;fue[int(TT['bueno7']*SR):int(TT['tiran']*SR)]=.8;fue[int(TT['ay']*SR):int(TT['repente']*SR)]=.8;fue[int(TT['silueta']*SR):int(TT['abre']*SR)]=.8
fx+=grillo*np.convolve(fue,np.ones(4800)/4800,'same')*.012
def zas(d=.45):t=Tm(d);return lp(rg.normal(size=len(t)),2600)*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*17*t))
plaf=sm(lp(rg.normal(size=len(Tm(.12))),6500)*np.exp(-Tm(.12)*55)*1.6,tono(210,.18,28)*.8)
def paso(f=95):return sm(tono(f,.16,26),.25*lp(rg.normal(size=len(Tm(.1))),900)*np.exp(-Tm(.1)*50))
clic=lp(rg.normal(size=len(Tm(.03))),7000)*np.exp(-Tm(.03)*160)
def error():return sm(lp(np.sign(tono(160,.28,1)),1500),np.pad(lp(np.sign(tono(120,.5,2)),1500),(int(.3*SR),0)))
def tim():
    x=np.zeros(int(.9*SR))
    for k in range(2):
        for i,f in enumerate((988,1319,1175,1568)):y=tono(f,.16,12);a=int((k*.4+i*.085)*SR);x[a:a+len(y)]+=y
    return x
vib=np.sign(np.sin(2*np.pi*150*Tm(.5)));vib=lp(vib,500)*.25
for n in('abrir','agarro','easy','ropa','dress','subir','repente','notumba','business','mesas','clientes','bueno','oye','nombre','soybeto','placer','hijo','aver','ferro','fero','bro','queda'):put(fx,soplo(.34),TT[n]-.17,.28)
bell=sum(np.sin(2*np.pi*f*Tm(3.2))*np.exp(-Tm(3.2)*k)*g for f,k,g in((196,1.1,.6),(392,1.5,.35),(470,1.9,.3),(588,2.2,.25),(784,3.,.15)))
def hueso(f=900):return sm(tono(f,.10,48),.6*tono(f*2.71,.07,70),.35*lp(rg.normal(size=len(Tm(.04))),6000)*np.exp(-Tm(.04)*120))
def pluck(f,d=1.2):
    n=int(SR/f);b=lp(rg.normal(size=n),5000);y=np.zeros(int(d*SR));y[:n]=b
    for i in range(n,len(y),n):
        m=min(n,len(y)-i);p=y[i-n:i];q=.5*(p+np.roll(p,1))*.992;y[i:i+m]=q[:m]
    return y/(np.abs(y).max()+1e-9)
def ring(d=.9):t=Tm(d);return (np.sin(2*np.pi*1180*t)+.7*np.sin(2*np.pi*1490*t)+.4*np.sin(2*np.pi*2960*t))*(.35+.65*np.clip(np.sin(2*np.pi*22*t)*3,0,1))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.12)
tenso=lambda d=3.:sm(tono(98,d,.9),.7*tono(104,d,.9))
put(fx,bell,0,.25);put(fx,golpe,TT['propia'],.8);put(fx,boom,TT['propia'],.7);put(fx,bell,TT['propia'],.3)
pal=sm(lp(rg.normal(size=len(Tm(.28))),3200)*np.sin(np.pi*Tm(.28)/.28)*.8,tono(1700,.12,30)*.25)
k=0
while TT['cavo']+k*.62<TT['trampa']:
    put(fx,pal,TT['cavo']+.28+k*.62,.55);put(fx,golpe,TT['cavo']+.31+k*.62,.35);put(fx,lp(rg.normal(size=len(Tm(.3))),1200)*np.exp(-Tm(.3)*10),TT['cavo']+.55+k*.62,.35);k+=1
for d in(0,.17,.34):put(fx,sm(tono(150,.2,22),lp(rg.normal(size=len(Tm(.05))),2500)*np.exp(-Tm(.05)*70)*.4),TT['trampa']+.1+d,.9)
put(fx,chirrido(.4),TT['caigo7']-.12,.35)
t=Tm(.95);put(fx,np.sin(2*np.pi*np.cumsum(1300-950*t/.95)/SR)*np.minimum(1,t/.08)*np.minimum(1,(.95-t)/.05),TT['caigo7']+.05,.14);put(fx,golpe,TT['caigo7']+.96,1.3);put(fx,boom,TT['caigo7']+.96,.8);put(fx,lp(rg.normal(size=len(Tm(.5))),1500)*np.exp(-Tm(.5)*8),TT['caigo7']+.96,.7)
for i,(f,a) in enumerate(((1568,0),(1319,.12),(1760,.24),(1319,.36))):put(fx,tono(f,.25,9),TT['caigo7']+1.08+a,.07)
put(fx,hueso(700),TT['bueno7']+1.35,.3);put(fx,hueso(520),TT['bueno7']+1.55,.3)
t=Tm(.7);put(fx,np.sin(2*np.pi*np.cumsum(1000-450*t/.7)/SR)*np.sin(np.pi*t/.7),TT['tiran']+.35,.12);put(fx,zas(.35),TT['tiran']+.85,.7);put(fx,plaf,TT['tiran']+1.05,.5)
put(fx,error(),TT['dress']+.55,.12);put(fx,golpe,TT['subir'],.6);put(fx,magia(.5),TT['cuerda']+.5,.35)
put(fx,tenso(),TT['repente'],.25)
hum=np.zeros(int((TT['notumba']-TT['prende']+.05)*SR));th=np.arange(len(hum))/SR;tp=W('a7','prende')-TT['prende'];on=np.array([0 if x<tp else(1 if x-tp>.75 or int((x-tp)*13)%3!=1 else .08) for x in th]);put(fx,lp(np.sign(np.sin(2*np.pi*120*th)),1600)*on*.10,TT['prende'],.8)
for k in range(10):
    if k%3!=1:put(fx,clic,TT['prende']+tp+k/13,.8);put(fx,lp(rg.normal(size=len(Tm(.05))),8000)*np.exp(-Tm(.05)*60),TT['prende']+tp+k/13,.25)
put(fx,boom,TT['prende']+tp+.75,.6);put(fx,magia(1.4),TT['dice']+.3,.5)
fan=np.zeros(int(1.6*SR))
for a,fs_ in((0,(523,659,784)),(.16,(523,659,784)),(.32,(659,784,1047))):
    for f in fs_:y=sum(np.sin(2*np.pi*f*k*Tm(.7))/k for k in(1,2,3))*np.exp(-Tm(.7)*3.2);a_=int(a*SR);fan[a_:a_+len(y)]+=y[:len(fan)-a_]*.3
put(fx,lp(fan,3500),TT['negocio'],.40);put(fx,magia(1.2),TT['negocio'],.6);put(fx,lp(fan,3500),TT['jefe7'],.3)
for k in range(12):put(fx,hueso([880,1040,1180,990][k%4]),TT['negocio']+.1+k*.125,.12)
AC=[(196,247,294,392),(147,220,294,370),(165,247,330,392),(131,262,330,392)];t0,t1=TT['negocio'],TT['suena'];k=0;PL={f:pluck(f) for a in AC for f in a}
while t0+k*.25<t1:
    if k%4 in(0,2,3):
        for i,f in enumerate(AC[k//8%4]):put(fx,PL[f],t0+k*.25+i*.012,.08*(1 if k%4==0 else .6))
    k+=1
put(fx,lp(rg.normal(size=len(Tm(1.))),500)*np.sin(np.pi*Tm(1.)),TT['horno'],.9);put(fx,ding,TT['horno']+.1,.12)
for k in range(3):put(fx,lp(rg.normal(size=len(Tm(.09))),2500)*np.exp(-Tm(.09)*45),TT['clientes']+.3+k*.26,.5)
put(fx,hueso(1200),TT['muertos']+.45,.4);put(fx,golpe,TT['muertos']+.87,.9)
for k in range(5):put(fx,hueso(760-k*60),TT['muertos']+.87+k*(.13+.02*k),.35/(1+k*.4))
put(fx,ring(.75),TT['suena']+.02,.13);put(fx,ring(.55),TT['suena']+.95-.13,.13);put(fx,clic,TT['bueno']+.1,1.)
put(fx,tenso(2.),TT['nombre']+.6,.25);put(fx,golpe,TT['nombre']+.65,.4)
put(fx,boom,TT['silueta'],.8);put(fx,tenso(4.),TT['silueta'],.42);put(fx,bell,TT['silueta']+1.7,.35);put(fx,golpe,TT['silueta']+1.75,.7)
put(fx,chirrido(1.3,240,420),TT['abre']+.35,.55);put(fx,boom,TT['abre']+.3,.5)
put(fx,golpe,TT['soyyo'],1.2);put(fx,boom,TT['soyyo'],.9);put(fx,golpe,TT['otro'],.8)
for i,(f,a) in enumerate(((523,0),(659,.14),(784,.28),(1047,.42),(1319,.56))):put(fx,pluck(f,1.6),TT['damas']+.1+a,.10);put(fx,pluck(f*1.5,1.6),TT['placer']+.2+a,.09)
put(fx,magia(1.),TT['placer']+1.2,.3);put(fx,golpe,TT['perfect'],.7)
for i,(f,a) in enumerate(((523,0),(659,.3),(784,.6),(1047,.95))):put(fx,sm(tono(f,1.2,2.8),.35*tono(f*2,1.,5)),TT['bonito']+.3+a,.12)
put(fx,golpe,TT['hijo'],.6);put(fx,golpe,TT['aver'],.4);put(fx,tenso(2.),TT['digan'],.2)
t=Tm(1.1);red=np.clip(np.sin(2*np.pi*18*t)*4,0,1)*lp(rg.normal(size=len(t)),3500)*.5;put(fx,red,TT['digan']+.1,.28)
put(fx,magia(.9),TT['ferro']+1.1,.4);put(fx,ding,TT['ferro']+1.3,.14)
for k in range(8):put(fx,tono(70,.12,22),TT['fero']+.05+k*.32,.6)
put(fx,error(),TT['fuh']+.95,.15)
for k in range(3):put(fx,tono(4100,.07,40),TT['grillos']+.04+k*.13,.13)
put(fx,lp(fan,3500),TT['este'],.38);put(fx,magia(.8),TT['este'],.4)
put(fx,boom,TT['ahora'],1.);put(fx,tenso(4.),TT['ahora'],.5);put(fx,bell,TT['ahora']+1.2,.3)
for k in range(5):put(fx,tono(62,.16,16),TT['bro']+.05+k*.5,.7);put(fx,tono(58,.14,18),TT['bro']+.21+k*.5,.5)
put(fx,golpe,TT['rojos'],.7);put(fx,boom,TT['rojos'],.6);put(fx,golpe,TT['ustedes']+.25,.4);put(fx,golpe,TT['ustedes']+.6,.4)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));du=1-.4*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')
s=np.ones(N)
for a,b,g in(('propia','agarro',.3),('caigo7','ropa',.0),('dress','subir',.2),('repente','notumba',.05),('negocio','suena',.75),('suena','bueno',.0),('nombre','soybeto',.1),('silueta','otro',.0),('damas','perfect',.45),('digan','ferro',.1),('fuh','este',.0),('ahora','queda',.05)):s[int(TT[a]*SR):int(TT[b]*SR)]=g
s=np.convolve(s,np.ones(9600)/9600,'same');s[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix=v+mus*du*s*1.25+fx*.8;mix*=10**((-14-lu(mix))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
