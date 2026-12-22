import sys,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from escena import *
d=sys.argv[1];s=preparar(12,540,960);DEC[d]();luces(d)
if d!='refri':luz('sala',(0,-3,7),(0,2,1.5),5,380,'#ffd9a8')
L=dict(boda=[('fresa',-.95,.35),('coco',0,0),('platano',1.0,-.35)],puerta=[('pina',0,0)],refri=[('fresa',-.95,.3),('mango',.95,-.3)])[d]
for q,x,g in L:
    f=Fruta(q);f.pose(dict(giro=g,so=.8),1);f.root.location=(x,1.9 if q=='coco' else .4,.22 if q=='coco' else 0)
c=s.camera;c.location=(0,-9.5,2.4);c.rotation_euler=(math.radians(88),0,0);c.data.lens=40;c.data.sensor_fit='VERTICAL';c.data.sensor_height=36
s.render.filepath=sys.argv[2];bpy.ops.render.render(write_still=True)
