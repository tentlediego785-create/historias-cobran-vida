import numpy as np,subprocess,re,json
CAP,MUS=re.search(r"CAP=(\d),MUS='([^']+)'",open('escenas.js').read()).groups();CAP=int(CAP)
SR=48000;src=open('datos.js').read();W=json.loads(re.search(r'const W=(\[.*?\]),SUB=',src).group(1))
D=W[-1][2]+.35;N=int(D*SR);fx=np.zeros(N);rg=np.random.default_rng(3)
def at(s,a): return next(w[1] for w in W if w[1]>=a and re.sub(r'[.,!?¡¿…:]','',w[0].lower())==s)
def put(x,t,g):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0 and i>=0: fx[i:i+n]+=x[:n]*g
T=lambda d:np.arange(int(d*SR))/SR
def tono(f,d,k): t=T(d);return np.sin(2*np.pi*f*t)*np.exp(-t*k)
def soplo(d): 
    t=T(d);x=rg.normal(size=len(t));x=np.convolve(x,np.ones(24)/24,'same')*3;return x*np.sin(np.pi*t/d)**2
def pop(): t=T(.12);return np.sin(2*np.pi*(300*t+2600*t*t))*np.exp(-t*30)
clic=np.concatenate([tono(2400,.03,150),tono(1300,.1,60)])
campana=tono(392,1.4,3)+.6*tono(784,1.4,4)+.3*tono(1175,1.4,6)
paso=tono(75,.18,28); gota=lambda:(lambda t:np.sin(2*np.pi*(900*t+3200*t*t))*np.exp(-t*28))(T(.16))
flash=np.concatenate([clic*.6,soplo(.12)*.5]);bajon=(lambda t:np.sin(2*np.pi*(320*t-120*t*t))*np.exp(-t*3))(T(.9))
trueno=(lambda t:np.convolve(np.random.default_rng(5).normal(size=len(t)),np.ones(160)/160,'same')*12*np.exp(-t*2.6))(T(1.4))
splash=(lambda t:np.convolve(np.random.default_rng(6).normal(size=len(t)),np.ones(8)/8,'same')*2*np.exp(-t*5))(T(.8))
golpe=tono(90,.3,14)+.4*tono(180,.3,25);boing=(lambda t:np.sin(2*np.pi*(180*t+60*np.sin(14*t)/14))*np.exp(-t*5))(T(.6));brillo=tono(1568,1.2,4)+.6*tono(2093,1.2,4)
CUES={2:[(soplo(.5),'robó',0,-.1,.12),(pop(),'aquí',8,-.05,.25),(brillo,'valiente',11,-.1,.05),(boing,'mentira',12,-.1,.2),(golpe,'toneladas',21,-.35,.5),(gota(),'marco',33,0,.2),(gota(),'goteando',34,-.05,.25),(splash,'hundieron',37,0,.12),(splash,'agua',38.9,-.05,.15),(pop(),'algo',45.7,0,.2),(brillo,'nahil',62,-.05,.05),(clic,'secreto',67,-.3,.3),(splash,'borrar',69,-.1,.12)],
3:[(golpe,'romper',3,-.3,.5),(clic,'tallaron',5,-.2,.3),(clic,'tallaron',5,.35,.3),(trueno,'bajo',11,-.2,.12),(boing,'pescado',24,-.05,.15),(brillo,'mejor',26,-.05,.05),(trueno,'corriendo',32,.4,.12),(brillo,'jaguar',35,-.1,.05),(golpe,'malo',40.9,0,.4),(splash,'tragará',42.9,-.1,.12),(clic,'puertita',45,-.1,.4),(brillo,'sí',55,.1,.06),(trueno,'cara',78.2,.1,.16),(golpe,'beto',78.7,-.15,.4)],
4:[(boing,'casi',7.4,0,.2),(pop(),'nariz',13,-.05,.25),(pop(),'barriga',14.8,-.05,.25),(brillo,'chisme',22,-.05,.05),(golpe,'mandar',28.7,.6,.3),(splash,'empezó',40.4,-.1,.12),(splash,'rodillas',44.7,0,.12),(pop(),'patitos',47.4,-.2,.25),(trueno,'rocas',52,.3,.12),(golpe,'moví',61.7,0,.4),(pop(),'cuídala',64.4,-.4,.2),(clic,'linterna',73.5,-.1,.35),(soplo(.6),'saltó',74.6,0,.12),(splash,'cuadro',76.3,.1,.2)],
5:[(splash,'saltó',0,.1,.2),(gota(),'chismosa',7,.3,.2),(trueno,'adentro',8,-.1,.14),(splash,'paró',14.6,-.1,.12),(boing,'vio',17,-.1,.15),(golpe,'romper',31.6,-.1,.5),(pop(),'suelo',41.5,0,.2),(brillo,'abrazó',47,0,.05),(clic,'luz',49.6,-.1,.35),(brillo,'seco',51.3,0,.05),(clic,'clic',61.9,-.25,.6),(brillo,'nahil',66.6,0,.04),(golpe,'ojos',75.4,-.45,.5)]}
for x,w,a0,d,g in CUES[CAP]: put(x,max(0,at(w,a0)+d),g)
put(pop(),at('sígueme',70),.25)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','fx.wav'],input=fx.astype(np.float32).tobytes(),check=True)
mus='/home/user/curiosidades-animadas/public/comun/musica/'+MUS
def lu(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-t',str(D),'-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
GV=-16-lu('voztot.wav');GM=-31-lu(mus)
g=f'[0]volume={GV:.2f}dB,apad,atrim=0:{D:.3f}[v0];[v0]asplit[v][k];[1]atrim=0:{D:.3f},aformat=channel_layouts=mono,volume={GM:.2f}dB,afade=t=in:d=0.05,afade=t=out:st={D-.6:.2f}:d=0.6[m0];[m0][k]sidechaincompress=threshold=0.05:ratio=3:release=300[m];[v][m][2]amix=3:normalize=0,aresample=48000'
subprocess.run(['ffmpeg','-v','error','-y','-i','voztot.wav','-stream_loop','-1','-i',mus,'-i','fx.wav','-filter_complex',g+'[o]','-map','[o]','-t',f'{D:.3f}','mix0.wav'],check=True)
G=-14-lu('mix0.wav')
subprocess.run(['ffmpeg','-v','error','-y','-i','mix0.wav','-af',f'volume={G+.2:.2f}dB,alimiter=limit=0.8:level=false','-ar','48000','-ac','2','mix.wav'],check=True);print('audio',D,GV,GM,G)
