# mezcla: voces + musica (Sneaky Snitch) + efectos hechos por codigo
import numpy as np,subprocess,re
from tomas import *
SR=48000;N=int(TOT*SR);rg=np.random.default_rng(6);TT={x[1]:x[0] for x in T}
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
for q in 'ajcn':NIV[q]=lu(np.concatenate([lee(f"v/{s['id']}.wav") for s in D['seg'] if s['id'][0]==q]))
for s in D['seg']:
    x=lee(f"v/{s['id']}.wav")*10**((-16-NIV[s['id'][0]])/20)
    if s['id'][0]=='c': # eco de esqueleto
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
fue[:]=1;fue[int(TT['fiesta']*SR):int(TT['lugar']*SR)]=.25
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
for n in('cien','hola','coward','yo','stomach','cool','perdon','si','why','pena','oh','propina','meda','voy','ustedes'):put(fx,soplo(.34),TT[n]-.17,.3)
bell=sum(np.sin(2*np.pi*f*Tm(3.2))*np.exp(-Tm(3.2)*k)*g for f,k,g in((196,1.1,.6),(392,1.5,.35),(470,1.9,.3),(588,2.2,.25),(784,3.,.15)))
def hueso(f=900):return sm(tono(f,.10,48),.6*tono(f*2.71,.07,70),.35*lp(rg.normal(size=len(Tm(.04))),6000)*np.exp(-Tm(.04)*120))
def castanetas(t0,t1,p,g):
    k=0
    while t0+k*p<t1:put(fx,hueso([880,1040,1180,990][k%4]),t0+k*p,g*(1 if k%4==0 else .6));k+=1
def tierra(d):t=Tm(d);return lp(rg.normal(size=len(t)),260)*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.2)*(1+.5*np.sin(2*np.pi*9*t))*2.2
def pluck(f,d=1.2):
    n=int(SR/f);b=lp(rg.normal(size=n),5000);y=np.zeros(int(d*SR));y[:n]=b
    for i in range(n,len(y),n):
        m=min(n,len(y)-i);p=y[i-n:i];q=.5*(p+np.roll(p,1))*.992;y[i:i+m]=q[:m]
    return y/(np.abs(y).max()+1e-9)
for a in(0,1.15,2.3):put(fx,bell,TT['entrada']-.4+a,.30)
for k in range(4):put(fx,golpe,TT['cien']+.1+k*.16,.16)
put(fx,sm(tono(98,3.,.9),.7*tono(104,3.,.9)),TT['repente'],.30);put(fx,tierra(2.6),TT['tierra']-.4,.55)
for n in('mano1','mano2'):put(fx,golpe,TT[n]+.12,.9);put(fx,boom,TT[n]+.12,.5);put(fx,lp(rg.normal(size=len(Tm(.35))),1800)*np.exp(-Tm(.35)*12),TT[n]+.12,.6)
for k in range(3):put(fx,golpe,TT['salen']+.1+k*.12,.6);put(fx,hueso(700+k*150),TT['salen']+.35+k*.12,.35)
put(fx,boom,TT['salen']+.1,.7);put(fx,golpe,TT['everywhere'],.7);put(fx,golpe,TT['renuncio'],.6)
for k in range(12):put(fx,paso(120+20*(k%2)),TT['corre']+.02+k*.17,.6*max(.15,1-k*.08))
put(fx,zas(.4),TT['corre']+.05,.6);put(fx,boom,TT['quien'],.9);put(fx,sm(tono(98,3.,.9),.7*tono(104,3.,.9)),TT['quien'],.4)
for k in range(5):put(fx,hueso(520),TT['quien']+.3+k*.45,.22)
for k in range(9):put(fx,tono(70,.12,22),TT['yo']+.05+k*.28,.6)
fan=np.zeros(int(1.6*SR))
for a,fs_ in((0,(523,659,784)),(.16,(523,659,784)),(.32,(659,784,1047))):
    for f in fs_:y=sum(np.sin(2*np.pi*f*k*Tm(.7))/k for k in(1,2,3))*np.exp(-Tm(.7)*3.2);a_=int(a*SR);fan[a_:a_+len(y)]+=y[:len(fan)-a_]*.3
put(fx,lp(fan,3500),TT['fiesta'],.35);put(fx,magia(1.2),TT['fiesta'],.5);put(fx,clic,TT['fiesta'],.8)
# la fiesta: rasgueo de guitarra y castanetas de hueso
AC=[(196,247,294,392),(147,220,294,370),(165,247,330,392),(131,262,330,392)];t0,t1=TT['fiesta'],TT['caigo'];k=0;PL={f:pluck(f) for a in AC for f in a}
while t0+k*.25<t1:
    g=.085*(1.7 if TT['guitarra']<=t0+k*.25<TT['come'] else 1)
    if k%4 in(0,2,3):
        for i,f in enumerate(AC[k//8%4]):put(fx,PL[f],t0+k*.25+i*.012,g*(1 if k%4==0 else .6))
    k+=1
castanetas(t0,t1,.25,.10)
for k in range(4):put(fx,lp(rg.normal(size=len(Tm(.09))),2500)*np.exp(-Tm(.09)*45),TT['come']+1.7+k*.24,.6)
for k in range(2):
    for i in range(5):put(fx,hueso(1300-i*170),TT['cae']+.25+k*1.17+i*.09,.22)
    put(fx,plaf,TT['cae']+1.02+k*1.17,.45)
t=Tm(.45);put(fx,np.sin(2*np.pi*np.cumsum(900-600*t/.45)/SR)*np.sin(np.pi*t/.45),TT['caigo'],.16);put(fx,golpe,TT['caigo']+.42,1.2);put(fx,boom,TT['caigo']+.42,.6)
raya=lp(rg.normal(size=len(Tm(.35))),5000)*np.sin(2*np.pi*(9*Tm(.35)))*np.exp(-Tm(.35)*4);put(fx,raya,TT['caigo']+.40,.6)
for k in range(3):put(fx,tono(4100,.07,40),TT['enfrente']+.5+k*.13,.08);put(fx,tono(4100,.07,40),TT['grillos']+.05+k*.13,.12)
put(fx,error(),TT['embarazado']+1.05,.12);put(fx,golpe,TT['queembar'],.7);put(fx,boom,TT['queembar'],.6);put(fx,magia(.6),TT['si']+.7,.25)
put(fx,lp(fan,3500),TT['bebe'],.35);put(fx,magia(1.4),TT['bebe'],.6);castanetas(TT['bebe'],TT['lloran'],.125,.16)
for i,(f,a) in enumerate(((523,0),(659,.3),(784,.6),(1047,.95))):put(fx,sm(tono(f,1.2,2.8),.35*tono(f*2,1.,5)),TT['lloran']+a,.14)
for n in('flores','biberon'):put(fx,sm(tono(1047,.3,14),np.pad(tono(1568,.4,10),(int(.09*SR),0))),TT[n]+.05,.18)
put(fx,golpe,TT['abuela'],1.);put(fx,zas(.4),TT['abuela']-.15,.8)
for k in range(5):put(fx,paso(130),TT['abuela']+k*.09,.5)
put(fx,golpe,TT['mimama'],.8);put(fx,boom,TT['mimama'],.5)
t=Tm(1.5);put(fx,sum(np.sin(2*np.pi*np.cumsum(f*(1-.10*t/1.5))/SR) for f in(233,294,349))*np.exp(-t*1.6)*.4,TT['oh']+1.6,.22)
for i,f in enumerate((294,277,262,247)):put(fx,sum(np.sin(2*np.pi*f*k*Tm(.5))/k for k in(1,2,3))*np.sin(np.pi*Tm(.5)/.5)**.5,TT['pastel']+.1+i*.42,.10)
put(fx,sm(tono(1900,.6,8),.5*tono(3100,.5,10)),TT['pala']+.05,.25)
put(fx,boom,TT['lugar'],1.);put(fx,sm(tono(98,3.6,.7),.7*tono(104,3.6,.7)),TT['lugar'],.45);put(fx,bell,TT['lugar']+1.8,.3)
put(fx,golpe,TT['tumba'],.9);put(fx,boom,TT['tumba'],.8);put(fx,bell,TT['tumba'],.35)
put(fx,golpe,TT['ustedes']+.25,.4);put(fx,golpe,TT['ustedes']+.6,.4)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));du=1-.4*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')
s=np.ones(N)
for a,b,g in(('repente','renuncio',.10),('quien','fiesta',.0),('fiesta','caigo',.75),('caigo','perdon',.0),('grillos','si',.0),('lloran','abuela',.35),('oh','propina',.15),('lugar','voy',.05)):s[int((TT[a]+(.4 if a=='caigo' else 0))*SR):int(TT[b]*SR)]=g
s=np.convolve(s,np.ones(9600)/9600,'same');s[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix=v+mus*du*s*1.25+fx*.8;mix*=10**((-14-lu(mix))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
