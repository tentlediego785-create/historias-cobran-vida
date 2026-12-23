# montar.py cap salida.mp4 [segundo ...] : junta fondo + personajes + letras. Con segundos, saca solo esos cuadros (hoja de muestra)
import sys,os,math,importlib,subprocess;import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
C=importlib.import_module(sys.argv[1]);O=os.environ['OBRA'];FPS=24;W,H=1080,1920;FO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mont.ttf')
_l=os.path.join(os.path.dirname(os.path.abspath(__file__)),sys.argv[1]+'_letreros.json');TIT=__import__('json').load(open(_l)) if os.path.exists(_l) else {}
def fu(t,w=900):
    f=ImageFont.truetype(FO,t);f.set_variation_by_axes([w]);return f
G={}
def fuente(t,w=900):
    if(t,w) not in G:G[t,w]=fu(t,w)
    return G[t,w]
# subtitulos: grupos cortos de palabras
SUB=[]
for f in C.F:
    ws=[];c='';a=None
    for l,x,y in f['letras']+[[' ',f['fin'],f['fin']]]:
        if l.isspace():
            if c:ws.append((c,a,b))
            c='';a=None
        else:
            if a is None:a=x
            c+=l;b=y
    g=[]
    for i,w in enumerate(ws):
        g.append(w)
        if i==len(ws)-1 or w[0][-1] in '.,!?…' or len(g)==3 or sum(len(q[0]) for q in g)+len(ws[i+1][0])>15:SUB.append(g);g=[]
SUB=[(g,g[0][1]-.03,min(SUB[i+1][0][1]-.03 if i+1<len(SUB) else 1e9,g[-1][2]+.35)) for i,g in enumerate(SUB)]
yy,xx=np.mgrid[0:H,0:W];VIG=(1-.34*np.clip((((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.66))**2),0,1)**1.6)[...,None].astype(np.float32);R2=np.clip(((xx-W/2)/(W*.5))**2+((yy-H/2)/(H*.5))**2-.55,0,1)[...,None].astype(np.float32)
PF={}
def fondo(i):
    if i not in PF:PF.clear();PF[i]=Image.open(f'{O}/f{i:02}.png').convert('RGB')
    return PF[i]
def texto(im,xy,s,f,col,borde=0,cb=(0,0,0,255),som=0,anchor='mm'):
    if som:
        l=Image.new('RGBA',im.size);ImageDraw.Draw(l).text((xy[0],xy[1]+som),s,font=f,fill=(0,0,0,190),anchor=anchor,stroke_width=borde,stroke_fill=(0,0,0,190));im.alpha_composite(l.filter(ImageFilter.GaussianBlur(som)))
    ImageDraw.Draw(im).text(xy,s,font=f,fill=col,anchor=anchor,stroke_width=borde,stroke_fill=cb)
def dorado(im,xy,s,f,al=255):
    m=Image.new('L',im.size);ImageDraw.Draw(m).text(xy,s,font=f,fill=al,anchor='mm');h=f.size;y0=int(xy[1]-h*.5);g=np.zeros((H,W,3),np.uint8);k=np.clip((np.arange(H)-y0)/h,0,1)[:,None]
    a,b,c=np.array([255,246,190]),np.array([255,196,46]),np.array([214,120,10]);g[:]=np.where(k<.5,a+(b-a)*k*2,b+(c-b)*(k-.5)*2)[:,None,:];o=Image.fromarray(g).convert('RGBA');o.putalpha(m);texto(im,xy,s,f,(90,0,40,al),10,(90,0,40,al),14);im.alpha_composite(o)
def pop(t,a,d=.22):
    k=max(0,min(1,(t-a)/d));return 1+2.7*(k-1)**3+1.7*(k-1)**2
def cuadro(n):
    t=n/FPS;i=next((i for i,p in enumerate(C.PLANOS) if t<p['t1']),len(C.PLANOS)-1);p=C.PLANOS[i];k=(t-p['t0'])/(p['t1']-p['t0']);z=p['zoom'](k);dx=.0035*math.sin(t*1.3)+.002*math.sin(t*2.9);dy=.003*math.sin(t*1.7+1);F=fondo(i)
    im=F.transform((W,H),Image.AFFINE,(1/z,0,F.width/2+(-W/2+dx*H)/z,0,1/z,F.height/2+(-H/2-dy*H)/z),Image.BICUBIC)
    if p.get('oscuro'):r=max(0,1-(t-p['t0'])/.5,.7*(1-abs(t-p['t0']-1.5)/.12));im=Image.merge('RGB',[c.point(lambda v,q=q:int(v*(q+(1-q)*r))) for c,q in zip(im.split(),(.30,.34,.62))])  # tormenta
    im=im.convert('RGBA');im.alpha_composite(Image.open(f'{O}/c/{n:05}.png').convert('RGBA'))
    sh=max([0]+[(1-(t-a)/.4) for a in TIT['golpes'] if 0<=t-a<.4])
    if sh:ox,oy=int(sh*16*math.sin(t*95)),int(sh*22*math.sin(t*78+1));im=im.transform((W,H),Image.AFFINE,(.97,0,W*.015+ox,0,.97,H*.015+oy),Image.BICUBIC)
    a=np.asarray(im.convert('RGB'),np.float32)
    q=im.convert('RGB').resize((W//6,H//6),Image.BILINEAR);b=np.clip(np.asarray(q,np.float32)-175,0,80)*1.6;b=np.asarray(Image.fromarray(b.astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)).resize((W,H),Image.BILINEAR),np.float32);a=a+b*.42
    if p.get('recuerdo'):
        g=a.mean(2,keepdims=True);a=g+(a-g)*.8;a=a+(255-a)*R2*.75
    else:a=a*VIG
    if p.get('oscuro'):a=a*np.array([.92,.93,1.04],np.float32)
    fl=max([0]+[(1-(t-x)/.3) for x in TIT['destellos'] if 0<=t-x<.3]);a=a+(255-a)*fl*.85
    if t>C.DUR-.3:a=a*max(0,(C.DUR-t)/.3)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
    if TIT['titulo'][0]<=t<TIT['titulo'][1]:
        e=pop(t,TIT['titulo'][0],.35);dorado(im,(W/2,265),TIT['titulo'][2],fuente(max(8,int(128*e))));dorado(im,(W/2,400),TIT['titulo'][3],fuente(max(8,int(150*e))))
        if t>TIT['titulo'][0]+.35:texto(im,(W/2,515),TIT['titulo'][4],fuente(50,700),(255,255,255,255),5,(90,0,40,255),6)
    for (x,y,n1,n2) in TIT['nombres']:
        if x<=t<y:
            e=min(1,(t-x)/.2)*min(1,(y-t)/.15);e=1-(1-e)**3;f1=fuente(74);f2=fuente(42,600);w=max(f1.getlength(n1),f2.getlength(n2))+90;x0=-w+(w+50)*e;l=Image.new('RGBA',(W,H));d=ImageDraw.Draw(l);d.rounded_rectangle((x0,235,x0+w,412),26,fill=(120,8,52,225));d.rounded_rectangle((x0,235,x0+14,412),7,fill=(255,200,60,255));d.text((x0+48,292),n1,font=f1,fill=(255,214,92,255),anchor='lm');d.text((x0+48,369),n2,font=f2,fill=(255,255,255,255),anchor='lm');im.alpha_composite(l)
    ci=t>=TIT['cierre']
    if ci:
        e=pop(t,TIT['cierre'],.3);dorado(im,(W/2,330),'CONTINUARÁ…',fuente(max(8,int(118*e))))
        if t>TIT['cierre']+.5:
            e=pop(t,TIT['cierre']+.5,.3)*(1+.03*math.sin(t*9));w,h=330*e,74*e;l=Image.new('RGBA',(W,H));ImageDraw.Draw(l).rounded_rectangle((W/2-w,520-h,W/2+w,520+h),int(70*e),fill=(230,20,70,255),outline=(255,255,255,255),width=6);im.alpha_composite(l);texto(im,(W/2,520),'SÍGUEME',fuente(max(8,int(92*e))),(255,255,255,255))
    for g,a0,b0 in SUB:
        if a0<=t<b0:
            tx=[w[0] for w in g];T=84
            while fuente(T).getlength(' '.join(tx))>W-150:T-=4
            f=fuente(int(T*(.85+.15*pop(t,a0,.14))));L=f.getlength(' '.join(tx));x=W/2-L/2;y=1455
            for w in g:
                on=w[1]-.03<=t;texto(im,(x,y),w[0],f,(255,222,60,255) if on and t<w[2]+.08 else (255,255,255,255),9,(20,8,16,255),7,'lm');x+=f.getlength(w[0]+' ')
            break
    return im.convert('RGB').tobytes()
if __name__=='__main__':
    N=int(C.DUR*FPS);S=[int(float(x)*FPS) for x in sys.argv[3:]]
    if S:
        L=[Image.frombytes('RGB',(W,H),cuadro(n)).resize((360,640),Image.LANCZOS) for n in S];c=min(7,len(L));h=Image.new('RGB',(360*c,640*math.ceil(len(L)/c)))
        for i,m in enumerate(L):h.paste(m,(i%c*360,i//c*640))
        h.save(sys.argv[2]);sys.exit()
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {O}/mezcla.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 -c:a aac -b:a 192k -shortest -movflags +faststart'.split()+[sys.argv[2]],stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex:
        for b in ex.map(cuadro,range(N),chunksize=8):p.stdin.write(b)
    p.stdin.close();sys.exit(p.wait())
