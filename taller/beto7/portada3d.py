# fondo 3D de la portada: python portada3d.py carpeta 7 [escala]
import sys
from escenas import *
o=sys.argv[1];c='7';K_=float(sys.argv[3]) if len(sys.argv)>3 else 1
def cc(q,**k):return dict(k)
toma('jefe7',.5,.3,TOT-1);y=-1.6;ver('local','luz6','beto','doble')
B.pon((-.50,y-.05,0),.14,(.02,.08,.10),R=(-.48,-.28,1.60),L=(.34,-.46,1.42),cara=cc('beto',br=-1.,bh=1.,ab=1.45,boca='A',gx=.7))
dob(.56,y+.45,.22,-.16,cab=(.08,-.06,0),R=(-.16,-.50,1.22),L=(.16,-.50,1.22),cara=cc('doble',ab=.8,br=.9,boca='sonrie',rojo=1))
luces('panteon',(0,y,0),0,1.05,1.2);A['p4'].data.color=rgb('ff2a2a')[:3];A['p4'].location=(.9,y-.6,.6);A['p4'].data.energy=22
for x in G7:x.data.energy*=.55
for q in(SALA[0],BOD[0],DES[0],A['lb'],NOC[0]):q.data.use_shadow=False
cam((.05,y-4.75,1.36),(.05,y,1.63),41)
def r(f):SC.render.filepath=f;bpy.ops.render.render(write_still=True)
SC.render.resolution_x=int(1080*K_);SC.render.resolution_y=int(1920*K_);SC.eevee.taa_render_samples=48 if K_>.9 else 6;IS=SC.render.image_settings;IS.file_format='JPEG';IS.quality=98;r(f'{o}/p{c}.jpg')
ver('beto','doble');SC.render.film_transparent=True;IS.file_format='PNG';IS.color_mode='RGBA';SC.eevee.taa_render_samples=16;r(f'{o}/a{c}.png')
sys.stdout.flush();os._exit(0)
