# fondos 3D de las portadas: python portada3d.py carpeta 1,2,3,4 [escala]
import sys
from escenas import *
o=sys.argv[1];K_=float(sys.argv[3]) if len(sys.argv)>3 else 1
def cc(q,**k):return dict(k)
for c in sys.argv[2].split(','):
    toma('what',.5,.3,TOT-1);t=.6
    if c=='5':
        ver('sala','beto','chuy','abierta');y=-.8;rojo(1);brilloC(.75)
        B.pon((-.40,y,0),.12,(.02,.10,.12),R=(-.48,-.28,1.60),L=(.36,-.42,1.44),cara=cc('beto',br=-1.,bh=1.,ab=1.45,boca='A',gx=.7))
        fant(t,.74,y+1.1,.62,-.25,cab=(.12,-.08,0),R=(-.55,-.45,1.55),L=(.52,-.45,1.70),mL='puno',cara=cc('chuy',br=1.5,ab=.85,boca='S'));luces('sala',(-.1,y,0),0,1.05,1.1);SALA[3].data.energy=60;SALA[3].data.color=rgb('ff3a22')[:3];SALA[3].location=(.7,y-.1,1.9);p=(0,y);COL['abierta'].hide_render=True
    for q in(SALA[0],BOD[0],DES[0],A['lb']):q.data.use_shadow=False
    z=1.83 if c!='1' else 1.9;cam((.08,p[1]-4.75,1.36),(.08,p[1],z-.20),41)
    def r(f):SC.render.filepath=f;bpy.ops.render.render(write_still=True)
    SC.render.resolution_x=int(1080*K_);SC.render.resolution_y=int(1920*K_);SC.eevee.taa_render_samples=48 if K_>.9 else 6;IS=SC.render.image_settings;IS.file_format='JPEG';IS.quality=98;r(f'{o}/p{c}.jpg')
    ver('beto','chuy') # silueta para que se salgan del marco
    SC.render.film_transparent=True;IS.file_format='PNG';IS.color_mode='RGBA';SC.eevee.taa_render_samples=16;r(f'{o}/a{c}.png');SC.render.film_transparent=False;IS.color_mode='RGB'
sys.stdout.flush();os._exit(0)
