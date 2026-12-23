# montar_ia.py cap dibujos salida.mp4 [segundos...] : anima los dibujos, letras y sonido. Con segundos, hoja de muestra
import sys,os,math,importlib,subprocess;A=sys.argv[:];cap,DI,SAL=A[1:4];sys.argv=[A[0],cap,SAL];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2;import montar as M,marioneta as Q
from PIL import Image,ImageDraw
from concurrent.futures import ProcessPoolExecutor
C=importlib.import_module(cap);W,H,FPS,O=1080,1920,24,os.environ['OBRA'];LET=importlib.import_module(cap+'_letras' if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),cap+'_letras.py')) else 'letras_ia')
VOC=dict(a=(1,1),á=(1,1),e=(.62,1.06),é=(.66,1.06),i=(.36,1.1),í=(.4,1.1),o=(.74,.8),ó=(.8,.8),u=(.36,.74),ú=(.4,.74),m=(0,1),b=(.02,1),p=(0,1),v=(.1,1),f=(.12,1),s=(.2,1.05),r=(.32,1),l=(.36,1),n=(.26,1),t=(.22,1),d=(.26,1),c=(.24,1),q=(.3,.8),g=(.3,.95),j=(.36,1),h=None,z=(.2,1.04),ñ=(.24,1),y=(.26,1.05))
def boca(q,t):
    a=w=0
    for d,k in((-.05,.2),(-.02,.3),(.02,.3),(.05,.2)):
        x=(0,1);u=t+d+.03
        for nf,f in enumerate(C.F):
            if f['q']==q and f['ini']-.05<u<f['fin']+.05:
                L=f['letras']
                for i,(l,s,e) in enumerate(L):
                    if s<=u<e:
                        l=l.lower();x=VOC.get(l,(.28,1) if l.isalpha() else ((.2,1) if l==' ' and e-s<.13 else (0,1))) or (x if i==0 else VOC.get(L[i+1][0].lower()) or (.3,1));break
                sv=suena(nf,t+d)
                if x[0]<.12 and sv>.3:x=(min(.75,sv*.8),1)  # sigue sonando la vocal
        a+=x[0]*k;w+=x[1]*k
    return a,w
_V={}
def suena(i,u):
    if not _V:
        for j,f in enumerate(C.F):
            x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{O}/v{j:02}.mp3','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;_V[j]=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1))
    f=C.F[i];k=int((u-f['ini']+f['corte'])*50);v=_V[i];return float(v[max(0,k-1):k+2].mean()/(np.percentile(v,92)+1e-6)) if 0<=k<len(v) else 0
def habla(q,t):return any(f['q']==q and f['ini']-.05<t<f['fin'] for f in C.F)
def parpado(sem,t):
    k=0
    for j in range(40):
        a=.9+j*2.7+1.1*math.sin(j*7.3+sem*3.1)
        for d in ((0,) if (j+sem)%4 else (0,.28)):
            u=(t-a-d)/.17
            if 0<u<1:k=max(k,math.sin(math.pi*u)**.7)
    return k
SEM=dict(doble=13,licua=1,limon=8,cereza=9,kiwi=10,naranja=11,aguacate=12,eco=7,velo=4,fresa=1,novia=1,platano=2,pina=3,boda=3,mango=4,coco=5,manzana=6);QU=dict(licua='fresa',velo='mango',novia='fresa',boda='pina')
def zoom(p,t):
    z=p['z']
    if isinstance(z,list):
        v=z[0][1]
        for a,q in z[1:]:u=max(0,min(1,(t-a)/.14));v+=(q-v)*(1-(1-u)**3)
        return v+.02*(t-p['t0'])
    k=(t-p['t0'])/(p['t1']-p['t0']);return z[0]+(z[1]-z[0])*k
yy=np.arange(H)[:,None,None]/H;PIE=1-.80*Q.ss((yy-.715)/.20);gx,gy=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H));VI=(1-.30*np.clip(gx**2*.55+gy**2*.6,0,1)**1.7)[...,None].astype(np.float32);ESC=np.clip((gx**2+gy**2)-.55,0,1)[...,None].astype(np.float32)
rg=np.random.RandomState(5);MO=rg.rand(26,6)
def motas(a,t,frio):
    for m in MO:
        x=(m[0]+.02*math.sin(t*.5+m[2]*9)+m[3]*.01*t)%1*W;y=(m[1]-.018*t*(.5+m[4]))%1*H;r=3+m[5]*13;k=.10+.16*(.5+.5*math.sin(t*1.7+m[2]*20));n=int(r*2.2);x0,y0=int(x),int(y)
        if x0<n or y0<n or x0>W-n-1 or y0>H-n-1:continue
        g=np.arange(-n,n+1);q=np.exp(-((g[None]**2+g[:,None]**2)/(r*r))**1.5)[...,None]*k;s=np.s_[y0-n:y0+n+1,x0-n:x0+n+1];a[s]+=(np.array((255,235,215) if frio else (110,185,255),np.float32)-a[s]*.6).clip(0)*q
def cuadro(n):
    t=n/FPS;p=next((q for q in C.PLANOS if t<q['t1']),C.PLANOS[-1]);z=zoom(p,t);a=np.zeros((H,W,3),np.float32);a[:]=(235,245,250);tm=t-p['t0']
    for i,(nm,(x0,y0,x1,y1),(cx,cy,e),g) in enumerate(p['capas']):
        q=QU.get(nm,nm);s=SEM[nm]+i*.5;ab,an=boca(q,t);h=habla(q,t);go=g.get('gol',1)*(1 if h else .35);v=g.get('vai',1);kc=min(1,tm/.35);kc=kc*kc*(3-2*kc);G={k:v2*(.35+.65*kc) if k in('cej','ang','tri','abr') else v2 for k,v2 in g.items() if k not in('lag','gol','vai','mira')}
        ampl=.35 if nm=='boda' else 1
        G.update(ab=min(1,ab*(1.1 if go>1.3 else .95)),an=an,gir=ampl*(.016*v*math.sin(t*1.05+s)+.014*go*math.sin(t*3.3+s*2)*(1 if h else .3)),dx=ampl*(5*v*math.sin(t*.8+s*2)),dy=ampl*(-ab*5*go+3*math.sin(t*1.9+s)+(2.5*math.sin(t*5.1+s) if h else 0)),res=2.2*math.sin(t*1.7+s))
        G['cej']=G.get('cej',0)+(.55*max(0,math.sin(t*2.3+s*4)) if h else .15*math.sin(t*.9+s))
        G['mir']=G.get('mir',0)+(.9*math.sin(tm*7) if g.get('mira') else .22*math.sin(t*.7+s*3)*(1 if math.sin(t*.37+s)>0 else .3))
        pb=parpado(SEM[nm],t);G['par']=pb*(0 if g.get('cej',0)>=1.6 or nm=='coco' else 1)  # el coco no parpadea: se le doblarian las gafas
        if 'guino' in p:
            u=(t-p['guino'])/.45
            if 0<u<1:G['par2']=max(pb,min(1,math.sin(math.pi*u)*1.5));G['cej']+=.6
        if g.get('lag'):G['lag']=t+s
        tb=.004*math.sin(t*41)*p.get('tiembla',0);ox=(5*math.sin(t*.9)+2*math.sin(t*2.3))/e;oy=(5*math.sin(t*1.1+1)+2*math.sin(t*1.9))/e
        # el zoom va hacia la cara
        ex,ey,rx,ry=Q.R[nm]['cab'];kz=1-1/z;fx,fy=cx+(ex-cx)*kz*.8,cy+(ey+ry*.35-cy)*kz*.55
        a[y0:y1,x0:x1]=Q.dibuja(nm,DI,x1-x0,y1-y0,(fx+ox+tb*900,fy+oy+math.sin(t*53)*tb*200,e*z,.006*math.sin(t*.6)),G)
    if len(p['capas'])>1:a[955:965]=(90,190,250) if not p.get('frio') else (250,235,215)
    if 'golpe' in p and 0<=t-p['golpe']<.45:
        k=1-(t-p['golpe'])/.45;a=cv2.warpAffine(a,np.float32([[1.03,0,-W*.015+k*18*math.sin(t*95)],[0,1.03,-H*.015+k*22*math.sin(t*78+1)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    q=cv2.resize(a,(W//6,H//6),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(np.clip(q-170,0,85)*1.5,(0,0),9);a+=cv2.resize(b,(W,H))*.35
    motas(a,t,p.get('frio') or p['capas'][0][0]=='manzana')
    if p.get('frio'):g=a.mean(2,keepdims=True);a=(g*.45+a*.55)*np.array([1.22,1.04,.86],np.float32)+8;a+=(np.array([255,248,238],np.float32)-a)*ESC*.62
    else:a=a*VI
    if p.get('oscuro'):a*=np.array([.95,.8,.78],np.float32)
    if p['capas'][0][0]=='manzana':
        for r in (.02,.16,.9):
            u=tm-r
            if p.get('trueno') and 0<=u<.22:a=a+(np.array([255,235,215],np.float32)-a*.4)*(1-u/.22)*.5
    a=a*PIE.astype(np.float32) if len(p['capas'])==1 else a*np.where(yy>.70,1-.35*Q.ss((yy-.72)/.15),1).astype(np.float32)
    if p.get('flash') and tm<.3:a=a+(255-a)*(1-tm/.3)*.85
    if t>C.DUR-.3:a=a*max(0,(C.DUR-t)/.3)
    im=Image.fromarray(np.clip(a[...,::-1],0,255).astype(np.uint8)).convert('RGBA');LET.letras(im,t,M,C);return im.convert('RGB').tobytes()
if __name__=='__main__':
    N=int(C.DUR*FPS);S=[int(float(x)*FPS) for x in A[4:]]
    if S:
        with ProcessPoolExecutor(3) as ex:L=[Image.frombytes('RGB',(W,H),b).resize((360,640),Image.LANCZOS) if len(S)>1 else Image.frombytes('RGB',(W,H),b) for b in ex.map(cuadro,S)]
        w,h=L[0].size;c=min(8,len(L));o=Image.new('RGB',(w*c,h*math.ceil(len(L)/c)))
        for i,m in enumerate(L):o.paste(m,(i%c*w,i//c*h))
        o.save(SAL);sys.exit()
    pr=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {O}/mezcla.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 -c:a aac -b:a 192k -shortest -movflags +faststart {SAL}'.split(),stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex:
        for i,b in enumerate(ex.map(cuadro,range(N),chunksize=6)):
            pr.stdin.write(b)
            if i%120==0:print(i,N,flush=True)
    pr.stdin.close();sys.exit(pr.wait())
