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
for q in 'afd':NIV[q]=lu(np.concatenate([lee(f"v/{s['id']}.wav") for s in D['seg'] if s['id'][0]==q]))
for s in D['seg']:
    x=lee(f"v/{s['id']}.wav")*10**((-16-NIV[s['id'][0]])/20)
    if s['id'][0] in 'fd': # eco de fantasma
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
FUERA={'estacasa','atico','duena','corro'}
for x,f in zip(T,FIN):
    if x[1] in FUERA:fue[int(x[0]*SR):int(f*SR)]=1
fx+=grillo*np.convolve(fue,np.ones(4800)/4800,'same')*.012
goteo=np.zeros(N) # gotas del sotano
for k,a in enumerate(np.arange(TT['baja']+.3,TT['prende'],1.37)):put(goteo,tono(1250+170*(k%3),.12,45),a,.05)
fx+=goteo
def zas(d=.45):t=Tm(d);return lp(rg.normal(size=len(t)),2600)*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*17*t))
plaf=sm(lp(rg.normal(size=len(Tm(.12))),6500)*np.exp(-Tm(.12)*55)*1.6,tono(210,.18,28)*.8)
def paso(f=95):return sm(tono(f,.16,26),.25*lp(rg.normal(size=len(Tm(.1))),900)*np.exp(-Tm(.1)*50))
clic=lp(rg.normal(size=len(Tm(.03))),7000)*np.exp(-Tm(.03)*160)
for n in('llave','recuerdo','huele','dondechuy','cuenta','pidio','propio','comen','gracias','duena','suena','estacasa','arriba','subo','ustedes'):put(fx,soplo(.34),TT[n]-.17,.3)
for a in(W('a1','toca'),W('a1','toca')+.3,W('a1','toca')+.6):put(fx,golpe,a,.8)
put(fx,magia(.7),TT['llave'],.35);put(fx,chirrido(1.1,230,430),TT['abrepuerta']+.05,.32);put(fx,boom,TT['baja']-.1,.3)
for k in range(6):put(fx,paso(90+8*(k%2)),TT['baja']+.25+k*.57,.4)
for k in range(2):put(fx,paso(100),TT['pies']+.25+k*.57,.6)
put(fx,sm(tono(98,1.5,2),.6*tono(104,1.5,2)),TT['ojos']+1.35,.35)
for n in('lola1','susto','muerto'):put(fx,golpe,TT[n],.5)
put(fx,boom,TT['lola1'],.4);put(fx,sm(tono(196,.3,8),np.pad(tono(147,.4,6),(int(.2*SR),0))),fin('a6')+.02,.25)
put(fx,golpe,TT['cerro']+.88,1.1);put(fx,boom,TT['cerro']+.88,.45);put(fx,chirrido(.5,420,300),TT['cerro']+.4,.2)
put(fx,clic,TT['prende']+.42,.5);put(fx,magia(1.6),TT['quesos'],.45)
put(fx,golpe,TT['grita'],.35);t=Tm(.8);put(fx,np.sin(2*np.pi*np.cumsum(1500-1250*t/.8)/SR)*np.sin(np.pi*t/.8)**.7,TT['regresa']+.02,.13);put(fx,golpe,TT['regresa']+.9,.35)
s_=W('a10','sale');put(fx,zas(),s_-.05,.7);put(fx,zas(.5),TT['agacha']+.12,.7);put(fx,zas(.4),TT['pega']-.02,.5);put(fx,plaf,W('a10','me')+.12,1.5)
put(fx,sm(tono(330,.3,7),np.pad(tono(262,.3,7),(int(.22*SR),0)),np.pad(tono(208,.6,4),(int(.44*SR),0))),TT['nohice']+.1,.13)
put(fx,sm(tono(150,.3,14),.5*lp(rg.normal(size=len(Tm(.25))),1100)*np.exp(-Tm(.25)*18)),TT['pone']+1.3,.6)
put(fx,magia(),TT['brillan'],.7);put(fx,magia(1.6),TT['gracias'],.3)
not_=sm(tono(1318,.18,14),np.pad(tono(1760,.3,12),(int(.1*SR),0)))
put(fx,not_,W('a12','and')+.02,.35);put(fx,not_,W('a12','me')-.28,.3)
put(fx,boom,TT['cel2'],.35);put(fx,clic,TT['atico']+.3,.5);put(fx,clic,TT['atico']+.83,.5);put(fx,boom,TT['atico']+.95,.7)
for k in range(4):put(fx,paso(62),TT['atico']+1.0+k*.62,.75) # alguien camina arriba
put(fx,chirrido(.9,200,260),TT['escalera']+.5,.16)
for k in range(5):put(fx,paso(140),TT['corro']+.1+k*.19,.4)
put(fx,golpe,TT['ustedes']+.25,.4);put(fx,golpe,TT['ustedes']+.6,.4)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));du=1-.4*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')
s=np.ones(N);s[int(TT['baja']*SR):int(TT['ojos']*SR)]=.6;s[int(TT['ojos']*SR):int(TT['lola1']*SR)]=.05;s[int(TT['cel2']*SR):int(TT['corro']*SR)]=.12;s=np.convolve(s,np.ones(9600)/9600,'same');s[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix=v+mus*du*s*1.25+fx*.8;mix*=10**((-14-lu(mix))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
