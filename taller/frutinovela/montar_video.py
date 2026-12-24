# montar_video.py capN salida.mp4 : junta las escenas de video de IA (ESC/t0.mp4, t1.mp4...) a 1080x1920 con subtitulos y OBRA/mezcla.wav
import sys,os,importlib,subprocess;A=sys.argv[:];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,montar as M,letras_ia as L
from PIL import Image
C=M.C;W,H,FPS=1080,1920,24;V=os.environ['ESC'];O=os.environ['OBRA'];N=int(C.DUR*FPS)
def cuadros(k):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'{V}/t{k}.mp4','-vf',f'fps={FPS},hqdn3d=1:1:2:2,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},unsharp=9:9:.8,eq=saturation=1.05:contrast=1.03','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);u=None
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        u=b;yield b
    while True:yield u  # si la escena se queda corta, se sostiene el ultimo cuadro
pr=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {O}/mezcla.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 -c:a aac -b:a 192k -shortest -movflags +faststart {A[2]}'.split(),stdin=subprocess.PIPE)
k=-1
for n in range(N):
    t=n/FPS;q=next(i for i,p in enumerate(C.PLANOS) if t<p['t1'])
    if q!=k:k=q;g=cuadros(k)
    im=Image.frombytes('RGB',(W,H),next(g)).convert('RGBA');L.letras(im,t,M,C);im=im.convert('RGB')
    if t>C.DUR-.3:im=im.point(lambda v,z=max(0,(C.DUR-t)/.3):int(v*z))
    pr.stdin.write(im.tobytes())
pr.stdin.close();sys.exit(pr.wait())
