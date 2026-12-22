from lib3d import *
import time
q=sys.argv[1];t=time.time();escena(540,960,16)
if q=='a':
    cielo('nubes',0,1,4);p=b25();anim(p,lambda t:((t*8,0,0),(.15,-.04,.1)),1);camara(lambda t:((13+t*8,-17,3),(t*8+.5,0,0)),1,42)
if q=='b':
    cielo('gris',.6,1,3);mar(1,2.2,16);p=portaaviones(15,14);camara(lambda t:((190,-95,34),(10,0,14)),1,50)
if q=='c':
    cielo('gris',.6,1,3);mar(1,2.2,16);p=b25(1);p.location=(300,0,30);p.rotation_euler=(0,-.12,0);c=portaaviones(4);camara(lambda t:((324,-14,24),(294,1,30)),1,36);rocio(1,(130,0,3),20,12,14)
if q=='d':
    cielo('dia',0,1,4);mar(1,.6,7,col=(.02,.09,.10));p=acorazado();camara(lambda t:((130,-90,16),(5,0,16)),1,42);columna(1,(0,0,20),130,22,20,fuego=16);explosion(1,-.15,(45,0,14),18)
print('listo',time.time()-t);render(sys.argv[2],1/12*0,[0]);os.rename(f'{sys.argv[2]}/0000.jpg',f'{sys.argv[2]}/{q}.jpg');print('T',q,time.time()-t)
