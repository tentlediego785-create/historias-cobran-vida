# mezcla.py cap carpeta_sonidos : voces + musica + efectos, a -14 LUFS
import sys,os,subprocess,re,importlib;import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
C=importlib.import_module(sys.argv[1]);SO=sys.argv[2];O=os.environ['OBRA'];SR=48000;N=int(C.DUR*SR);P=C.PLANOS
def lee(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
def lu(x):return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run('ffmpeg -hide_banner -f f32le -ar 48000 -ac 2 -i - -af ebur128 -f null -'.split(),input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode())[-1])
def pon(b,x,t,g=1):
    i=int(max(0,t)*SR);n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
def fund(x,a,b):
    x=x.copy();n=int(a*SR);x[:n]*=np.linspace(0,1,n)[:,None];n=int(b*SR);x[-n:]*=np.linspace(1,0,n)[:,None];return x
voz=np.zeros((N,2));
for i,f in enumerate(C.F):
    x=lee(f'{O}/v{i:02}.mp3');x=x[int(f['corte']*SR):int((f['corte']+f['fin']-f['ini'])*SR)];x=fund(x,.008,.05);x=x*10**((-17-lu(np.pad(x,((0,SR),(0,0)))))/20)
    if f['q']!='narrador':  # eco leve de iglesia
        y=np.pad(x,((0,int(.5*SR)),(0,0)))
        for d,g in((.043,.12),(.071,.09),(.113,.07),(.19,.04)):n=int(d*SR);y[n:n+len(x)]+=x[:,::-1]*g
        x=y
    pon(voz,x,f['ini'])
mus=np.zeros((N,2));fx=np.zeros((N,2));S={n[:-4]:lee(f'{SO}/{n}') for n in os.listdir(SO)}
def m(n,a,b,des=0,g=-27):
    x=S[n][int(des*SR):int((des+b-a)*SR)];x=fund(x,.15,.35);pon(mus,x,a,10**((g-lu(x))/20))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),sys.argv[1]+'_son.py')).read())
r=np.sqrt(np.convolve((voz**2).mean(1),np.ones(4800)/4800,'same'));du=1-.5*np.minimum(1,r/.05);du=np.convolve(du,np.ones(9600)/9600,'same')[:,None]
x=voz+mus*du*1.5+fx;n=int(.3*SR);x[-n:]*=np.linspace(1,0,n)[:,None];g=-14-lu(x)
for _ in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000','-c:a','pcm_s24le',O+'/mezcla.wav'],input=(x*10**(g/20)).astype(np.float32).tobytes(),check=True)
    e=subprocess.run(['ffmpeg','-hide_banner','-i',O+'/mezcla.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);g+=-14-L
print(L,re.findall(r'Peak:\s+(\S+)',e))
