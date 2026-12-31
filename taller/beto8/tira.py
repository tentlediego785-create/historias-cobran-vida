# prueba de movimiento: python tira.py carpeta resto modulo tomas  (6 momentos de cada toma)
import sys
from escenas import *
o,a,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);so=sys.argv[4].split(',');os.makedirs(o,exist_ok=True)
for i,n in enumerate(so):
    if i%m!=a:continue
    j=[x[1] for x in T].index(n)
    for k in range(5):cuadro(T[j][0]+(FIN[j]-T[j][0])*(k+.4)/5,f'{o}/{i:02d}_{k}_{n}.jpg',216,384,2)
