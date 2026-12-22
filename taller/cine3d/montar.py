# montar.py N CARPETA_VOZ CARPETA_CUADROS SALIDA.mp4 [solo escenas...] : une las escenas, títulos, subtítulos y sonido
import sys,os,re,json,subprocess,numpy as np,importlib.util
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
A=os.path.dirname(os.path.abspath(__file__));N,VZ,FR,OUT=sys.argv[1:5];W,H,F=1080,1920,30
src=open(f'{A}/escenas{N}.py').read();ns={};exec(re.search(r'^CORTES=.*$',src,re.M).group(0),ns);CO,FIN=ns['CORTES'],ns['FIN'];TI=json.load(open(f'{A}/titulos{N}.json'))
SUB=json.loads(re.search(r'SUB=(\[.*?\]),ENV=',open(VZ+'/datos.js').read()).group(1))
ini=[round(c[1]*F) for c in CO]+[round(FIN*F)];LLU=TI.get('_lluvia',[])
def clip(i):
    k=CO[i][0];n=ini[i+1]-ini[i];o=f'{FR}/c{k}.mp4'
    if os.path.exists(o):return o
    mi='minterpolate=fps=30:mi_mode=blend' if k in LLU else 'minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none'
    if k in TI.get('_claras',[]):mi='eq=gamma=1.75:saturation=1.05,'+mi
    fl=f"{mi},scale={W}:{H}:flags=lanczos,unsharp=5:5:.55:5:5:0,curves=m='0/0 .25/.225 .75/.79 1/1',colorbalance=rs=-.03:bs=.045:rh=.035:bh=-.035,split[a][b];[b]scale=270:480,curves=m='0/0 .62/0 1/1',gblur=9,scale={W}:{H}[g];[a][g]blend=all_mode=screen:all_opacity=.42,vignette=PI/5.2,noise=alls=5:allf=t,tpad=stop_mode=clone:stop=30"
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','15','-i',f'{FR}/{k}/%04d.jpg','-filter_complex',fl,'-frames:v',str(n),'-c:v','libx264','-preset','ultrafast','-crf','10','-pix_fmt','yuv420p','-threads','2',o],check=True);return o
solo=sys.argv[5:];idx=[i for i in range(len(CO)) if not solo or CO[i][0] in solo]
with ThreadPoolExecutor(2) as ex:cl=list(ex.map(clip,idx))
def fuente(z,p=900):f=ImageFont.truetype(A+'/../mont.ttf',z);f.set_variation_by_axes([p]);return f
def sombra(im,r=7,a=.85):
    from PIL import ImageFilter
    al=im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,int(v*1.7*a)));b=Image.new('RGBA',im.size,(0,0,0,0));b.putalpha(al);return Image.alpha_composite(b,im)
def sub(s):
    f=fuente(84);w=f.getlength(s)
    if w>900:f=fuente(int(84*900/w))
    im=Image.new('RGBA',(W,190),(0,0,0,0));ImageDraw.Draw(im).text((W/2,95),s,font=f,fill=(255,255,255,255),anchor='mm',stroke_width=5,stroke_fill=(8,10,16,235));return sombra(im,9)
def titulo(a,b):
    f=fuente(78);w=f.getlength(a);z=min(78,int(78*940/w)) if w>940 else 78;f=fuente(z);im=Image.new('RGBA',(W,260),(0,0,0,0));d=ImageDraw.Draw(im);d.text((W/2,96),a,font=f,fill='white',anchor='mm')
    if b:d.text((W/2,172),b,font=fuente(35,650),fill=(236,240,245,255),anchor='mm')
    return sombra(im,12,.8)
S=[(q[1],q[2],np.asarray(sub(q[0])).astype(np.float32)) for q in SUB];TT={}
for i,(k,_) in enumerate(CO):
    if k in TI:a,b,r=(TI[k]+[.12])[:3];TT[i]=(CO[i][1]+r,(CO[i+1][1] if i+1<len(CO) else FIN),np.asarray(titulo(a,b)).astype(np.float32))
def pega(fr,im,y,al):
    h=im.shape[0];a=im[...,3:]/255*al;r=fr[y:y+h];fr[y:y+h]=(r*(1-a)+im[...,:3]*a).astype(np.uint8)
aud=['-i',VZ+'/mix3d.wav'] if os.path.exists(VZ+'/mix3d.wav') and not solo else []
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-',*aud,'-c:v','libx264','-preset','fast','-crf','19','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p',*(['-c:a','aac','-b:a','192k'] if aud else []),'-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for i,c in zip(idx,cl):
    d=subprocess.Popen(['ffmpeg','-v','error','-i',c,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for g in range(ini[i],ini[i+1]):
        b=d.stdout.read(W*H*3)
        if len(b)==W*H*3:fr=np.frombuffer(b,np.uint8).reshape(H,W,3).copy();ult=fr.copy()
        else:fr=ult.copy();print('falta cuadro',CO[i][0],g)
        t=g/F
        if i in TT and t>=TT[i][0]:pega(fr,TT[i][2],250,min(1,(t-TT[i][0])/.3))
        for a,z,im in S:
            if a-.03<=t<z-.03:pega(fr,im,1290,min(1,(t-a+.05)/.09))
        if t<.12:fr=(fr*(t/.12)).astype(np.uint8)
        enc.stdin.write(fr.tobytes())
    d.stdout.close();d.wait()
enc.stdin.close();enc.wait();print('hecho',OUT)
