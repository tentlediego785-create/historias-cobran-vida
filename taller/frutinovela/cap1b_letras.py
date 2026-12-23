from PIL import Image,ImageDraw
import math
def letras(im,t,M,C):
    W,H=im.size;I,E,pal=C.I,C.E,C.pal;f=M.fuente;blanco=(255,255,255,255)
    if .25<=t<pal(0,'el amor')-.05:
        e=M.pop(t,.25,.35);M.dorado(im,(W/2,1105),'PASIÓN',f(max(8,int(128*e))));M.dorado(im,(W/2,1240),'MADURA',f(max(8,int(150*e))))
        if t>.6:M.texto(im,(W/2,1352),'Capítulo 1: La boda',f(50,700),blanco,5,(90,0,40,255),6)
    for x,y,n1,n2 in((I(1)+.05,I(1)+2.3,'PADRE COCO','El cura'),(I(2)+.05,I(2)+1.9,'FRESA','La novia'),(I(4)+.7,E(4)+.25,'DOÑA PIÑA','La suegra'),(I(5)+.05,E(5)+.1,'PLÁTANO','El novio'),(I(9)+.05,I(9)+2.2,'MANGO','El mejor amigo'),(I(13)+.3,E(13)+.4,'¿¿¿ ???','La desconocida')):
        if x<=t<y:
            e=min(1,(t-x)/.2)*min(1,(y-t)/.15);e=1-(1-e)**3;f1,f2=f(66),f(40,600);w=max(f1.getlength(n1),f2.getlength(n2))+90;x0=-w+(w+50)*e;l=Image.new('RGBA',(W,H));d=ImageDraw.Draw(l);d.rounded_rectangle((x0,1235,x0+w,1400),24,fill=(110,8,48,232));d.rounded_rectangle((x0,1235,x0+14,1400),7,fill=(255,200,60,255));d.text((x0+46,1290),n1,font=f1,fill=(255,214,92,255),anchor='lm');d.text((x0+46,1360),n2,font=f2,fill=blanco,anchor='lm');im.alpha_composite(l)
    a=pal(14,'¡s')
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
