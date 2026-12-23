# fondos 3D de las portadas: python portada3d.py carpeta 1,2,3,4 [escala]
import sys
from escenas import *
o=sys.argv[1];K_=float(sys.argv[3]) if len(sys.argv)>3 else 1
def cc(q,**k):return dict(k)
for c in sys.argv[2].split(','):
    toma('stomach',.5,.3,TOT-1);t=.6
    if c=='6':
        ver('panteon','luz6','fiesta','beto',*CAL);y=-1.6;confeti(1.3,0,y+.6)
        B.pon((-.40,y,0),.12,(.02,.10,.12),R=(-.48,-.28,1.60),L=(.36,-.42,1.44),cara=cc('beto',br=-1.,bh=1.,ab=1.45,boca='A',gx=.7))
        cal('calaca',.66,y+1.0,.42,-.22,cab=(.10,-.08,0),R=(-.55,-.45,1.45),L=(.55,-.40,1.72),cara=cc('calaca',ab=1.2,bh=.8,boca='feliz'))
        cal('flaca',-1.05,y+2.3,.45,.2,cab=(0,.1,0),R=(-.5,-.3,1.7),L=(.5,-.3,1.3),cara=cc('flaca',ab=1.1,boca='feliz'));cal('musico',1.75,y+2.6,.35,-.3,R=(-.5,-.3,1.3),L=(.5,-.3,1.7),cara=cc('musico',ab=1.1,boca='feliz'))
        luces('panteon',(-.1,y,0),0,1.1,1.1);p=(0,y)
    for q in(SALA[0],BOD[0],DES[0],A['lb'],NOC[0]):q.data.use_shadow=False
    z=1.83 if c!='1' else 1.9;cam((.08,p[1]-4.75,1.36),(.08,p[1],z-.20),41)
    def r(f):SC.render.filepath=f;bpy.ops.render.render(write_still=True)
    SC.render.resolution_x=int(1080*K_);SC.render.resolution_y=int(1920*K_);SC.eevee.taa_render_samples=48 if K_>.9 else 6;IS=SC.render.image_settings;IS.file_format='JPEG';IS.quality=98;r(f'{o}/p{c}.jpg')
    ver('beto','calaca') # silueta para que se salgan del marco
    SC.render.film_transparent=True;IS.file_format='PNG';IS.color_mode='RGBA';SC.eevee.taa_render_samples=16;r(f'{o}/a{c}.png');SC.render.film_transparent=False;IS.color_mode='RGB'
sys.stdout.flush();os._exit(0)
