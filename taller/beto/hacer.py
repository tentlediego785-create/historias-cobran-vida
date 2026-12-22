# render completo: python hacer.py carpeta resto modulo  (se puede cortar y seguir)
import sys
from escenas import *
o,a,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(o,exist_ok=True)
for i in range(a,int(TOT*FPS)+1,m):
    f=f'{o}/{i:05d}.jpg'
    if not os.path.exists(f):cuadro(i/FPS,f)
