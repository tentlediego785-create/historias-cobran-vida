# dibujar.py cap modo : modo "fondos" (una imagen por plano), "k/n" (cuadros, reparto entre n procesos) o "muestra"
import sys,os,time,importlib;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from escena import *
from escena import _l
C=importlib.import_module(sys.argv[1]);O=os.environ['OBRA'];FPS=24;M=1.12;modo=sys.argv[2];os.makedirs(O+'/c',exist_ok=True);solo=[int(a) for a in sys.argv[3:]]
VOC=dict(a=(1,1),á=(1,1),e=(.6,1.1),é=(.65,1.1),i=(.35,1.18),í=(.38,1.18),o=(.8,.68),ó=(.85,.68),u=(.45,.52),ú=(.45,.52),m=(0,.95),b=(0,.95),p=(0,.95),f=(.12,1),v=(.08,1));
def boca(q,t):
    A=W=S=0
    for d,w in((-.045,.25),(0,.5),(.045,.25)):
        x=(0,1);u=t+d+.03
        for f in C.F:
            if f['q']==q and f['ini']-.05<u<f['fin']+.05:
                for l,a,b in f['letras']:
                    if a<=u<b:x=VOC.get(l.lower(),(.28,1) if l.isalpha() else ((.2,1) if l==' ' and b-a<.13 else (0,1)));break
        A+=x[0]*w;W+=x[1]*w
    return A,W
def habla(q,t):return any(f['q']==q and f['ini']<t<f['fin'] for f in C.F)
def mezcla(a,b,k):
    r={}
    for n in set(a)|set(b):
        d=dict(an=1,so=.5,lid=.12,lidb=.1).get(n,0);x=a.get(n,d);y=b.get(n,d)
        if n in('rL','rR'):
            z=b.get(n) if k>.5 else a.get(n)
            if z is not None:r[n]=z
        elif isinstance(x,tuple) or isinstance(y,tuple):x=x or y;y=y or x;r[n]=tuple(p+(q-p)*k for p,q in zip(x,y))
        elif n=='lagr':r[n]=b.get(n,0) if k>.5 else a.get(n,0)
        else:r[n]=x+(y-x)*k
    return r
def pose(p,t,s):
    K=p['keys'];r=dict(K[0][1])
    for a,b in zip(K,K[1:]):
        k=max(0,min(1,(t-b[0])/.26))
        if k>0:e=1+2.2*(k-1)**3+1.2*(k-1)**2;r=mezcla(dict(r),b[1],e)
    q=p['q'];h=sum(map(ord,q));ab,an=boca(q,t);ha=habla(q,t)
    if ha:r['ab']=ab;r['an']=an*r.get('an',1);r['so']=r.get('so',.5)*(.75 if ab>.3 else 1)
    v=1.0 if ha else .35
    r['sq']=r.get('sq',0)+.012*math.sin(t*2.6+h)+(.03*(ab-.4) if ha else 0);r['incl']=r.get('incl',0)+.022*v*math.sin(t*3.1+h);r['giro']=r.get('giro',0)+.05*v*math.sin(t*1.9+h*2);r['cab']=r.get('cab',0)+.03*v*math.sin(t*4.3+h)
    for n,g in(('mL',0),('mR',2)):
        x=r.get(n)
        if x:r[n]=(x[0]+.03*v*math.sin(t*3.7+g),x[1],x[2]+.05*v*math.sin(t*4.9+g+h))
    b=(t+h*.37)%2.7
    if b<.17 and r.get('lid',.12)<.8 and r.get('ceja',0)<1.2:k=1-abs(b-.085)/.085;r['lid']=r.get('lid',.12)*(1-k)+1.02*k;r['lidb']=r.get('lidb',.1)*(1-k)+.45*k
    return r
s=preparar(int(os.environ.get('MF','12')) if modo=='fondos' else int(os.environ.get('MU','5')));cam=s.camera;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
def camara(pl,z,dx=0,dy=0):
    p,m,al=pl['cam'];d=(Vector(m)-Vector(p));cam.location=p;cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.data.lens=36*d.length/al*z;cam.data.shift_x=dx;cam.data.shift_y=dy;return d.length
def mov(pl,t):
    k=(t-pl['t0'])/(pl['t1']-pl['t0']);z=pl['zoom'](k);dx=.0035*math.sin(t*1.3)+.002*math.sin(t*2.9);dy=.003*math.sin(t*1.7+1);return z,dx,dy
if modo=='fondos':
    H={};s.render.resolution_x=round(1080*M/2)*2;s.render.resolution_y=round(1920*M/2)*2
    for i,pl in enumerate(C.PLANOS):
        f=f'{O}/f{i:02}.png'
        if os.path.exists(f) or(solo and i not in solo):continue
        for d,g in H.items():
            for o in g:o.hide_render=True
        if pl['dec'] not in H:
            a=set(bpy.data.objects);DEC[pl['dec']]();H[pl['dec']]=[o for o in bpy.data.objects if o not in a]
        for o in H[pl['dec']]:o.hide_render=False
        luces(pl['luz'],(0,1.2,1.6));
        if pl['dec']!='refri':luz('sala',(0,-3,7),(0,2,1.5),5,(300 if pl['luz']!='misterio' else 70),'#ffdcb4' if pl['luz']!='misterio' else '#8f8cff')
        elif 'sala' in _l:_l['sala'].data.energy=0
        mt=bpy.data.materials.get('cielo')
        if mt:mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.7 if pl['luz']=='misterio' else 2.6
        d=camara(pl,1/M);al=pl['cam'][2];cam.data.dof.use_dof=True;cam.data.dof.focus_distance=d;cam.data.dof.aperture_fstop=max(.1,(.16 if al<4 else .9)*cam.data.lens/50)
        s.render.filepath=f;t=time.time();bpy.ops.render.render(write_still=True);print('FONDO',i,round(time.time()-t,1),flush=True)
    sys.exit()
s.render.film_transparent=True;FF={};ult=None
catch=malla('piso',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],mat('gris','#888888',.9));catch.is_shadow_catcher=True
N=int(C.DUR*FPS)
def cuadro(n,f):
    global ult
    t=n/FPS;i=next(i for i,p in enumerate(C.PLANOS) if t<p['t1'] or i==len(C.PLANOS)-1);pl=C.PLANOS[i]
    if ult!=i:
        ult=i;qs=[p['q'] for p in pl['pers']]
        for q in qs:
            if q not in FF:FF[q]=Fruta(q)
        for q,o in FF.items():o.ver(q in qs)
        luces(pl['luz'],(0,.2,1.6))
        if pl.get('oscuro'):luz('k',(-.9,-5.5,2.3),(0,0,1.4),1.6,300,'#ffdcc0')
        catch.hide_render=not pl.get('sombra');catch.location.z=pl.get('sombra',0)
    z,dx,dy=mov(pl,t);camara(pl,z,dx,dy)
    for p in pl['pers']:
        o=FF[p['q']];r=pose(p,t,s);o.pose(r,t);x,y,zz=p['pos']
        if pl.get('entra'):
            a,b=pl['entra'];k=min(1,(t-pl['t0'])/b);y+=a*(1-k)**2;zz+=.12*abs(math.sin(k*3*pi))*(1-k*.5);
        o.root.location=(x,y,zz)
    s.render.filepath=f;bpy.ops.render.render(write_still=True)
if modo=='muestra':
    L=solo or range(len(C.PLANOS))
    for i in L:p=C.PLANOS[i];cuadro(int((p['t0']+(p['t1']-p['t0'])*.6)*FPS),f'{O}/m{i:02}.png')
else:
    k,n=map(int,modo.split('/'));t=time.time();c=0
    # se reparte por planos para no reconstruir la escena a cada cuadro
    for j in range(N):
        i=next((i for i,p in enumerate(C.PLANOS) if j/FPS<p['t1']),len(C.PLANOS)-1)
        if i%n!=k or(solo and i not in solo):continue
        f=f'{O}/c/{j:05}.png'
        if os.path.exists(f):continue
        cuadro(j,f[:-4]+'_.png');os.rename(f[:-4]+'_.png',f);c+=1
        if c%50==0:print(k,c,j,round((time.time()-t)/c,2),flush=True)
    print('LISTO',k,c)
