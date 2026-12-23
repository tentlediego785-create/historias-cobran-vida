# mejora de detalle con Real-ESRGAN en CPU: sale al doble de tamano
import ncnn,numpy as np,sys,time,os
from PIL import Image
M='esr/realesrgan_ncnn_py/models/realesrgan-x4plus';net=ncnn.Net();net.opt.num_threads=4;net.load_param(M+'.param');net.load_model(M+'.bin')
for n in sys.argv[1:]:
    if os.path.exists(f'ia/p/{n}2.png'):continue
    a=np.asarray(Image.open(f'ia/p/{n}.png').convert('RGB')).astype(np.float32)/255;H,W=a.shape[:2];o=np.zeros((H*2,W*2,3),np.uint8);T,P=200,10;t0=time.time()
    b=np.pad(a,((P,P),(P,P),(0,0)),'reflect')
    for y in range(0,H,T):
        for x in range(0,W,T):
            h=min(T,H-y);w=min(T,W-x);c=b[y:y+h+2*P,x:x+w+2*P].transpose(2,0,1).copy()
            with net.create_extractor() as e:
                e.input('data',ncnn.Mat(c).clone());r,m=e.extract('output')
            r=np.array(m).transpose(1,2,0);r=np.clip(r[4*P:4*(P+h),4*P:4*(P+w)],0,1)*255
            r=np.asarray(Image.fromarray(r.astype(np.uint8)).resize((w*2,h*2),Image.LANCZOS));o[y*2:(y+h)*2,x*2:(x+w)*2]=r
        print(n,y,round(time.time()-t0),flush=True)
    Image.fromarray(o).save(f'ia/p/{n}2.png')
