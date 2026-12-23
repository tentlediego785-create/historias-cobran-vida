# junta cuadros + camara 2D + brillo + subtitulos: python montar.py carpeta salida.mp4 [t0 t1]
import sys,cv2,numpy as np,subprocess,math,os
from PIL import Image,ImageDraw,ImageFont
from tomas import *
cv2.setNumThreads(2);o,sal=sys.argv[1:3];t0,t1=(float(sys.argv[3]),float(sys.argv[4])) if len(sys.argv)>4 else (0,TOT)
W_,H_=1080,1920;FP=30;SRC=12;yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32);vin=1-.30*np.clip((((xx/W_-.5)/.75)**2+((yy/H_-.5)/.72)**2),0,1.4)[...,None]**1.5
# menos brillo en las tomas con fantasmas y luz prendida: (resplandor, tono)
BRI={'abuelo':(.3,.76),'toma1':(.5,.85),'saleabu':(.4,.8),'salelola':(.4,.8),'mira':(.4,.82),'red':(.45,.85),'conozco':(.45,.85),'donde':(.45,.85),'veinte':(.45,.85),'lolachan':(.45,.85),'gasp':(.4,.8),'doble':(.4,.8),'corre':(.4,.82)}
F={}
def fu(n):return F.setdefault(n,ImageFont.truetype('negra.ttf',n))
def letrero(t,c,n,ancho=960):
    while fu(n).getlength(t)>ancho:n-=4
    f=fu(n);w=int(f.getlength(t))+80;h=int(n*1.6);im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
    d.text((w/2+3,h/2+7),t,font=f,anchor='mm',fill=(0,0,0,150),stroke_width=13,stroke_fill=(0,0,0,150));d.text((w/2,h/2),t,font=f,anchor='mm',fill=c,stroke_width=10,stroke_fill=(16,10,20,255));return np.array(im)
def pega(b,l,cx,cy,k=1.):
    if k!=1:l=cv2.resize(l,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR)
    h,w=l.shape[:2];x=int(cx-w/2);y=int(cy-h/2);x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W_),min(y+h,H_);l=l[y0-y:y1-y,x0-x:x1-x].astype(np.float32);a=l[...,3:]/255;b[y0:y1,x0:x1]=b[y0:y1,x0:x1]*(1-a)+l[...,2::-1]*a
COLS={'a':(255,214,54,255),'j':(255,255,255,255),'f':(150,222,255,255),'m':(255,170,80,255),'n':(120,235,190,255),'d':(255,140,205,255)}
PAL=[]
for s in D['seg']:
    for w in s['w']:
        t=w[0].strip('.,').replace('...','').replace('"','')
        if t:PAL.append([s['t']+w[1],s['t']+w[2],t,COLS[s['id'][0]]])
for a,b in zip(PAL,PAL[1:]+[[TOT,0,0,0]]):a[1]=min(b[0],a[1]+.35)
CA={}
pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-ss',str(t0),'-i','mix.wav','-t',str(t1-t0),'-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',sal],stdin=subprocess.PIPE)
ult=(-1,None)
for k in range(int(t0*FP),int(t1*FP)):
    t=k/FP;i=int(t*SRC+1e-6);tt=i/SRC;q=max(j for j,x in enumerate(T) if x[0]<=tt+1e-6);a,n,z0,z1=T[q];u=min(1,max(0,(t-a)/(FIN[q]-a)));u=u*u*(3-2*u)*.5+u*.5
    if ult[0]!=i:ult=(i,cv2.imread(f'{o}/{i:05d}.jpg').astype(np.float32))
    m=ult[1];z=1.012+.085*(z0+(z1-z0)*u);dx=3.5*math.sin(t*1.7)+2*math.sin(t*2.9);dy=3.5*math.cos(t*1.3)
    e=t-a
    if n in('esboss','grita','what','donde','sedice','bien','veinte'):g=22*math.exp(-e*6);dx+=g*math.sin(t*90);dy+=g*math.cos(t*77);z+=.03*math.exp(-e*9)
    if n=='patea':
        for h in(.12,.62,1.12):
            if e>=h:dy+=20*math.exp(-(e-h)*14)*math.cos((e-h)*80)
    M=np.float32([[z,0,W_/2-z*W_/2+dx],[0,z,H_*.42-z*H_*.42+dy]]);m=cv2.warpAffine(m,M,(W_,H_),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    kb,kl=BRI.get(n,(1,1));m=np.clip(255*(np.clip(m,0,255)/255)**(1+(1-kl)*2.2),0,255) if kl<1 else m;p=cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA);p=np.clip(p-165,0,None)*1.5;p=cv2.GaussianBlur(p,(0,0),5)*.55+cv2.GaussianBlur(p,(0,0),19)*.5;m=m+cv2.resize(p,(W_,H_))*.62*kb
    m=np.clip(m,0,None);m=m*vin
    if n in('dosmil','comi'): # recuerdo: tono viejo y el año
        g=m.mean(2,keepdims=True);m=(g*.62+m*.38)*np.float32([.72,.95,1.18])+6*np.random.default_rng(k).normal(size=(H_,W_,1)).astype(np.float32)
        CA.setdefault('A6',letrero('2006',(255,236,190,255),190));pega(m,CA['A6'],540,290)
    if n=='ustedes':
        for j,(tx,c) in enumerate((('¿VOY',(255,90,60,255)),('O RENUNCIO?',(70,235,215,255)))):
            h=e-.25-j*.35
            if h>0:
                key=tx;CA.setdefault(key,letrero(tx,c,150));pega(m,CA[key],540,235+j*165,1+.35*math.exp(-h*13)*math.cos(h*18))
    if t<1.75:
        CA.setdefault('P5',letrero('PARTE 5',(255,90,60,255),170));h=max(0,t-.1);pega(m,CA['P5'],540,300,(1+.3*math.exp(-h*13)*math.cos(h*18))*min(1,max(.05,(1.75-t)/.15)))
    for s,f,tx,c in PAL:
        if s<=t<f:
            key=(tx,c)
            if key not in CA:CA[key]=letrero(tx,c,112)
            h=t-s;pega(m,CA[key],540,1390,1-.28*math.exp(-h*22))
    pr.stdin.write(np.clip(m,0,255).astype(np.uint8).tobytes())
pr.stdin.close();sys.exit(pr.wait())
