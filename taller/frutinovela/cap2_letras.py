import math
from PIL import Image,ImageDraw,ImageFilter
import letras_ia as L
def pega(im,d,x,y,g,e):
    d=d.resize((max(2,int(d.width*e)),max(2,int(d.height*e))),Image.LANCZOS).rotate(g,expand=True,resample=Image.BICUBIC);s=Image.new('RGBA',im.size);s.alpha_composite(d,(max(0,int(x-d.width/2)),max(0,int(y-d.height/2))));k=Image.new('RGBA',im.size,(0,0,0,0));k.putalpha(s.getchannel('A').point(lambda v:v*150//255).filter(ImageFilter.GaussianBlur(14)));im.alpha_composite(k,(0,14));im.alpha_composite(s)
def oferta(im,t,M):  # estrella de oferta 2x1
    n=560;d=Image.new('RGBA',(n,n));q=ImageDraw.Draw(d);P=[(n/2+(270 if i%2==0 else 222)*math.cos(i*math.pi/18),n/2+(270 if i%2==0 else 222)*math.sin(i*math.pi/18)) for i in range(36)];q.polygon(P,fill=(228,18,40,255));q.ellipse((78,78,n-78,n-78),outline=(255,222,60,255),width=9)
    q.text((n/2,170),'OFERTA',font=M.fuente(62),fill=(255,255,255,255),anchor='mm');q.text((n/2,310),'2x1',font=M.fuente(190),fill=(255,222,60,255),anchor='mm');pega(im,d,800,1190,-12+3*math.sin(t*5),.74*M.pop(t,0,.25))
def etiqueta(im,t,M):  # pegatina de fruta
    d=Image.new('RGBA',(620,440));q=ImageDraw.Draw(d);q.ellipse((6,6,614,434),fill=(255,255,255,255));q.ellipse((24,24,596,416),fill=(20,110,52,255));q.ellipse((44,150,576,300),fill=(255,214,40,255));q.rectangle((40,168,580,282),fill=(255,214,40,255))
    q.text((310,104),'HIJO DE',font=M.fuente(58),fill=(255,255,255,255),anchor='mm');q.text((310,226),'MANZANA',font=M.fuente(96),fill=(150,10,30,255),anchor='mm');q.text((310,340),'#4011',font=M.fuente(60),fill=(255,255,255,255),anchor='mm');pega(im,d,790,1300,7+2*math.sin(t*4),.74*M.pop(t,0,.25))
def letras(im,t,M,C):
    I,E,pal=C.I,C.E,C.pal
    L.letras(im,t,M,C,dict(titulo=(pal(0,'¡una')-.08,'Capítulo 2: La desconocida'),cierre=pal(13,'¡s'),
      nombres=[(I(1)+.05,I(1)+1.0,'PLÁTANO','El novio'),(I(2)+.05,I(2)+2.4,'MANZANA','¿Su verdadera madre?'),(I(4)+.75,E(4),'DOÑA PIÑA','La suegra'),(I(6)+.05,I(6)+2.2,'PADRE COCO','El cura'),(I(7)+.05,I(7)+2.0,'FRESA','La novia'),(I(9)+.05,I(9)+1.7,'MANGO','El mejor amigo')],
      dibujos=[(pal(3,'dos por'),E(3)+.2,oferta),(pal(5,'etiqueta'),E(5)+.25,etiqueta)]))
