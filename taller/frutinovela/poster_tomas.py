# poster_tomas.py : portadas tipo poster hechas con cuadros de las escenas (sin gastar creditos)
import sys,os,cv2,numpy as np;from PIL import Image,ImageDraw,ImageFont,ImageFilter
import importlib.util as U
A=os.path.dirname(os.path.abspath(__file__));W,H=1080,1920
def poster(im,frase,titulo,c1,c2,borde,sal,encima=None):  # im: PIL 9:16
    f=lambda t:ImageFont.truetype(A+'/../lilita.ttf',t);im=im.convert('RGB')
    o=im.resize((W,H)).filter(ImageFilter.GaussianBlur(50)).point(lambda v:int(v*.28));x0,y0,x1,y1=130,380,950,1330
    w=x1-x0;h=y1-y0;k=im.resize((w,int(w*im.height/im.width)),Image.LANCZOS);t=int((k.height-h)*.32);k=k.crop((0,t,w,t+h))
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).rounded_rectangle((x0,y0,x1,y1),50,fill=255);g=Image.new('L',(W,H),0);ImageDraw.Draw(g).rounded_rectangle((x0,y0,x1,y1),50,outline=255,width=16);o.paste((255,245,225),(0,0),g.filter(ImageFilter.GaussianBlur(16)));c=Image.new('RGB',(W,H));c.paste(k,(x0,y0));o.paste(c,(0,0),m);ImageDraw.Draw(o).rounded_rectangle((x0,y0,x1,y1),50,outline=(255,255,255),width=9)
    if encima:q,pos=encima;s=Image.new('L',(W,H),0);s.paste(q.split()[3],(pos[0]+10,pos[1]+18));o.paste((0,0,0),(0,0),s.filter(ImageFilter.GaussianBlur(16)));o.paste(q,pos,q)
    d=ImageDraw.Draw(o);s=54
    while f(s).getlength(frase)>800:s-=2
    d.text((W/2,322),frase,font=f(s),fill=(255,255,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
    y=1330
    for l in titulo:
        s=190
        while f(s).getlength(l)>800:s-=2
        for z in range(16,0,-1):d.text((W/2,y+z),l,font=f(s),fill=tuple(int(v*(.55-.02*z)) for v in borde),anchor='mm',stroke_width=13,stroke_fill=tuple(int(v*(.55-.02*z)) for v in borde))
        d.text((W/2,y),l,font=f(s),fill=borde,anchor='mm',stroke_width=13,stroke_fill=borde)
        m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((W/2,y),l,font=f(s),fill=255,anchor='mm');u=np.clip((np.arange(H)-(y-s*.4))/(s*.8),0,1)[:,None,None];a=np.broadcast_to(np.array(c1)*(1-u)+np.array(c2)*u,(H,W,3)).copy();a[int(y-s*.3):int(y-s*.17)]=np.minimum(255,a[int(y-s*.3):int(y-s*.17)]+55);o.paste(Image.fromarray(a.astype(np.uint8)),(0,0),m);y+=int(s*1.02)
        d=ImageDraw.Draw(o)
    o.save(sal)
if __name__=='__main__':
    a=lambda p,t:Image.open(__import__('io').BytesIO(__import__('subprocess').run(['ffmpeg','-v','error','-ss',str(t),'-i',p,'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout))
    V9,V5=sys.argv[1:3];T9,T5,FT=map(float,sys.argv[3:6])
    ph=a(V9,FT).convert('RGBA').rotate(-1.4,resample=Image.BICUBIC).crop((185,310,895,1380)).resize((350,527),Image.LANCZOS);mk=Image.new('RGBA',(390,567),(236,222,196,255));mk.paste(ph,(20,20));ph=mk;poster(a(V9,T9),'¿QUIÉN ES ESE BEBÉ?',['LA MANSIÓN'],(255,236,130),(245,140,20),(70,20,60),A+'/estilo_ia/portadas/cap9.png',(Image.composite(ph,Image.new('RGBA',ph.size),Image.new('L',ph.size,255)).rotate(-6,expand=True,resample=Image.BICUBIC),(610,740)))
    poster(a(V5,T5),'NADIE LO VA A NOTAR...',['LA NOVIA','NARANJA'],(255,225,110),(255,120,10),(110,10,30),A+'/estilo_ia/portadas/herencia5.png')
