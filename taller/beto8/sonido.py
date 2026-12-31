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
    if s['id']=='n6': # mama por telefono
        F=np.fft.rfft(x);f_=np.fft.rfftfreq(len(x),1/SR);y=np.fft.irfft(F*(1/(1+(300/np.maximum(f_,1))**6))*(1/(1+(3400/np.maximum(f_,1))**-8)),len(x));y=np.tanh(y*5)/5;x=y*np.sqrt((x**2).mean()/max((y**2).mean(),1e-12))*.95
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
for n in('dosbetos','original','prueba','lasdoce','easy','eggs','nohuevos','wait','permitame','presumido','comeuva','comehuevo','otro','nopuedo','sedice','querida','muybonito','quita','disculpe','agacha','bueno','mijo','andas','corro'):put(fx,soplo(.34),TT[n]-.17,.28)
bell=sum(np.sin(2*np.pi*f*Tm(3.2))*np.exp(-Tm(3.2)*k)*g for f,k,g in((196,1.1,.6),(392,1.5,.35),(470,1.9,.3),(588,2.2,.25),(784,3.,.15)))
def hueso(f=900):return sm(tono(f,.10,48),.6*tono(f*2.71,.07,70),.35*lp(rg.normal(size=len(Tm(.04))),6000)*np.exp(-Tm(.04)*120))
def pluck(f,d=1.2):
    n=int(SR/f);b=lp(rg.normal(size=n),5000);y=np.zeros(int(d*SR));y[:n]=b
    for i in range(n,len(y),n):
        m=min(n,len(y)-i);p=y[i-n:i];q=.5*(p+np.roll(p,1))*.992;y[i:i+m]=q[:m]
    return y/(np.abs(y).max()+1e-9)
def ring(d=.9):t=Tm(d);return (np.sin(2*np.pi*1180*t)+.7*np.sin(2*np.pi*1490*t)+.4*np.sin(2*np.pi*2960*t))*(.35+.65*np.clip(np.sin(2*np.pi*22*t)*3,0,1))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.12)
tenso=lambda d=3.:sm(tono(98,d,.9),.7*tono(104,d,.9))
fan=np.zeros(int(1.6*SR))
for a,fs_ in((0,(523,659,784)),(.16,(523,659,784)),(.32,(659,784,1047))):
    for f in fs_:y=sum(np.sin(2*np.pi*f*k*Tm(.7))/k for k in(1,2,3))*np.exp(-Tm(.7)*3.2);a_=int(a*SR);fan[a_:a_+len(y)]+=y[:len(fan)-a_]*.3
crac=sm(lp(rg.normal(size=len(Tm(.16))),7000)*np.exp(-Tm(.16)*34)*1.4,tono(900,.06,60))
def cohete(): # fuego artificial: silbido, estallido y chispas
    x=np.zeros(int(2.1*SR));t=Tm(.55);x[:len(t)]+=np.sin(2*np.pi*np.cumsum(700+1500*t/.55)/SR)*np.sin(np.pi*t/.55)*.22;k=int(.55*SR);y=lp(rg.normal(size=len(Tm(1.))),1300)*np.exp(-Tm(1.)*7)*1.5;x[k:k+len(y)]+=y
    for _ in range(26):k=int((.65+1.2*rg.random())*SR);y=lp(rg.normal(size=len(Tm(.03))),8000)*np.exp(-Tm(.03)*130);x[k:k+len(y)]+=y*.5
    return x
ola=lambda:lp(rg.normal(size=len(Tm(1.6))),1500)*np.sin(np.pi*Tm(1.6)/1.6)**.7*(.6+.4*np.sin(2*np.pi*6*Tm(1.6)))
tic=sm(tono(1900,.05,90),lp(rg.normal(size=len(Tm(.02))),6000)*np.exp(-Tm(.02)*200)*.8)
put(fx,bell,0,.2);put(fx,tenso(),TT['dosbetos'],.22)
put(fx,lp(fan,3500),TT['newyear'],.34);put(fx,magia(.9),TT['newyear'],.4);put(fx,tenso(2.),TT['soloqueda'],.4);put(fx,golpe,TT['soloqueda'],.8);put(fx,bell,TT['traigan'],.28);put(fx,boom,TT['traigan'],.4)
for k in range(6):put(fx,paso(),TT['traigo']+k*.17,.5)
put(fx,magia(.7),TT['huevos'],.4);put(fx,error(),TT['risa']+.05,.11)
for k in range(9):put(fx,hueso([880,1040,1180,990][k%4]),TT['risa']+.3+k*.13,.10)
put(fx,ding,TT['wait']+1.,.10)
for i,(f,a) in enumerate(((523,0),(659,.14),(784,.28),(1047,.42),(1319,.56))):put(fx,pluck(f,1.6),TT['permitame']+.1+a,.10);put(fx,pluck(f*1.5,1.6),TT['uvas']+.2+a,.09)
put(fx,magia(1.),TT['uvas']+1.,.3)
def campana(t,g=.5):put(fx,bell,t,g);put(fx,golpe,t,g*.6)
campana(TT['reloj']+.05,.55);campana(TT['otro']+.05,.4);campana(TT['otro']+1.2,.4)
k=0
while TT['reloj']+k*.5<TT['tres']:put(fx,tic,TT['reloj']+k*.5,.22);k+=1
put(fx,tono(620,.10,30),TT['comeuva']+.72,.25);put(fx,magia(.4),TT['comeuva']+.75,.2)
for a in(.05,.36,.62,.9):put(fx,crac,TT['shell']+a,.55)
for a in(.35,.98,1.6):put(fx,crac,TT['otro']+a,.35)
put(fx,error(),TT['nopuedo']+.9,.10)
for n in('tres','dos','uno'):put(fx,golpe,TT[n],1.);put(fx,bell,TT[n],.3)
put(fx,lp(fan,3500),TT['feliz']+.05,.42);put(fx,ola(),TT['feliz'],.45)
for a,g in((-.35,.55),(.1,.5),(.6,.4)):put(fx,cohete(),TT['feliz']+a,g)
for k in range(3):put(fx,tono(4100,.07,40),TT['grillos']+.1+k*.13,.14);put(fx,tono(4100,.07,40),TT['grillos']+.55+k*.1,.10)
put(fx,golpe,TT['ano'],1.);put(fx,boom,TT['ano'],.6)
for i,(f,a) in enumerate(((523,0),(659,.2),(784,.4),(1047,.6))):put(fx,pluck(f,1.6),TT['querida']+.1+a,.10)
put(fx,tenso(2.),TT['muybonito']+1.1,.3);put(fx,boom,TT['falta'],1.);put(fx,tenso(4.),TT['falta'],.5);put(fx,bell,TT['falta']+1.3,.35)
for k in range(5):put(fx,tono(62,.16,16),TT['ohno']+.05+k*.5,.7);put(fx,tono(58,.14,18),TT['ohno']+.21+k*.5,.5)
put(fx,plaf,TT['quita']+.55,.4);put(fx,magia(.6),TT['quita']+.95,.35);put(fx,ding,TT['quita']+.95,.12)
put(fx,zas(.4),TT['agacho']+.3,.5);put(fx,zas(.55),TT['agacho']+1.0,1.1)
for k in range(5):put(fx,zas(.24),TT['vuela']+k*.22,.8)
put(fx,plaf,TT['pega']+.2,1.6);put(fx,golpe,TT['pega']+.2,1.3);put(fx,boom,TT['pega']+.2,.7)
for i,(f,a) in enumerate(((1568,0),(1319,.12),(1760,.24),(1319,.36))):put(fx,tono(f,.25,9),TT['pega']+.34+a,.07)
put(fx,lp(rg.normal(size=len(Tm(1.1))),1800)*np.exp(-Tm(1.1)*4.5),TT['puff']+.22,1.1);put(fx,boom,TT['puff']+.22,.6);put(fx,magia(1.),TT['puff']+.3,.3);put(fx,paso(130),TT['puff']+1.15,.5)
put(fx,lp(fan,3500),TT['este'],.38);put(fx,magia(.8),TT['este'],.4);put(fx,lp(fan,3500),TT['unico'],.36);put(fx,cohete(),TT['unico']-.3,.4);put(fx,ola(),TT['gane'],.3)
put(fx,ring(.62),TT['suena']+.02,.13);put(fx,ring(.5),TT['suena']+.85,.13);put(fx,clic,TT['bueno']+.03,1.)
put(fx,golpe,TT['encasa']+.5,.6);put(fx,tenso(3.),TT['encasa']+.4,.35);put(fx,boom,TT['andas']+.5,.5)
for k in range(6):put(fx,tono(62,.16,16),TT['bro']+.05+k*.45,.7);put(fx,tono(58,.14,18),TT['bro']+.2+k*.45,.5)
put(fx,boom,TT['ella'],.7);put(fx,tenso(4.),TT['ella'],.45);put(fx,bell,TT['quepasa'],.3);put(fx,golpe,TT['rojos'],1.1);put(fx,boom,TT['rojos'],1.)
put(fx,golpe,TT['ojos'],.9);put(fx,golpe,TT['corro'],.5);put(fx,golpe,TT['ustedes']+.25,.4);put(fx,golpe,TT['ustedes']+.6,.4)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));du=1-.4*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')
s=np.ones(N)
for a,b,g in(('soloqueda','easy',.35),('reloj','comeuva',.3),('tres','feliz',.1),('grillos','ano',.0),('muybonito','ohno',.1),('ohno','quita',.0),('agacho','disculpe',.3),('disculpe','vuela',.5),('vuela','pum',.0),('suena','mijo',.0),('mijo','encasa',.4),('encasa','ojos',.0)):s[int(TT[a]*SR):int(TT[b]*SR)]=g
s=np.convolve(s,np.ones(9600)/9600,'same');s[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix=v+mus*du*s*1.25+fx*.8;mix*=10**((-14-lu(mix))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
