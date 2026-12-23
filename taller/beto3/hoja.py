# muestra: python hoja.py carpeta resto modulo [solo,estas]
import sys
from escenas import *
o,a,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);so=sys.argv[4].split(',') if len(sys.argv)>4 else None
os.makedirs(o,exist_ok=True)
for i,x in enumerate(T):
    if (so and x[1] not in so) or i%m!=a:continue
    t=time.time();cuadro(x[0]+(FIN[i]-x[0])*.62,f'{o}/{i:02d}_{x[1]}.jpg',360,640,4);print('T',x[1],round(time.time()-t,1),flush=True)
