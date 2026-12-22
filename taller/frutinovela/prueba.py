# prueba.py salida.png [fruta..] : retrato de los personajes
import sys,time,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from frutas import *
from escena import preparar,luces
preparar(int(os.environ.get('MU','12')));luces('boda')
L=sys.argv[2:] or['fresa','platano','coco','pina','mango','manzana']
E_=dict(fresa=dict(so=1,ab=.5,cang=-.1,gx=.3),platano=dict(ab=1,so=-.3,ceja=1.2,lid=-.05,cang=.3,lagr=1),coco=dict(so=.3),pina=dict(ab=.7,so=-.8,cang=-.45,linc=-.3,lid=.3,mR=(.95,-.8,1.7)),mango=dict(so=.9,lid=.42,ceja=.5,an=1.1),manzana=dict(so=.4,lid=.35))
for i,q in enumerate(L):
    f=Fruta(q);f.pose(E_[q],1.3);f.root.location=((i%3-1)*2.5 if len(L)>1 else 0,0,-(i//3)*3.7)
s=bpy.context.scene;c=s.camera;n=len(L)
if n>1:c.location=(0,-22,-.5);c.data.lens=50;c.data.ortho_scale=7.6;c.data.type='ORTHO';s.render.resolution_x=1200;s.render.resolution_y=1160
c.rotation_euler=(pi/2,0,0);s.render.film_transparent=False;s.render.filepath=sys.argv[1];t=time.time();bpy.ops.render.render(write_still=True);print('T',time.time()-t)
