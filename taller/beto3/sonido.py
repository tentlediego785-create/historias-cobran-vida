# mezcla: voces + musica (Sneaky Snitch) + efectos hechos por codigo
import numpy as np,subprocess,re
from tomas import *
SR=48000;N=int(TOT*SR);rg=np.random.default_rng(4);TT={x[1]:x[0] for x in T}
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
for q in 'am':NIV[q]=lu(np.concatenate([lee(f"v/{s['id']}.wav") for s in D['seg'] if s['id'][0]==q]))
for s in D['seg']:
    x=lee(f"v/{s['id']}.wav")*10**((-16-NIV[s['id'][0]])/20)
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
FUERA=set()
for x,f in zip(T,FIN):
    if x[1] in FUERA:fue[int(x[0]*SR):int(f*SR)]=1
fx+=grillo*np.convolve(fue,np.ones(4800)/4800,'same')*.012
def zas(d=.45):t=Tm(d);return lp(rg.normal(size=len(t)),2600)*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*17*t))
plaf=sm(lp(rg.normal(size=len(Tm(.12))),6500)*np.exp(-Tm(.12)*55)*1.6,tono(210,.18,28)*.8)
def paso(f=95):return sm(tono(f,.16,26),.25*lp(rg.normal(size=len(Tm(.1))),900)*np.exp(-Tm(.1)*50))
clic=lp(rg.normal(size=len(Tm(.03))),7000)*np.exp(-Tm(.03)*160)
for n in('otravez','cajas','telas','escoba','nodevil','habla','soymichi','rentaban','but','sera','sin','easy','wait','bien','deal','vivo','oye','nopedi','miran','suena','contesto','ustedes'):put(fx,soplo(.34),TT[n]-.17,.3)
vie=lp(rg.normal(size=N),420)*(.6+.4*np.sin(2*np.pi*.17*np.arange(N)/SR));put(fx,vie[:int((TT['gato']-TT['escalon'])*SR)],TT['escalon'],.5) # viento
put(fx,golpe,TT['escalera']-.02,.35)
for k in range(3):put(fx,paso(62),TT['escalera']+.15+k*.45,.6)
for k in range(3):put(fx,paso(100),TT['escalon']+.3+k*.95,.5)
s_=W('a2','creak');put(fx,chirrido(.55,240,330),s_+.1,.35);put(fx,chirrido(1.2,210,420),TT['puerta']+.95,.33)
put(fx,boom,TT['sombra'],.35);put(fx,boom,TT['horns'],.6);put(fx,golpe,TT['horns'],.7);put(fx,golpe,TT['devil'],.6);put(fx,zas(.35),TT['escoba']+.05,.6)
for k in range(4):put(fx,zas(.28),TT['cuidado']-.02+k*.24,.6)
put(fx,zas(.3),TT['karate'],.6);put(fx,golpe,TT['karate']+.8,.8);put(fx,sm(tono(196,.3,8),np.pad(tono(147,.4,6),(int(.2*SR),0))),fin('m1')+.02,.25)
put(fx,clic,TT['gato'],.6);put(fx,magia(.8),TT['gato'],.6);put(fx,zas(.2),TT['corbata']+.3,.3);put(fx,magia(1.2),TT['rentaban'],.25)
def error():return sm(lp(np.sign(tono(160,.28,1)),1500),np.pad(lp(np.sign(tono(120,.5,2)),1500),(int(.3*SR),0)))
put(fx,error(),TT['perdiste']+.02,.14);t=np.arange(int((TT['bien']-TT['concentra'])*SR))/SR
for k in range(int((TT['bien']-TT['concentra'])/.5)):put(fx,tono((900,700)[k%2],.05,70),TT['concentra']+k*.5,.22) # reloj
put(fx,sum(np.pad(tono(f,.9,4),(int(i*.09*SR),0))[:int(.9*SR)] for i,f in enumerate((523,659,784,1047))),TT['bien']-.28,.22)
for k in range(8):put(fx,lp(rg.normal(size=len(Tm(.05))),4000)*np.exp(-Tm(.05)*90),TT['bien']+.1+k*.24,.4)
put(fx,magia(1.2),TT['yes'],.4);put(fx,error(),TT['suspira']+.35,.14)
for k in range(5):put(fx,lp(rg.normal(size=len(Tm(.06))),2500)*np.exp(-Tm(.06)*60),TT['come']+.1+k*.33,.5)
put(fx,sm(tono(300,.12,20),tono(180,.2,18)),TT['tuna']+.15,.5);put(fx,boom,TT['quien'],.4);put(fx,golpe,TT['miran'],.3)
def tim():
    x=np.zeros(int(.9*SR))
    for k in range(2):
        for i,f in enumerate((988,1319,1175,1568)):y=tono(f,.16,12);a=int((k*.4+i*.085)*SR);x[a:a+len(y)]+=y
    return x
vib=np.sign(np.sin(2*np.pi*150*Tm(.5)));vib=lp(vib,500)*.25
for a in(TT['suena']+.05,TT['suena']+1.1,TT['suena']+2.1,TT['missed']+.35,TT['missed']+1.3,TT['cuatro']+.05,TT['contesto']-.05,TT['ustedes']+.2,TT['ustedes']+1.25):put(fx,tim(),a,.12);put(fx,vib,a,.3)
put(fx,boom,TT['mama']-.02,.8);put(fx,golpe,TT['mama'],.9);put(fx,sm(tono(98,1.8,1.6),.7*tono(104,1.8,1.6)),TT['mama']+.1,.35)
t=Tm(.7);put(fx,lp(rg.normal(size=len(t)),700)*np.sin(np.pi*t/.7)**2*(.5+.5*np.sign(np.sin(2*np.pi*28*t))),TT['dormido']+.1,.9)
put(fx,golpe,TT['ustedes']+.25,.4);put(fx,golpe,TT['ustedes']+.6,.4)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));du=1-.4*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')
s=np.ones(N);s[int(TT['sombra']*SR):int(TT['devil']*SR)]=.08;s[int(TT['sedice']*SR):int(TT['abreojos']*SR)]=.1;s[int(TT['perdiste']*SR):int(TT['wait']*SR)]=.1;s[int(TT['concentra']*SR):int(TT['bien']*SR)]=.12;s[int(TT['suspira']*SR):int(TT['deal']*SR)]=.15;s[int(TT['miran']*SR):int(TT['ustedes']*SR)]=.15;s=np.convolve(s,np.ones(9600)/9600,'same');s[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix=v+mus*du*s*1.25+fx*.8;mix*=10**((-14-lu(mix))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
