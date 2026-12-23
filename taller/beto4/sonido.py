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
for q in 'afmn':NIV[q]=lu(np.concatenate([lee(f"v/{s['id']}.wav") for s in D['seg'] if s['id'][0]==q]))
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
FUERA={'roberto','abreme','haunted'}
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
for n in('dormido','silencio','phew','corren','fantasmas','entra','mom','tapese','heroe','elegante','butmom','quien','repente','mirada','sorry','domingo','ustedes'):put(fx,soplo(.34),TT[n]-.17,.3)
for a in(TT['mira1']+.05,TT['mira1']+1.2,TT['p48']+.05,TT['p49']+.05):put(fx,tim(),a,.12);put(fx,vib,a,.3)
put(fx,tono(1200,.12,30),TT['silencio']+.02,.2);put(fx,boom,TT['silencio'],.3);put(fx,magia(.8),TT['phew']+1.,.25)
for a in(.10,.30,.50):put(fx,golpe,TT['toca']+a,1.2)
put(fx,golpe,TT['roberto'],.5);put(fx,golpe,TT['afuera'],.7);put(fx,boom,TT['afuera'],.6);put(fx,sm(tono(98,1.6,1.8),.7*tono(104,1.6,1.8)),TT['haunted'],.35)
for k in range(9):put(fx,paso(130+20*(k%2)),TT['corren']+.08+k*.24,.45)
put(fx,zas(.25),TT['yoescondo'],.5);put(fx,sm(tono(300,.12,20),tono(180,.2,18)),TT['cajagato']+.05,.5);put(fx,zas(.2),TT['cajagato']+.66,.5)
put(fx,chirrido(.7,240,420),TT['entra']-.45,.3);put(fx,golpe,TT['entra']+.25,.8);put(fx,boom,TT['entra']+.25,.4)
for k in range(5):put(fx,zas(.16),TT['dedo']+.05+k*.28,.3)
put(fx,error(),fin('n3')+.02,.10)
t=Tm(1.3);put(fx,np.sin(2*np.pi*np.cumsum(180+420*t/1.3+18*np.sin(2*np.pi*6*t))/SR)*np.sin(np.pi*t/1.3)**.7,TT['sale']+.6,.10)
put(fx,boom,TT['buu'],.7);put(fx,golpe,TT['buu']+.1,.6);t=np.arange(int(.9*SR))/SR
for k in range(3):put(fx,tono(4100,.07,40),TT['seria']+.02+k*.12,.10) # grillo
put(fx,zas(.4),TT['tapa']-.1,.8);put(fx,magia(.8),TT['blanket'],.3);put(fx,sum(np.pad(tono(f,.8,4),(int(i*.08*SR),0))[:int(.8*SR)] for i,f in enumerate((392,523,659,784))),TT['heroe'],.22)
for k in range(9):put(fx,zas(.17),TT['barre']+.02+k*.185,.55)
t=Tm(.86);put(fx,lp(rg.normal(size=len(t)),700)*(.5+.5*np.sin(2*np.pi*13*t))*np.sin(np.pi*t/.86)**.5,TT['frijoles'],.9)
t=Tm(.5)
for k in range(3):put(fx,rg.normal(size=len(t))*np.exp(-t*7)*np.minimum(1,t/.03)*.5,TT['plancha']+.1+k*.55,.12) # vapor
put(fx,magia(1.),TT['elegante']+.2,.35);put(fx,sm(tono(196,.5,5),np.pad(tono(147,.6,4),(int(.25*SR),0))),TT['pidio']+1.4,.25)
put(fx,golpe,TT['fuistes'],.6);put(fx,boom,TT['fuistes'],.4);put(fx,error(),fin('n6')+.03,.13)
for i,f in enumerate((330,311,294,262)):put(fx,tono(f,.5,5),TT['maestro']+2.7+i*.2,.10)
for i,(f,a) in enumerate(((523,0),(494,.55),(440,1.1),(392,1.65),(440,2.3),(494,2.85),(523,3.4),(659,4.0),(587,4.6),(523,5.2))): # cajita de musica: el reencuentro
    put(fx,sm(tono(f*2,1.6,2.6),.35*tono(f*4,1.,5),.3*tono(f,1.6,2.2)),TT['mirada']+a,.16)
put(fx,golpe,TT['wait'],.7);put(fx,magia(1.5),TT['abuelo'],.6);put(fx,golpe,TT['bro'],.4)
t=Tm(.25);put(fx,lp(rg.normal(size=len(t)),6000)*np.exp(-t*14),TT['cobre']+.05,.25);put(fx,sm(tono(1568,.5,6),np.pad(tono(2093,.7,5),(int(.09*SR),0))),TT['domingo']+.75,.22)
put(fx,golpe,TT['ustedes']+.25,.4);put(fx,golpe,TT['ustedes']+.6,.4)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));du=1-.4*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')
s=np.ones(N);s[int(TT['silencio']*SR):int(TT['phew']*SR)]=.05;s[int(TT['toca']*SR-.3*SR):int(TT['afuera']*SR)]=.05;s[int(TT['buu']*SR):int(TT['tapa']*SR)]=.06;s[int(TT['fuistes']*SR):int(TT['maestro']*SR)]=.15;s[int(TT['repente']*SR):int(TT['abuelo']*SR)]=.03;s=np.convolve(s,np.ones(9600)/9600,'same');s[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix=v+mus*du*s*1.25+fx*.8;mix*=10**((-14-lu(mix))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
