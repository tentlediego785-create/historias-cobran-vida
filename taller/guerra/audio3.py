# mezcla: voz + musica seria hecha por codigo + pocos efectos
import numpy as np,subprocess,re,json,sys
SR=48000;W=json.loads(re.search(r'const W=(\[.*?\]),SUB=',open('datos.js').read()).group(1));D=W[-1][2]+.38;N=int(D*SR);rg=np.random.default_rng(4)
def at(s,a=0): return next(w[1] for w in W if w[1]>=a-.02 and re.sub(r'[.,!?¡¿…:]','',w[0].lower())==s)
T=lambda d:np.arange(int(d*SR))/SR
def put(b,x,t,g):
    i=max(0,int(t*SR));n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
def lp(x,f):
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(q/f)**4),len(x))
hz=lambda n:440*2**((n-69)/12)
mus=np.zeros(N);BAR=3.2;AC=[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])]
def cuerda(f,d):
    t=T(d);x=sum(((f*c*t+p)%1)*2-1 for c,p in((.997,.1),(1,.4),(1.004,.8)));e=np.minimum(1,t/.9)*np.minimum(1,(d-t)/.9);return lp(x*e*(1+.05*np.sin(2*np.pi*5*t)),900)
def nota(f,d=1.1):
    t=T(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(3+k*1.6))/k**1.4 for k in(1,2,3,4))
pads=[sum(cuerda(hz(n),BAR+.9) for n in c)*.5+cuerda(hz(b),BAR+.9) for b,c in AC]
tim=np.sin(2*np.pi*(62*T(.9)+3*(1-np.exp(-T(.9)*18))))*np.exp(-T(.9)*6)
for i in range(int(D/BAR)+1):
    b,c=AC[i%4];put(mus,pads[i%4],i*BAR-.3 if i else 0,.09);put(mus,tim,i*BAR,.5)
    for j in range(8): put(mus,nota(hz([c[0],c[1],c[2],c[1]][j%4]+(12 if j%8>3 else 0))),i*BAR+j*BAR/8,.2 if j%2==0 else .14)
fx=np.zeros(N)
tono=lambda f,d,k:np.sin(2*np.pi*f*T(d))*np.exp(-T(d)*k)
def soplo(d):
    t=T(d);return lp(rg.normal(size=len(t)),2500)*np.sin(np.pi*t/d)**2
golpe=tono(80,.35,13)+.4*tono(160,.35,22);moneda=tono(2637,.5,9)+.6*tono(3520,.5,11);sello=golpe+.5*lp(rg.normal(size=len(T(.35))),1800)*np.exp(-T(.35)*30)
mecha=lp(rg.normal(size=len(T(2.0))),7000)*np.minimum(1,T(2.0)/.2)*.5
prensa=np.concatenate([tono(140,.16,30)+.3*tono(900,.16,60)]*1)
exec(open(sys.argv[1]).read())
fx=np.where(np.abs(fx)>1,np.sign(fx),fx)
def lu(x):
    e=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','1','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
v=np.frombuffer(subprocess.run('ffmpeg -v error -i voz.mp3 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,np.float32)
v=np.pad(v,(0,max(0,N-len(v))))[:N].astype(float)
v=v*10**((-16-lu(v))/20);mus*=10**((-33-lu(mus))/20)
n=2400;r=np.sqrt(np.convolve(v**2,np.ones(n)/n,'same'));duck=1-.4*np.minimum(1,r/.05);duck=np.convolve(duck,np.ones(9600)/9600,'same')
f=np.ones(N);f[-int(.6*SR):]=np.linspace(1,0,int(.6*SR));mix=v+mus*duck*f*1.35+fx
mix*=10**((-14.05-lu(np.column_stack([mix]).ravel()))/20)
for q in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000,pan=stereo|c0=c0|c1=c0','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    e=subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);print(L,re.findall(r'Peak:\s+(\S+)',e));mix*=10**((-14-L)/20)
