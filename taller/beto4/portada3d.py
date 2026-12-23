# fondos 3D de las portadas: python portada3d.py carpeta 1,2,3,4 [escala]
import sys
from escenas import *
o=sys.argv[1];K_=float(sys.argv[3]) if len(sys.argv)>3 else 1
def cc(q,**k):return dict(k)
for c in sys.argv[2].split(','):
    toma('ustedes' if c in'24' else 'phew' if c=='3' else 'haunted',.5,.3,TOT-1);t=.6
    if c=='1':
        ver('calle','beto','chuy','caja');em(A['luzv'],3.2);y=-6.0
        B.pon((-.40,y,0),.12,(.02,.08,.12),R=(-.42,-.52,1.02),L=(.24,-.52,1.02),cara=cc('beto',br=-1.,bh=1.,ab=1.45,boca='A',gx=.7));cajita();A['caja'].location=(0,-.55,1.02)
        fant(t,.74,y+1.15,.62,-.25,cab=(.12,-.08,0),R=(-.55,-.45,1.75),L=(.55,-.45,1.75),cara=cc('chuy',br=1.,ab=1.1,boca='S'));brilloC(.75)
        luces('calle',(-.1,y,0),0,1.25,1.2);A['s4'].data.energy=60;p=(0,y)
    if c=='2':
        for i in range(4):A[f's{i+1}']=BOD[i]
        ver('bodega','foco','beto','lola','chancla');bodega(1);y=1.4
        B.pon((-.40,y,0),.12,(.02,.10,.12),R=(-.50,-.30,1.55),L=(.42,-.40,1.45),cara=cc('beto',br=-1.,bh=1.,ab=1.45,boca='A',gx=.7))
        lola(t,.76,y+1.1,.60,-.25,cab=(.12,-.06,0),R=(-.50,-.40,1.5),L=(.50,-.45,1.66),mL='puno',cara=cc('lola',br=1.2,ab=1.05,boca='S'));chan((.50,-.52,1.86),(1.35,.2,-.1),L.r,1.25);brilloL(.6)
        luces('sala',(-.1,y,0),0,.95,1.);BOD[3].data.energy=40;p=(0,y)
    if c=='3':
        desvan(1);ver('desvan','baul','beto','michi');y=1.0;A['baul'].location=(.66,y+.75,.21);A['baul'].rotation_euler=(0,0,pi)
        B.pon((-.42,y,0),.15,(.0,.10,.18),R=(-.50,-.30,1.58),L=(.40,-.42,1.30),cara=cc('beto',br=-.8,bh=1.,ab=1.45,boca='A',gx=.8))
        M.pon((.66,y+.70,.80),-.2,esc=.98,cab=(.04,-.08,0),R=(-.10,-.44,1.18),L=(.55,-.12,1.02),cara=cc('michi',ab=.75,bh=.5,boca='sonrie'));luces('sala',(-.1,y,0),0,1.05,1.);p=(0,y)
    if c=='4':
        ver('sala','beto','mama','hueco','chancla');y=-.8
        B.pon((-.40,y,0),.12,(.02,.10,.12),R=(-.48,-.28,1.60),L=(.40,-.36,1.50),cara=cc('beto',br=-1.,bh=1.,ab=1.45,boca='A',gx=.7,lag=.5))
        O.pon((.72,y+.95,.66),-.25,esc=.92,cab=(.10,-.06,0),R=(-.52,.0,.98),mR='puno',L=(.50,-.42,1.68),mL='puno',cara=cc('mama',br=1.3,ab=.95,boca='S'));chan((.50,-.50,1.88),(1.35,.2,-.1),O.r,1.3)
        luces('sala',(-.1,y,0),0,1.05,1.1);p=(0,y)
    for q in(SALA[0],BOD[0],DES[0],A['lb']):q.data.use_shadow=False
    z=1.83 if c!='1' else 1.9;cam((.08,p[1]-4.75,1.36),(.08,p[1],z-.20),41)
    def r(f):SC.render.filepath=f;bpy.ops.render.render(write_still=True)
    SC.render.resolution_x=int(1080*K_);SC.render.resolution_y=int(1920*K_);SC.eevee.taa_render_samples=48 if K_>.9 else 6;IS=SC.render.image_settings;IS.file_format='JPEG';IS.quality=98;r(f'{o}/p{c}.jpg')
    ver(*{'1':('beto','chuy','caja'),'2':('beto','lola','chancla'),'3':('beto','michi'),'4':('beto','mama','chancla')}[c]) # silueta para que se salgan del marco
    SC.render.film_transparent=True;IS.file_format='PNG';IS.color_mode='RGBA';SC.eevee.taa_render_samples=16;r(f'{o}/a{c}.png');SC.render.film_transparent=False;IS.color_mode='RGB'
sys.stdout.flush();os._exit(0)
