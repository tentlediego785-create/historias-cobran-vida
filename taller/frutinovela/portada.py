# portada.py nombre carpeta_dibujos salida.png : portada 1080x1920 de cada capitulo. El texto va dentro del recorte 3:4 del perfil de TikTok (y de 240 a 1680)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,marioneta as Q
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920
P=dict(
cap1=('PASIÓN','MADURA','CAPÍTULO 1','¡YO ME OPONGO!','boda',(400,770,1.42),{}),
cap2=('PASIÓN','MADURA','CAPÍTULO 2','¿Y ESE VELO?','velo',(408,860,1.62),dict(cej=1.6,tri=.4,abr=.35)),
cap3=('PASIÓN','MADURA','CAPÍTULO 3','¿Y ESE BIGOTE?','eco',(418,742,2.1),{}),
herencia1=('LA HERENCIA DE','DON AGUACATE','CAPÍTULO 1','¡ESTÁ VIVO!','aguacate',(410,790,1.45),dict(ang=-.4,ab=.75,cej=.3)))
def fu(t):return ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lilita.ttf'),t)
def cabe(t,s,w):
    while fu(s).getlength(t)>w:s-=2
    return s
def rotulo(im,t,y,s,c1,c2,borde=(60,0,20),b=14):  # letra con degradado, borde grueso y sombra
    f=fu(s);m=Image.new('L',im.size,0);ImageDraw.Draw(m).text((W/2,y),t,font=f,fill=255,anchor='mm')
    o=Image.new('L',im.size,0);ImageDraw.Draw(o).text((W/2,y),t,font=f,fill=255,anchor='mm',stroke_width=b)
    so=Image.new('L',im.size,0);so.paste(o,(0,12));so=so.filter(ImageFilter.GaussianBlur(12));im.paste((0,0,0),(0,0),so);im.paste(borde,(0,0),o)
    k=np.clip((np.arange(H)-(y-s*.4))/(s*.8),0,1)[:,None,None];g=np.array(c1)*(1-k)+np.array(c2)*k;im.paste(Image.fromarray(np.broadcast_to(g,(H,W,3)).astype(np.uint8)),(0,0),m)
def hacer(n,DI):
    a1,a2,cap,gan,d,(cx,cy,e),g=P[n];a=Q.dibuja(d,DI,W,H,(cx,cy,e,0),g)[...,::-1]
    y=np.arange(H)[:,None,None]/H;a=a*(1-.88*Q.ss((y-.56)/.2))*(1-.45*Q.ss((.2-y)/.14));im=Image.fromarray(np.clip(a*1.06,0,255).astype(np.uint8))
    s=cabe(gan,150,900);rotulo(im,gan,1240,s,(255,255,255),(255,226,120),(150,0,40),16)
    s1=cabe(a1,150 if len(a1)<8 else 110,860);s2=cabe(a2,190,900);rotulo(im,a1,1418,s1,(255,240,120),(255,140,20));rotulo(im,a2,1418+s1*.45+s2*.5,s2,(255,240,120),(255,140,20))
    dr=ImageDraw.Draw(im);f=fu(70);w=f.getlength(cap)/2+44;dr.rounded_rectangle((W/2-w,262,W/2+w,370),54,fill=(225,20,70),outline=(255,255,255),width=6);dr.text((W/2,316),cap,font=f,fill=(255,255,255),anchor='mm');return im
if __name__=='__main__':
    for n in sys.argv[3:] or P:hacer(n,sys.argv[1]).save(f'{sys.argv[2]}/portada-{n}.png')
