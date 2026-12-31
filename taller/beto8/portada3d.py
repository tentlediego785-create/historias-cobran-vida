# fondo 3D de la portada: python portada3d.py carpeta 8 [escala]
import sys
from escenas import *
o=sys.argv[1];c='8';K_=float(sys.argv[3]) if len(sys.argv)>3 else 1
def cc(q,**k):return dict(k)
toma('newyear',.5,.3,TOT-1);y=-1.6;ver('local','luz6','globos','beto','cono','mama','chancla2','confeti')
B.pon((-.56,y-.15,0),.16,(.02,.10,.10),R=(-.48,-.28,1.60),L=(.40,-.44,1.50),cara=cc('beto',br=-1.,bh=1.,ab=1.45,boca='A',gx=.8))
p=V((.46,-.46,1.66));mama(0,.54,y+.02,.02,-.20,cab=(.02,-.08,0),R=(-.42,-.30,1.0),mR='puno',L=tuple(p),mL='puno',cara=cc('mama',ab=.8,br=1.3,boca='A',gx=-.6));ch((p.x,p.y-.08,p.z+.26),(1.35,.25,.1),O.r,1.7)
luces('panteon',(0,y,0),0,.86,1.2)
for x in G7:x.data.energy*=.6
for q in(SALA[0],BOD[0],DES[0],A['lb'],NOC[0]):q.data.use_shadow=False
cam((.05,y-4.75,1.36),(.03,y,1.63),41)
def r(f):SC.render.filepath=f;bpy.ops.render.render(write_still=True)
SC.render.resolution_x=int(1080*K_);SC.render.resolution_y=int(1920*K_);SC.eevee.taa_render_samples=48 if K_>.9 else 6;IS=SC.render.image_settings;IS.file_format='JPEG';IS.quality=98;r(f'{o}/p{c}.jpg')
ver('beto','cono','mama','chancla2');SC.render.film_transparent=True;IS.file_format='PNG';IS.color_mode='RGBA';SC.eevee.taa_render_samples=16;r(f'{o}/a{c}.png')
sys.stdout.flush();os._exit(0)
