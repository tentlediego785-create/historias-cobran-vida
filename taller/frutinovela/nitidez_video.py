# nitidez_video.py entrada.mp4 salida.mp4 [modelos] : limpia y sube al doble una escena de 480p (Real-ESRGAN animevideov3, ncnn, ~1,4 s por cuadro). Mezcla 25% del original para no perder textura
import ncnn,numpy as np,sys,subprocess,json,os
from PIL import Image
a,b=sys.argv[1:3];M=(sys.argv[3] if len(sys.argv)>3 else 'esr/realesrgan_ncnn_py/models')+'/realesr-animevideov3-x2'
net=ncnn.Net();net.opt.num_threads=4;net.load_param(M+'.param');net.load_model(M+'.bin')
s=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','json',a]))['streams'][0];W,H=s['width'],s['height']
r=subprocess.Popen(['ffmpeg','-v','error','-i',a,'-vf','fps=24','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {2*W}x{2*H} -r 24 -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -f mp4 {b}.tmp'.split(),stdin=subprocess.PIPE)
# ncnn ensucia a veces la esquina de arriba a la izquierda: ahi se usa el original
yy,xx=np.mgrid[0:2*H,0:2*W];K=.75*np.clip((np.maximum(yy,xx)-68)/20,0,1)[...,None].astype(np.float32)
while len(d:=r.stdout.read(W*H*3))==W*H*3:
    x=np.frombuffer(d,np.uint8).reshape(H,W,3);g=np.asarray(Image.fromarray(x).resize((2*W,2*H),Image.LANCZOS),np.float32)
    q=ncnn.Mat((x.astype(np.float32)/255).transpose(2,0,1).copy()).clone()
    with net.create_extractor() as e:
        e.input('data',q);_,m=e.extract('output');o=np.array(m).transpose(1,2,0)*255
    w.stdin.write(np.clip(np.nan_to_num(o)*K+g*(1-K),0,255).astype(np.uint8).tobytes())
w.stdin.close();w.wait();os.replace(b+'.tmp',b)
