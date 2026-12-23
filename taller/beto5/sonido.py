# mezcla: voces + musica (Sneaky Snitch) + efectos hechos por codigo
import numpy as np,subprocess,re
from tomas import *
SR=48000;N=int(TOT*SR);rg=np.random.default_rng(5);TT={x[1]:x[0] for x in T}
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
for q in 'afjmnd':NIV[q]=lu(np.concatenate([lee(f"v/{s['id']}.wav") for s in D['seg'] if s['id'][0]==q]))
for s in D['seg']:
    x=lee(f"v/{s['id']}.wav")*10**((-16-NIV[s['id'][0]])/20)
    if s['id'][0] in'fd': # eco de fantasma
        y=np.pad(x,(0,int(.5*SR)))
        for d,g in((.045,.28),(.09,.2),(.16,.13),(.24,.08)):k=int(d*SR);y[k:k+len(x)]+=lp(x,2600)*g
        x=y*.92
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
FUERA={'dosmil','comi','reparte','panteon','quien'}
for x,f in zip(T,FIN):
    if x[1] in FUERA:fue[int(x[0]*SR):int(f*SR)]=1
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
for n in('abuelo','toma1','thank','repente','sorry','risa','respeto','mira','este','estabien','hambre','boss','pedido','easy','medianoche','voy','ustedes'):put(fx,soplo(.34),TT[n]-.17,.3)
moneda=sm(tono(2489,.9,5),.6*tono(3951,.8,6),.3*tono(5274,.5,9))
put(fx,magia(.8),TT['abuelo'],.35);put(fx,moneda,TT['toma1']+.15,.22);put(fx,soplo(.3,4000),TT['peso']-.1,.4);put(fx,moneda,TT['peso']+.18,.3)
put(fx,sm(tono(196,.5,5),np.pad(tono(147,.6,4),(int(.25*SR),0))),TT['thank']+.5,.22)
for a in(.12,.62,1.12):put(fx,golpe,TT['patea']+a,1.3)
put(fx,golpe,TT['esboss'],1.2);put(fx,boom,TT['esboss']+.02,.8);put(fx,golpe,TT['grita'],.5)
for k in range(3):put(fx,golpe,TT['noche']+.1+k*.35,.18)
t=Tm(.8);whoo=np.sin(2*np.pi*np.cumsum(180+420*t/.8+18*np.sin(2*np.pi*6*t))/SR)*np.sin(np.pi*t/.8)**.7
put(fx,whoo,TT['saleabu'],.16);put(fx,boom,TT['saleabu']+.1,.35);put(fx,whoo,TT['salelola'],.16);put(fx,boom,TT['salelola']+.1,.35);put(fx,zas(.3),TT['salegato'],.5);put(fx,sm(tono(300,.12,20),tono(180,.2,18)),TT['salegato']+.05,.4)
for k in range(3):put(fx,tono(4100,.07,40),TT['nothing']+.35+k*.12,.10)
put(fx,sm(tono(98,2.6,1.),.7*tono(104,2.6,1.)),TT['mira']+.3,.3);t=Tm(1.1);put(fx,np.sin(2*np.pi*np.cumsum(120+500*(t/1.1)**2)/SR)*(t/1.1)*.6,TT['red'],.16);put(fx,rg.normal(size=len(t))*(t/1.1)**2*.4,TT['red']+.05,.12)
put(fx,golpe,TT['conozco'],.7);put(fx,boom,TT['conozco'],.5);put(fx,zas(.5),TT['dosmil']-.25,.5);put(fx,magia(1.),TT['dosmil'],.3)
put(fx,golpe,TT['what'],.8);put(fx,boom,TT['what'],.6);put(fx,sum(tono(f,1.4,2.2) for f in(147,175,208,247)),TT['gasp'],.20)
for a,g in((0,.5),(.95,.7),(1.65,.9)):put(fx,boom,TT['donde']+a,g)
for k in range(8):put(fx,tono(70,.12,22),TT['este']+.1+k*.36,.6)
put(fx,error(),TT['nosabo']+.95,.14);put(fx,golpe,TT['sedice'],.7);put(fx,golpe,TT['sedice']+.95,.9);put(fx,boom,TT['sedice']+.95,.6)
for k in range(2):put(fx,tono(4100,.07,40),TT['pasmo']+.1+k*.13,.08)
fan=np.zeros(int(1.6*SR))
for a,fs_ in((0,(523,659,784)),(.16,(523,659,784)),(.32,(659,784,1047))):
    for f in fs_:y=sum(np.sin(2*np.pi*f*k*Tm(.7))/k for k in(1,2,3))*np.exp(-Tm(.7)*3.2);a_=int(a*SR);fan[a_:a_+len(y)]+=y[:len(fan)-a_]*.3
put(fx,magia(1.),TT['lodije']+1.,.4);put(fx,lp(fan,3500),TT['bien'],.35);put(fx,magia(1.4),TT['bien'],.6)
for i,(f,a) in enumerate(((523,0),(659,.3),(784,.6),(1047,.95))):put(fx,sm(tono(f,1.2,2.8),.35*tono(f*2,1.,5)),TT['orgullo']+a,.14)
for k in range(46):put(fx,lp(rg.normal(size=len(Tm(.05))),5000)*np.exp(-Tm(.05)*90),TT['aplaude']+.05+rg.random()*1.75,.35) # aplausos
put(fx,zas(.5),TT['comi']-.25,.5)
for k in range(4):put(fx,lp(rg.normal(size=len(Tm(.09))),2500)*np.exp(-Tm(.09)*45),TT['comi']+.12+k*.33,.6) # mordidas
put(fx,golpe,TT['veinte'],.8);put(fx,boom,TT['veinte'],.6);put(fx,zas(.25),TT['lolachan']+.35,.8);put(fx,golpe,TT['lolachan']+.6,.35);put(fx,zas(.25),TT['mamachan']+.35,.8);put(fx,golpe,TT['mamachan']+.6,.35);put(fx,golpe,TT['doble'],.7);put(fx,boom,TT['doble'],.5)
for k in range(8):put(fx,paso(130+20*(k%2)),TT['corre']+.02+k*.12,.55)
put(fx,zas(.3),TT['corre']+.45,.9);put(fx,plaf,TT['corre']+.80,1.);put(fx,plaf,TT['boss']-.02,1.)
put(fx,lp(fan,3500),TT['boss']+.1,.22);put(fx,motor(1.9),TT['reparte']-.1,.55);put(fx,tim(),TT['pedido']+.05,.12);put(fx,soplo(.2,6000),TT['ticket']-.05,.4)
bell=sum(np.sin(2*np.pi*f*Tm(3.2))*np.exp(-Tm(3.2)*k)*g for f,k,g in((196,1.1,.6),(392,1.5,.35),(470,1.9,.3),(588,2.2,.25),(784,3.,.15)))
for a in(0,1.15):put(fx,bell,TT['panteon']+a,.35)
put(fx,sm(tono(98,3.,.9),.7*tono(104,3.,.9)),TT['quien'],.35);put(fx,bell,TT['quien'],.25)
for k in range(12):put(fx,tono(900+60*(k*5%7),.07,45),TT['quien']+.2+k*.13,.09)
put(fx,golpe,TT['ustedes']+.25,.4);put(fx,golpe,TT['ustedes']+.6,.4)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));du=1-.4*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')
s=np.ones(N)
for a,b,g in(('patea','grita',.05),('mira','conozco',.15),('what','este',.1),('sedice','lodije',.0),('lodije','bien',.05),('orgullo','estabien',.3),('panteon','voy',.08)):s[int((TT[a]+(.9 if a=='sedice' else 0))*SR):int(TT[b]*SR)]=g
s=np.convolve(s,np.ones(9600)/9600,'same');s[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix=v+mus*du*s*1.25+fx*.8;mix*=10**((-14-lu(mix))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
