# junta fondo, marco, personajes que se salen y titulo: python portada2d.py carpeta salida 1,2,3,4 . Todo lo importante queda en el centro 3:4 que recorta TikTok (y 240-1680)
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageEnhance
o,sal=sys.argv[1:3];W,H=1080,1920;AN=__file__.rsplit('/',1)[0] if '/' in __file__ else '.'
F=lambda n:ImageFont.truetype(AN+'/negra.ttf',n)
D={'8':('DOCE UVAS. DOS BETOS. UNA CHANCLA.',(10,22,58),(255,205,90)),'7':('MISMA CARA. MEJOR ESPAÑOL.',(40,8,22),(255,96,80)),'6':('DIJO “EMBARAZADO”… Y LE CREYERON.',(30,12,56),(190,255,120)),'5':('VEINTE AÑOS ESPERANDO… ALGUIEN SE LA COMIÓ.',(54,10,12),(255,150,90)),'1':('UN PEDIDO. UNA CASA. AHÍ NO VIVE NADIE.',(18,14,58),(150,220,255)),'2':('VEINTE AÑOS ENCERRADA… Y TIENE CHANCLA.',(52,18,10),(255,190,80)),'3':('NO ERA EL DIABLO. ERA EL DUEÑO.',(12,20,52),(255,170,80)),'4':('49 LLAMADAS PERDIDAS. UNA CHANCLA.',(6,44,48),(255,150,195))}
X0,Y0,X1,Y1,R=62,336,1018,1390,46
def rr(w=None,f=255):
    m=Image.new('L',(W*2,H*2));ImageDraw.Draw(m).rounded_rectangle((X0*2,Y0*2,X1*2,Y1*2),R*2,fill=f if w is None else None,outline=None if w is None else 255,width=0 if w is None else w*2);return m.resize((W,H),Image.LANCZOS)
for q in sys.argv[3].split(','):
    lem,base,ac=D[q];ft=Image.open(f'{o}/p{q}.jpg').convert('RGB').resize((W,H),Image.LANCZOS);al=Image.open(f'{o}/a{q}.png').split()[3].resize((W,H),Image.LANCZOS);ti=Image.open(f'{o}/t{q}.png').resize((1080,520),Image.LANCZOS)
    b=np.asarray(ft.filter(ImageFilter.GaussianBlur(60))).astype(float)*.22+np.array(base)*.75;yy,xx=np.mgrid[0:H,0:W];b*=(1.15-.55*np.clip(((xx/W-.5)/.7)**2+((yy/H-.5)/.75)**2,0,1))[...,None];im=Image.fromarray(np.clip(b,0,255).astype('uint8'))
    # chispas
    r=np.random.default_rng(int(q));ch=Image.new('RGB',(W,H));d=ImageDraw.Draw(ch)
    for _ in range(90):x,y,s=r.integers(0,W),r.integers(200,H-150),r.uniform(1.2,4.5);k=r.uniform(.3,1);d.ellipse((x-s,y-s,x+s,y+s),fill=tuple(int(c*k) for c in ac))
    ch=ImageChops.screen(ch,ch.filter(ImageFilter.GaussianBlur(7)));im=ImageChops.screen(im,ch)
    im.paste(ft,(0,0),rr())
    m=rr(6);gl=Image.new('RGB',(W,H),ac);im=ImageChops.screen(im,Image.composite(gl,Image.new('RGB',(W,H)),m.filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(255,int(v*1.3)))));im.paste((246,238,222),(0,0),m)
    # personajes por encima del marco; abajo se funden con el fondo
    g=np.clip((1560-yy)/170,0,1);a=Image.fromarray((np.asarray(al).astype(float)*g).astype('uint8'));so=ImageChops.offset(a,10,16).filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.55));fuera=ImageChops.invert(rr());im.paste((0,0,0),(0,0),ImageChops.multiply(so,fuera));im.paste(ft,(0,0),a)
    tp=ti.split()[3];tc=ImageEnhance.Color(ImageEnhance.Brightness(ti.convert('RGB')).enhance({'1':1.25,'2':1.4,'3':1.65,'4':1.4,'5':1.35,'6':1.3,'7':1.45,'8':1.35}[q])).enhance(1.2);ti=tc.copy();ti.putalpha(tp)
    # base oscura del titulo y titulo
    k=np.clip((yy-1150)/330,0,1)**1.3*.86;z=np.asarray(im).astype(float)*(1-k[...,None])+np.array(base)*.45*k[...,None];im=Image.fromarray(z.astype('uint8'));ty=1165
    ta=Image.new('L',(W,H));ta.paste(ti.split()[3],(0,ty));im=ImageChops.screen(im,Image.composite(gl,Image.new('RGB',(W,H)),ta.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.55))));im.paste((0,0,0),(0,0),ImageChops.offset(ta,0,14).filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.8)));im.paste((255,246,226),(0,0),ta.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(.8)));im.paste(ti.convert('RGB'),(0,ty),ti.split()[3])
    d=ImageDraw.Draw(im);f=F(25);es=5;L=sum(f.getlength(c)+es for c in lem)-es
    while L>930:es-=.5;L=sum(f.getlength(c)+es for c in lem)-es
    x=(W-L)/2
    for c in lem:d.text((x,272),c,font=f,anchor='lm',fill=(244,238,226));x+=f.getlength(c)+es
    # sello de parte
    e=Image.new('RGBA',(520,200));de=ImageDraw.Draw(e);de.rounded_rectangle((110,50,410,142),46,fill=(255,200,50,255),outline=(120,60,8,255),width=7);de.text((260,95),f'PARTE {q}',font=F(52),anchor='mm',fill=(70,28,6,255));e=e.rotate(7,Image.BICUBIC,expand=False);sx,sy=(-55,372);sh=Image.new('RGBA',e.size,(0,0,0,0));sh.putalpha(e.split()[3].filter(ImageFilter.GaussianBlur(8)));im.paste(sh.convert('RGB'),(sx+4,sy+8),sh.split()[3]);im.paste(e.convert('RGB'),(sx,sy),e.split()[3])
    im.save(f'{sal}/portada-beto-{q}.jpg',quality=95,subsampling=0)
