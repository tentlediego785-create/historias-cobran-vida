# render completo: python hacer.py carpeta resto modulo tanda  (se puede cortar y seguir; termina con 9 si falta)
import sys
from escenas import *
o,a,m,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(o,exist_ok=True)
F=[i for i in range(a,int(TOT*FPS)+1,m) if not os.path.exists(f'{o}/{i:05d}.jpg')]
for i in F[:n]:
    cuadro(i/FPS,f'{o}/{i:05d}.jpg');print('MAPAS',sum(1 for _ in open('/proc/self/maps')),'FD',len(os.listdir('/proc/self/fd')),flush=True)
sys.stdout.flush();os._exit(9 if len(F)>n else 0)
