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
for q in 'ajf':NIV[q]=lu(np.concatenate([lee(f"v/{s['id']}.wav") for s in D['seg'] if s['id'][0]==q]))
for s in D['seg']:
    x=lee(f"v/{s['id']}.wav")*10**((-16-NIV[s['id'][0]])/20)
    if s['id'][0]=='f': # eco de fantasma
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
FUERA={'casa','nadie','moto','reja','normal','timbre','nada','timbre2','luz','abre','miedo','renta','motofin'}
for x,f in zip(T,FIN):
    if x[1] in FUERA:fue[int(x[0]*SR):int(f*SR)]=1
fx+=grillo*np.convolve(fue,np.ones(4800)/4800,'same')*.012
for n in('casa','jefe','moto','reja','abre','entra','flota','pedi','abrecaja','oye','quehago','motofin'):put(fx,soplo(.34),TT[n]-.17,.35)
put(fx,sm(tono(1318,.18,14),np.pad(tono(1760,.3,12),(int(.1*SR),0))),TT['cel']-.02,.3)
for n in('nadie','luz','voz'):put(fx,boom,TT[n]+(.95 if n=='luz' else 0),.34)
put(fx,motor(FIN[7]-TT['moto']+.4),TT['moto']-.1,.22);put(fx,chirrido(1.8),TT['reja']+.2,.28);put(fx,chirrido(2.0,240,420),TT['abre']+.15,.28)
for n in('timbre','timbre2'):put(fx,ding,TT[n]+.38,.22);put(fx,dong,TT[n]+.80,.22)
put(fx,golpe,TT['jefe'],.3);put(fx,tono(2637,.5,9)+.6*tono(3520,.5,11),TT['billete']+.1,.16)
for n in('grito1','grito2','grito3'):put(fx,golpe,TT[n],.55)
put(fx,sm(tono(196,.3,8),np.pad(tono(147,.4,6),(int(.2*SR),0))),TT['nosabo']+1.75,.22);put(fx,golpe,TT['nose'],.4)
put(fx,magia(),TT['brilla'],.7);put(fx,magia(1.0),TT['llave'],.6);put(fx,boom,TT['nunca'],.4)
for a in(W('a13','toca'),W('a13','toca')+.3,W('a13','toca')+.6):put(fx,golpe,a,.38)
z=fin('a13')
for a in(z+.08,z+.34,z+.6):put(fx,golpe,a,1.0)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));du=1-.4*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')
s=np.ones(N);i0,i1=int((TT['tocan'])*SR),int(TT['quehago']*SR);s[i0:i1]=.12;s=np.convolve(s,np.ones(9600)/9600,'same');s[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix=v+mus*du*s*1.25+fx*.8;mix*=10**((-14-lu(mix))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
