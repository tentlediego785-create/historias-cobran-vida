# redobla.py capN carpeta_escenas_viejas salida [segundos...] : sin gastar creditos, hace un capitulo con tomas ya generadas y dialogo nuevo.
# capN_tomas.json: por frase, {"t":"v8/6","de":seg,"a":seg, opcional "ze":zoom,"cx","cy","esp":1 espejo,"noche":0-1,"naranja":[de,a] 0-1,"foto":1, "p":segundo de entrada dentro de la frase}
# Los labios: la toma habla con su propio audio, asi que se busca el ritmo de cuadros en que ese audio sube y baja igual que la voz nueva (DTW).
import sys,json,os,subprocess;import numpy as np,cv2
N,V,B=sys.argv[1:4];MU=[float(x) for x in sys.argv[4:]];A=os.path.dirname(os.path.abspath(__file__));O=os.environ['OBRA']+'/';T=json.load(open(O+'tiempos.json'));F=T['frases'];TO=json.load(open(f'{A}/{N}_tomas.json'));FPS=24;W,H=1080,1920
os.makedirs(B,exist_ok=True)
def env(f,desde=0,dur=None):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(desde),'-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//1000;e=np.sqrt((x[:n*1000].reshape(n,1000)**2).mean(1));return np.clip(e/(np.percentile(e,93)+1e-6),0,1)**.6
def cuadros(f):
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=24','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;return np.frombuffer(p,np.uint8).reshape(-1,1728,992,3)
def ritmo(a,b):  # para cada cuadro de la voz, cuadro de la toma: pasos 0,1,2; nunca dos ceros seguidos
    n,m=len(a),len(b);pen=.12;D=np.full((n,m,2),1e9);R=np.zeros((n,m,2),int);D[0,:,1]=abs(a[0]-b)+.002*np.arange(m)
    for i in range(1,n):
        c=abs(a[i]-b)
        for j in range(m):
            k=[(D[i-1,j,1]+pen*1.6,(j,1))]
            D[i,j,0]=c[j]+k[0][0];R[i,j,0]=j*2+1
            best=(1e9,0)
            for s,pe in((1,0),(2,pen)):
                if j>=s:
                    for q in(0,1):
                        v=D[i-1,j-s,q]+pe
                        if v<best[0]:best=(v,(j-s)*2+q)
            D[i,j,1]=c[j]+best[0];R[i,j,1]=best[1]
    e=np.unravel_index(np.argmin(D[-1]),(m,2));j,q=e;S=[j]
    for i in range(n-1,0,-1):
        r=R[i,j,q];j,q=r//2,r%2;S.append(j)
    return S[::-1],D[-1].min()/n
def naranja(im,k):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32);d=((h[...,0]+90)%180)-90
    m=np.clip((16-abs(d))/6,0,1)*np.clip((h[...,1]-95)/50,0,1)*np.clip((h[...,2]-28)/40,0,1);m=cv2.GaussianBlur(m,(0,0),2.2)*k
    o=h.copy();o[...,0]=np.clip(d*.35+11,5,18);o[...,1]=np.clip(h[...,1]*1.02,0,250);o[...,2]=255*(h[...,2]/255)**.52;o=cv2.cvtColor(o.astype(np.uint8),cv2.COLOR_HSV2BGR)
    return (im*(1-m[...,None])+o*m[...,None]).astype(np.uint8)
def goteo(k,n):  # mascara 0-1 que baja como pintura escurrida
    y=np.linspace(0,1,1728)[:,None];x=np.linspace(0,1,992)[None];b=k*1.5-.25+.07*np.sin(x*23)+.05*np.sin(x*51+1);return np.clip((y-b)/.02,0,1)
DUR=T['dur'];L=[]
for t in TO:L.append((max(0,F[t['f']]['ini']-.12+t.get('p',0)) if L else 0,t))
P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -crf 14 -preset fast -pix_fmt yuv420p {B}/t0.mp4'.split(),stdin=subprocess.PIPE) if not MU else None
HO=[];nt=0;TOT=int(np.ceil(DUR*FPS))
for z,(t0,t) in enumerate(L):
    n1=int(round(L[z+1][0]*FPS)) if z+1<len(L) else TOT;n=n1-nt;f=F[t['f']];d,k=t['t'].split('/');src=f'{V}/{d}/hd/t{k}.mp4'
    au=f'{V}/{d}/w{k}.mp3';au=au if os.path.exists(au) else f'{V}/{d}/t{k}.mp4';a0,b0=int(t['de']*24),int(t['a']*24)
    ev=env(O+f"v{t['f']:02}.mp3");c0=nt/FPS-f['ini']+f['corte'];a=np.array([ev[int(q)] if 0<=(q:=(c0+i/FPS)*24)<len(ev) and nt/FPS+i/FPS<f['fin']+.05 else 0 for i in range(n)])
    b=env(au)[a0:b0];Q=cuadros(src);b=b[:len(Q)-a0]
    if t.get('foto'):J=[0]*n;co=0
    else:J,co=ritmo(a,b)
    print(z,t['t'],'cuadros',n,'usa',a0+J[0],a0+J[-1],'error',round(float(co),3),flush=True)
    for i in range(n):
        tt=(nt+i)/FPS
        if MU and not any(abs(tt-m)<.5/FPS for m in MU):continue
        im=Q[a0+J[i]];u=i/max(1,n-1)
        if 'naranja' in t:
            g,h=t['naranja']
            if t.get('gotea'):m=goteo(u,i)[...,None];im=(im*(1-m)+naranja(im,1.)*m).astype(np.uint8)
            else:im=naranja(im,g+(h-g)*np.clip((u-.25)/.35,0,1))
        if t.get('esp'):im=im[:,::-1]
        zo=t.get('ze',1.03)*(1+.05*u);w,h=992/zo,1728/zo;x=np.clip(t.get('cx',.5)*992-w/2,0,992-w);y=np.clip(t.get('cy',.5)*1728-h/2,0,1728-h)
        im=cv2.warpAffine(im,np.float32([[W/w,0,-x*W/w],[0,H/h,-y*H/h]]),(W,H),flags=cv2.INTER_CUBIC|0)
        if t.get('noche'):  # de noche: el cielo y las ventanas claras se apagan
            q=t['noche'];v=im.astype(np.float32);m=np.clip((v[...,0]-v[...,2]-2)/22,0,1)*np.clip((v[...,1]-95)/45,0,1)*np.clip((v[...,1]-v[...,2]+12)/10,0,1)*t.get('cielo',0);m=cv2.GaussianBlur(m,(0,0),4)[...,None]*q;im=v*(1-m)+(v*np.array([.42,.24,.16]))*m
            im=np.clip(im*(np.array([1.0,.72,.56])*q+(1-q)),0,255).astype(np.uint8)
        if t.get('foto'):  # retrato antiguo sobre fondo oscuro
            g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32);g=np.clip((g-10)*1.75,0,255)[...,None]*np.array([.62,.82,1.0]);g+=np.random.RandomState(i//2).normal(0,7,(H,W,1));s=.74+.05*u;w2,h2=int(W*s),int(H*s*.8);q=cv2.resize(np.clip(g,0,255).astype(np.uint8),(int(W*s),int(H*s)))[int(H*s*.1):][:h2]
            q=cv2.copyMakeBorder(q,46,46,46,46,cv2.BORDER_CONSTANT,value=(196,222,236));fo=np.zeros((H,W,3),np.uint8);fo[:]=(20,26,44);hh,ww=q.shape[:2];y0,x0=(H-hh)//2-60,(W-ww)//2;fo[y0:y0+hh,x0:x0+ww]=q;im=cv2.warpAffine(fo,cv2.getRotationMatrix2D((W/2,H/2),-3+1.5*u,1),(W,H),borderValue=(20,26,44))
        if P:P.stdin.write(im.tobytes())
        else:HO.append(cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA))
    nt=n1
if P:
    P.stdin.close();P.wait();json.dump([dict(k=0,D=nt/FPS,fin=DUR,cola=0,b=[(i,f['ini'],f['fin']-f['ini']) for i,f in enumerate(F)])],open(B+'/esc.json','w'))
else:
    while len(HO)%8:HO.append(np.zeros_like(HO[0]))
    cv2.imwrite(f'{B}/hoja.jpg',np.vstack([np.hstack(HO[i:i+8]) for i in range(0,len(HO),8)]))
