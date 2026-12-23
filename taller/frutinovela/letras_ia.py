# letras_ia.py : letreros comunes. K: titulo(hasta,texto), nombres[(t0,t1,nombre,quien)], dibujos[(t0,t1,funcion)], cierre
from PIL import Image,ImageDraw
import math
def letras(im,t,M,C,K):
    W,H=im.size;I,E,pal=C.I,C.E,C.pal;f=M.fuente;blanco=(255,255,255,255)
    if K.get('titulo') and .25<=t<K['titulo'][0]:
        e=M.pop(t,.25,.35);M.dorado(im,(W/2,1105),'PASIÓN',f(max(8,int(128*e))));M.dorado(im,(W/2,1240),'MADURA',f(max(8,int(150*e))))
        if t>.6:M.texto(im,(W/2,1352),K['titulo'][1],f(50,700),blanco,5,(90,0,40,255),6)
    for x,y,fn in K.get('dibujos',()):
        if x<=t<y:fn(im,t-x,M)
    for x,y,n1,n2 in K['nombres']:
        if x<=t<y:
            e=min(1,(t-x)/.2)*min(1,(y-t)/.15);e=1-(1-e)**3;f1,f2=f(66),f(40,600);w=max(f1.getlength(n1),f2.getlength(n2))+90;x0=-w+(w+50)*e;l=Image.new('RGBA',(W,H));d=ImageDraw.Draw(l);d.rounded_rectangle((x0,1235,x0+w,1400),24,fill=(110,8,48,232));d.rounded_rectangle((x0,1235,x0+14,1400),7,fill=(255,200,60,255));d.text((x0+46,1290),n1,font=f1,fill=(255,214,92,255),anchor='lm');d.text((x0+46,1360),n2,font=f2,fill=blanco,anchor='lm');im.alpha_composite(l)
    a=K['cierre']
    if t>=a:
        M.dorado(im,(W/2,170),'CONTINUARÁ…',f(max(8,int(112*M.pop(t,a,.3)))))
        if t>a+.5:
            e=M.pop(t,a+.5,.3)*(1+.03*math.sin(t*9));w,h=300*e,66*e;l=Image.new('RGBA',(W,H));ImageDraw.Draw(l).rounded_rectangle((W/2-w,1290-h,W/2+w,1290+h),int(62*e),fill=(230,20,70,255),outline=blanco,width=6);im.alpha_composite(l);M.texto(im,(W/2,1290),'SÍGUEME',f(max(8,int(84*e))),blanco)
    for g,a0,b0 in M.SUB:
        if a0<=t<b0:
            tx=[w[0] for w in g];T=84
            while f(T).getlength(' '.join(tx))>W-150:T-=4
            q=f(int(T*(.85+.15*M.pop(t,a0,.14))));x=W/2-q.getlength(' '.join(tx))/2
            for w in g:
                on=w[1]-.03<=t;M.texto(im,(x,960 if len(next((p for p in C.PLANOS if t<p['t1']),C.PLANOS[-1])['capas'])>1 else 1530),w[0],q,(255,222,60,255) if on and t<w[2]+.08 else blanco,9,(20,8,16,255),7,'lm');x+=q.getlength(w[0]+' ')
            break
