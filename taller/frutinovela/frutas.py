# frutas.py : personajes de fruta hechos por codigo (Blender / Cycles). Frente = -Y, alto en Z.
import bpy,math,random
import numpy as np
from mathutils import Vector,Euler
from mathutils.bvhtree import BVHTree
pi=math.pi
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in c)
_m={}
def mat(n,col='#ffffff',rough=.45,sss=0,metal=0,coat=0,attr=False,alpha=1,emit=0,bump=0,bs=8,sheen=0):
    if n in _m:return _m[n]
    m=bpy.data.materials.new(n);nt=m.node_tree
    if not nt: m.use_nodes=True;nt=m.node_tree
    b=nt.nodes.get('Principled BSDF');I=b.inputs;I['Base Color'].default_value=(*lin(col),1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
    I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.25,.09,.05);I['Subsurface Scale'].default_value=.35;I['Alpha'].default_value=alpha;I['Sheen Weight'].default_value=sheen
    if emit:I['Emission Color'].default_value=(*lin(col),1);I['Emission Strength'].default_value=emit
    if attr:
        a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='C';nt.links.new(a.outputs[0],I['Base Color'])
    if bump:
        x=nt.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=bs;x.inputs['Detail'].default_value=4;q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.03;nt.links.new(x.outputs[0],q.inputs['Height']);nt.links.new(q.outputs[0],I['Normal'])
    _m[n]=m;return m
def malla(n,V,F,m,par=None,col=None,loc=(0,0,0),smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]);me.validate()
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if col is not None:
        a=me.color_attributes.new('C','FLOAT_COLOR','POINT');c=np.ones((len(V),4),np.float32);c[:,:3]=col;a.data.foreach_set('color',c.ravel())
    if m:me.materials.append(m)
    me.update();o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);o.location=loc
    if par:o.parent=par
    return o
def rejilla(nu,nv,cu=False,cv=False):
    F=[]
    for i in range(nu if cu else nu-1):
        for j in range(nv if cv else nv-1):
            a=i*nv+j;b=((i+1)%nu)*nv+j;F.append((a,i*nv+(j+1)%nv,((i+1)%nu)*nv+(j+1)%nv,b))
    return F
def esfera(r=(1,1,1),nu=24,nv=32):
    if not hasattr(r,'__len__'):r=(r,r,r)
    V=[(r[0]*math.sin(pi*i/(nu-1))*math.cos(2*pi*j/nv),r[1]*math.sin(pi*i/(nu-1))*math.sin(2*pi*j/nv),r[2]*math.cos(pi*i/(nu-1))) for i in range(nu) for j in range(nv)]
    return V,rejilla(nu,nv,cv=True)
def bola(n,r,m,par=None,loc=(0,0,0),rot=(0,0,0)):
    o=malla(n,*esfera(r),m,par,loc=loc);o.rotation_euler=rot;return o
def tubo_v(P,R,ns=12,cerrado=False,aplana=1):
    P=np.asarray(P,float);n=len(P);R=np.broadcast_to(np.asarray(R,float),(n,))
    T=(np.roll(P,-1,0)-np.roll(P,1,0)) if cerrado else np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    U=np.array([0,1,0.02]) if abs(T[:,1]).mean()<.8 else np.array([0,0,1.]);A=np.cross(T,U);A/=np.linalg.norm(A,axis=1)[:,None]+1e-9;B=np.cross(T,A)
    a=np.arange(ns)*2*pi/ns
    return (P[:,None]+R[:,None,None]*(np.cos(a)[None,:,None]*A[:,None]+aplana*np.sin(a)[None,:,None]*B[:,None])).reshape(-1,3)
def tubo(n,P,R,m,par=None,ns=12,cerrado=False,aplana=1):
    V=tubo_v(P,R,ns,cerrado,aplana);F=rejilla(len(P),ns,cu=cerrado,cv=True)
    if not cerrado:F+=[tuple(range(ns)),tuple(range(len(V)-ns,len(V)))[::-1]]
    return malla(n,V,F,m,par)
def junta(n,L,m,par,col=None):
    V=[];F=[];C=[]
    for k,(v,f) in enumerate(L):
        F+=[tuple(i+len(V) for i in q) for q in f];V+=[tuple(p) for p in v]
        if col is not None:C+=[col[k]]*len(v)
    return malla(n,V,F,m,par,col=np.array(C) if col is not None else None)
def hoja(largo,ancho,base,ang,curva,elev,grosor=.02,n=9):
    # hoja con nervio: sale de base en direccion ang (planta) con elevacion elev y se curva
    V=[];d=Vector((math.cos(ang),math.sin(ang),0));s=Vector((-math.sin(ang),math.cos(ang),0));p=Vector(base);e=elev
    for i in range(n):
        t=i/(n-1);w=ancho*(math.sin(pi*min(1,t*.85+.15))**.8 if t<1 else 0)*(1-t**3)
        up=(d*-math.sin(e)+Vector((0,0,math.cos(e))))
        for q,h in((-1,.35),(-.5,.1),(0,0),(.5,.1),(1,.35)):V.append(p+s*w*q+up*w*h*.6)
        p=p+(d*math.cos(e)+Vector((0,0,math.sin(e))))*largo/(n-1);e-=curva/(n-1)
    return V,rejilla(n,5)

ESP={}  # datos por fruta
class Fruta:
    def __init__(s,q):
        s.q=q;s.root=bpy.data.objects.new(q,None);bpy.context.scene.collection.objects.link(s.root);r=s.root;s.obj=[]
        s.H={'fresa':1.75,'platano':2.35,'coco':1.7,'pina':1.95,'mango':1.95,'manzana':1.6}[q];s.z0=.42
        nu,nv=130,160;V=[];C=[]
        for i in range(nu):
            t=i/(nu-1)
            for j in range(nv):
                a=2*pi*j/nv;v,c=s.forma(t,a);V.append(v);C.append(c)
        F=rejilla(nu,nv,cv=True);s.C=np.array(C)
        piel=dict(fresa=dict(rough=.3,coat=.55),platano=dict(rough=.42,coat=.15,bump=.12,bs=5),coco=dict(rough=.85,bump=.9,bs=26),pina=dict(rough=.5,coat=.12,bump=.2,bs=18),mango=dict(rough=.33,coat=.4,bump=.08,bs=30),manzana=dict(rough=.22,coat=.7))[q]
        s.cuerpo=malla(q+'_c',V,F,mat(q+'_piel',attr=True,**piel),r,col=s.C);s.V=np.array(V);s.bvh=BVHTree.FromPolygons([Vector(v) for v in V],F)
        s.ropa();s.cara();s.brazos();s.piernas();s.pose({},0)
    # ---- forma: t 0 arriba .. 1 abajo
    def forma(s,t,a):
        q=s.q;ph=pi*t;H=s.H;z=s.z0+H/2+H/2*math.cos(ph);r=math.sin(ph);u=(1+math.cos(ph))/2;x=math.cos(a);y=math.sin(a);cx=0
        n=math.sin(a*3+t*9)*.5+math.sin(a*7-t*15)*.3
        if q=='fresa':
            r=.88*r**.8*(.5+.62*u**.75)*(1-.12*max(0,(u-.75)/.25));c=np.array(lin('#e0101c'))*(1+.12*n);
            if u>.86:c=c*(1-(u-.86)/.14*.5)+np.array(lin('#ffd9b0'))*(u-.86)/.14*.5
        elif q=='platano':
            r=.5*min(1,(r*1.45))**.75*(1+.035*math.cos(5*a));cx=.34*(1-((u-.5)*2)**2)-.2
            if u>.8:k=min(1,(u-.8)/.17);r*=1-.7*k*k*(3-2*k)
            c=np.array(lin('#ffd21c'))*(1+.05*n);k=max(0,math.cos(5*a))**14*.35;c=c*(1-k)+np.array(lin('#b88a10'))*k
            if u>.88:k=(u-.88)/.12;c=c*(1-k)+np.array(lin('#a9b52a'))*k
        elif q=='coco':r=.9*r**.95*(1+.012*math.sin(a*41+t*17));c=np.array(lin('#6b4022'))*(1+.35*math.sin(a*29+math.sin(t*31)*2)*.5+.2*n)
        elif q=='pina':
            r=.8*r**.72;k1=(a/(2*pi)*13+t*7.5)%1;k2=(a/(2*pi)*13-t*7.5)%1;b=(4*k1*(1-k1))*(4*k2*(1-k2));f=1
            if y<0 and .22<u<.86:  # la cara va mas lisa
                f=1-.75*max(0,min(1,(-y-.25)*2.4))*max(0,1-abs(u-.56)/.34)
            r*=1+.085*(b**.5-.4)*f;g=b**.6;c=np.array(lin('#8a4c0a'))*(1-g)+np.array(lin('#f5a714'))*g;c=c*f+np.array(lin('#f0a51c'))*(1-f)
            if b>.93 and f>.7:c=np.array(lin('#6d3a08'))
        elif q=='mango':
            r=.84*r**.9*(.86+.2*(1-u));cx=.13*math.sin(u*pi*1.1)*(u);k=max(0,min(1,.5+.55*x+.5*(u-.5)+.1*n));c=np.array(lin('#ffa412'))*(1-k)+np.array(lin('#e0301a'))*k;g=max(0,min(1,(-x*.6+.5-u)*.9));c=c*(1-g*.6)+np.array(lin('#8fae25'))*g*.6
        else:
            r=.93*r**.85*(.8+.24*u**.7);d=math.exp(-(max(0,1-u)*7))*.3;z-=d*(1-abs(math.sin(ph)))*1.0;c=np.array(lin('#a80d1c'))*(1+.2*n);k=max(0,math.sin(a*23+n*2))**6*.3;c=c*(1-k)+np.array(lin('#e8903a'))*k
        return (cx+r*x,r*y*(.95 if q!='platano' else 1),z),np.clip(c,0,1)
    def sup(s,x,z,fuera=0):
        h=s.bvh.ray_cast(Vector((x,-6,z)),Vector((0,1,0)))
        if h[0] is None:
            n=s.bvh.find_nearest(Vector((x,-.3,z)));return n[0]+n[1]*fuera
        return h[0]+Vector((0,-fuera,0))
    def capa(s,n,t0,t1,off,colf,m,abre=0,nt=50,vuelo=0,abert=None):
        # ropa: copia de la superficie entre t0 y t1, un poco mas grande
        V=[];C=[];nv=160
        for i in range(nt):
            k=i/(nt-1);t=t0+(t1-t0)*k
            for j in range(nv):
                a=2*pi*j/nv;v,_=s.forma(t,a);c,_=s.forma(t,a+pi);cx=(v[0]+c[0])/2;x=v[0]-cx;y=v[1];l=math.hypot(x,y)+1e-6;e=off+vuelo*k*k*(1+.22*math.sin(a*14))
                V.append((cx+x*(1+e/l),y*(1+e/l),v[2]-vuelo*.25*k*k));C.append(colf(k,a))
        o=malla(n,V,rejilla(nt,nv,cv=True),m,s.root,col=np.array(C));return o
    def ropa(s):
        q=s.q;r=s.root;top=s.z0+s.H
        if q=='fresa':
            L=[];rd=random.Random(3)
            for i in range(15):
                u=.12+i/15*.72
                for j in range(16):
                    a=2*pi*(j+.5*(i%2))/16;t=math.acos(2*u-1)/pi;v,_=s.forma(t,a)
                    if v[1]<-.35 and abs(v[0])<.5 and .95<v[2]<1.98:continue
                    n=Vector((v[0],v[1],.15)).normalized();w,f=esfera((.022,.014,.036),8,10);R=n.to_track_quat('-Y','Z');L.append(([R@Vector(p)+Vector(v)+n*.004 for p in w],f))
            junta('sem',L,mat('semilla','#ffd25a',.35),r)
            L=[hoja(.72,.2,(0,0,top+.0),2*pi*i/9+.17,1.75,.75) for i in range(9)];junta('cor',L,mat('hojaF','#3f9a2b',.45,coat=.2),r)
            tubo('tallo',[(0,0,top-.08),(.02,0,top+.1),(.07,0,top+.22)],[.05,.04,.045],mat('hojaF'),r)
            bl=mat('tela','#fff6ee',.75,sheen=.5,attr=True);s.capa('vest',.70,.93,.03,lambda k,a:lin('#fff4ec'),bl,vuelo=.42)
            s.capa('cinta',.675,.725,.055,lambda k,a:lin('#ff9fbd'),bl,nt=8)
            # velo
            V=[];nt,nv=40,70
            for i in range(nt):
                k=i/(nt-1)
                for j in range(nv):
                    b=(j/(nv-1)-.5)*pi*1.18+pi/2;R=(.25+.78*math.sin(min(1,k*2.3)*pi/2)+.2*k)*(1+.035*k*math.sin(b*24));V.append((R*math.cos(b)*.93,R*math.sin(b)*.85+.1,top+.3-2.0*k**1.5))
            malla('velo',V,rejilla(nt,nv),mat('velo','#ffffff',.6,alpha=.34),r)
            for i in(0,1,2,8,9,10):
                b=pi*(.02+.96*i/10);bola('flo',.095,mat('flor'+str(i%2),['#ffffff','#ffc1d5'][i%2],.6),r,(.62*math.cos(b),-.3*math.sin(b)-.05,top-.06+.12*math.sin(b)))
        if q=='platano':tubo('rabo',[(-.2,0,top-.12),(-.23,0,top+.05),(-.3,0,top+.2),(-.38,0,top+.32)],[.13,.095,.085,.1],mat('rabo','#7d6a1e',.6),r)
        if q in('platano','coco'):
            neg=mat('traje'+q,attr=True,rough=.7,sheen=.25);nc=lin('#15161c') if q=='platano' else lin('#111014');bc=lin('#f7f7f4')
            if q=='platano':f=lambda k,a:bc if abs(((a-1.5*pi+pi)%(2*pi))-pi)<.62*(1-k*1.25) else nc
            else:f=lambda k,a:nc
            s.capa('traje',.66,.97,.035,f,neg)
            z=s.forma(.665,0)[0][2];c=s.sup(.12 if q=='platano' else 0,z-.03,.05)
            if q=='platano':
                for sg in(-1,1):
                    o=bola('mono',(.13,.05,.085),mat('mono','#c4122e',.4,sheen=.4),r,c+Vector((sg*.12,0,0)),(0,sg*.3,0))
                bola('nudo',(.045,.055,.05),mat('mono'),r,c)
                bola('rosa',.06,mat('rosaS','#ff5d86',.5),r,s.sup(.42,z-.18,.05))
            else:
                s.capa('cuello',.63,.672,.055,lambda k,a:bc,mat('tela','#ffffff',.75,attr=True),nt=8)
                est=mat('estola','#7d1fa0',.6,sheen=.4);oro=mat('oro','#ffc23d',.25,metal=1)
                for sg in(-1,1):
                    P=[s.sup(sg*(.3-.03*i/9),z-.02-.45*i/9,.05) for i in range(10)];tubo('est',P,.085,est,r,aplana=.3)
                P=[s.sup(0,z-.05-.02*i,.06) for i in range(2)]
                bola('cruz',(.02,.02,.1),oro,r,s.sup(0,z-.22,.07));bola('cruz2',(.065,.02,.02),oro,r,s.sup(0,z-.19,.07))
                # pelo de coco
                rd=random.Random(5);L=[]
                for i in range(150):
                    a=rd.random()*2*pi;e=rd.random()*.5;b=Vector((e*math.cos(a),e*math.sin(a),s.z0+s.H/2+s.H/2*math.sqrt(1-(e/.93)**2)-.02));d=Vector((math.cos(a)*(.3+e),math.sin(a)*(.3+e),1));P=[b,b+d*.09+Vector((rd.uniform(-.03,.03),0,0)),b+d*.15+Vector((rd.uniform(-.08,.08),rd.uniform(-.05,.05),-.02))]
                    L.append((tubo_v(P,[.013,.009,.003],5),rejilla(3,5,cv=True)))
                junta('pelo',L,mat('pelo','#a8764a',.8),r)
        if q=='pina':
            L=[]
            for k,(n,el,la,an) in enumerate([(9,.35,.75,.12),(9,.75,.95,.12),(8,1.05,1.12,.11),(6,1.3,1.25,.1),(3,1.5,1.3,.09)]):
                for i in range(n):L.append(hoja(la,an,(0,0,top-.06+k*.03),2*pi*(i+.5*(k%2))/n,1.0-.12*k,el))
            junta('corona',L,mat('hojaP','#3c7d35',.42,coat=.2),r)
            pe=mat('perla','#fff3e6',.18,coat=.8);z=s.forma(.69,0)[0][2]
            for i in range(26):
                a=2*pi*i/26;v,_=s.forma(.69,a);w=1.07;bola('per',.062,pe,r,(v[0]*w,v[1]*w,v[2]-(.10 if v[1]<0 else 0)*abs(v[1])))
            s.capa('chal',.73,.97,.06,lambda k,a:tuple(np.array(lin('#6a1b86'))*(1+.25*math.sin(a*40))),mat('chal',attr=True,rough=.7,sheen=.6),vuelo=.1)
            for sg in(-1,1):bola('aro',.075,mat('esmer','#12b886',.1,coat=1),r,(sg*.84,-.12,1.36));
        if q=='mango':
            tubo('tallo',[(.09,0,top-.06),(.1,0,top+.07),(.15,0,top+.15)],[.045,.035,.04],mat('ramaM','#5a3b1c',.7),r)
            L=[hoja(.6,.13,(.1,0,top+.02),a,1.3,.75) for a in(.1,.75,-.6)];junta('hm',L,mat('hojaM','#2f7f2d',.35,coat=.3),r)
            n1=lin('#f3efe6');pc=lin('#1f3d6d')
            f=lambda k,a:pc
            o=s.capa('saco',.70,.97,.04,f,mat('saco',attr=True,rough=.6,sheen=.3))
            for sg in(-1,1):
                z=s.forma(.70,0)[0][2];P=[s.sup(sg*(.42-.4*i/9),z+.02-.36*i/9,.055) for i in range(10)];tubo('sol',P,[.05+.04*math.sin(pi*i/9) for i in range(10)],mat('solapa','#d8a93a',.35,sheen=.3),r,aplana=.3)
            oro=mat('oro','#ffc23d',.25,metal=1)
            for i in range(21):
                x=-.42+.84*i/20;z=s.forma(.69,0)[0][2]-.02-.2*(1-(x/.42)**2);bola('cad',.03,oro,r,s.sup(x,z,.045))
        if q=='manzana':
            tubo('tallo',[(0,0,top-.35),(.02,0,top-.05),(.1,0,top+.1)],[.04,.03,.04],mat('ramaM','#5a3b1c',.7),r)
            cap=mat('capa','#2a1330',.75,sheen=.5);V=[];nt,nv=50,100
            for i in range(nt):
                k=i/(nt-1)
                for j in range(nv):
                    b=(j/(nv-1)-.5)*pi*1.42+pi/2;R=(1.13*math.sin(min(1,k*2.2)*pi/2)**.7+.3*max(0,k-.5))*(1+.03*k*math.sin(b*18));V.append((R*math.cos(b)*.97,R*math.sin(b)*.95+.02,top+.3-2.2*k**1.45))
            o=malla('capa',V,rejilla(nt,nv),cap,r);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.05
            s.capa('capa2',.68,.97,.05,lambda k,a:lin('#2a1330'),mat('capa2',attr=True,rough=.75,sheen=.5))
            c=s.sup(0,s.forma(.70,0)[0][2],.08);bola('broche',(.11,.05,.13),mat('rubi','#e11d48',.08,coat=1),r,c);tubo('brm',[c+Vector((.125*math.cos(a),0,.145*math.sin(a))) for a in np.arange(24)*2*pi/24],.02,mat('oro','#ffc23d',.25,metal=1),r,8,True)
    def cara(s):
        q=s.q;r=s.root;P=dict(fresa=(0,1.60,.25,.205),platano=(.12,1.98,.2,.18),coco=(0,1.42,.29,.19),pina=(0,1.66,.27,.195),mango=(.06,1.66,.27,.195),manzana=(0,1.42,.29,.205))[q]
        s.ex,s.ez,s.ed,s.er=P;s.mz=s.ez-dict(fresa=.42,platano=.42,coco=.42,pina=.42,mango=.46,manzana=.42)[q];fem=q in('fresa','pina','manzana')
        iris=dict(fresa='#3f8f3a',platano='#7a4a1c',coco='#4b3a2a',pina='#8a2be2',mango='#1f9d8a',manzana='#b07a10')[q]
        m=bpy.data.materials.new('ojo'+q);nt=m.node_tree
        if not nt:m.use_nodes=True;nt=m.node_tree
        b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.06;b.inputs['Coat Weight'].default_value=1;a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='C';nt.links.new(a.outputs[0],b.inputs['Base Color'])
        s.ojos=[];s.lids=[];s.lidb=[];s.cejas=[];R=s.er
        pi_=dict(fresa='#e23a4a',platano='#eebc12',coco='#56321a',pina='#8d3fb5',mango='#f07a1a',manzana='#8c0f22')[q];lm=mat('lid'+q,pi_,.45,coat=.2)
        for sg in(-1,1):
            x=s.ex+sg*s.ed;c=s.sup(x,s.ez);c=Vector((x,c.y+R*.42,s.ez))
            V,F=[],[];nu,nv=70,64;C=[]
            for i in range(nu):
                t=pi*i/(nu-1)
                for j in range(nv):
                    g=2*pi*j/nv;V.append((R*math.sin(t)*math.cos(g),-R*math.cos(t),R*math.sin(t)*math.sin(g)))
                    C.append(lin('#050505') if t<.27 else (np.array(lin(iris))*(.55+.75*(t-.27)/.27*(1+.25*math.sin(g*21))) if t<.54 else (lin('#1c1410') if t<.585 else lin('#fbf8f4'))))
            o=malla('ojo',V,rejilla(nu,nv,cv=True),m,r,col=np.clip(np.array(C),0,1),loc=c);s.ojos.append(o)
            for arr,sup in((s.lids,1),(s.lidb,-1)):
                nu,nv=20,48;V=[]
                for i in range(nu):
                    t=pi/2*i/(nu-1)
                    for j in range(nv):
                        g=2*pi*j/nv;k=R*1.07;V.append((k*math.sin(t)*math.cos(g),k*math.sin(t)*math.sin(g),sup*k*math.cos(t)))
                L=[(V,rejilla(nu,nv,cv=True))];o=malla('lid',L[0][0],L[0][1],lm,r,loc=c);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.014;arr.append(o)
                if fem and sup>0:
                    T=[]
                    for h in range(7):
                        g=-pi/2+(h-3)*.33+sg*.25;d=Vector((math.cos(g),math.sin(g),0));l=.10+.03*abs(h-3+sg*-1) if True else .1
                        p=[d*R*1.08,d*(R*1.08+l*.6)+Vector((0,0,-.0)),d*(R*1.08+l)+Vector((0,0,.06))];T.append((tubo_v(p,[.012,.009,.002],6),rejilla(3,6,cv=True)))
                    junta('pest',T,mat('negro','#0a0708',.4),o)
            cm=mat('ceja'+q,dict(fresa='#7a0c14',platano='#5b3c12',coco='#e9e2d6',pina='#4a2208',mango='#3a1a0c',manzana='#d9d4d0')[q],.7);g=.022 if fem else .04
            P=[Vector((-.15+.3*i/8,0,.045*math.sin(pi*i/8))) for i in range(9)];o=tubo('ceja',P,[g*(.45+.75*math.sin(pi*min(1,(i+1.3)/10))) for i in range(9)],cm,r,10);s.cejas.append(o)
        if q=='coco':
            ac=mat('oro','#ffc23d',.25,metal=1)
            for o in s.ojos:
                c=o.location;tubo('len',[c+Vector((R*1.22*math.cos(a),-R*1.02,R*1.22*math.sin(a))) for a in np.arange(40)*2*pi/40],.016,ac,r,8,True)
            tubo('pue',[(-.07,s.ojos[0].location.y-R*1.05,s.ez),(0,s.ojos[0].location.y-R*1.15,s.ez+.03),(.07,s.ojos[0].location.y-R*1.05,s.ez)],.016,ac,r,8)
        if q=='mango':
            bm=mat('bigote','#1d0d07',.45,sheen=.4)
            for sg in(-1,1):
                P=[s.sup(s.ex+sg*(.02+.36*i/11),s.mz+.13-.05*math.sin(i/11*pi*1.0)+.13*(i/11)**3,.035) for i in range(12)];tubo('big',P,[.055*math.sin(pi*(.28+.72*i/11))**.8+.004 for i in range(12)],bm,r,10)
        if q in('fresa','pina','manzana'):
            for sg in(-1,1):
                pass
        # boca
        s.nb=48;s.lab=malla('labio',np.zeros((s.nb*10,3))+np.random.rand(s.nb*10,3)*.01,rejilla(s.nb,10,cu=True,cv=True),mat('lab'+q,dict(fresa='#ff4f7b',platano='#c98a12',coco='#8a5a38',pina='#c2093a',mango='#b8401a',manzana='#5c0716')[q],.28 if fem else .5,coat=.5 if fem else 0),r)
        f=[(i,(i+1)%s.nb,s.nb) for i in range(s.nb)];rd=lambda n:np.random.rand(n,3)
        s.bint=malla('bocaint',rd(s.nb+1),f,mat('bint','#3a0508',.6),r);s.die=malla('dientes',rd(40),rejilla(20,2),mat('diente','#fffaf0',.2,coat=.6),r);s.len=malla('lengua',rd(41),[(i,(i+1)%40,40) for i in range(40)],mat('lengua','#e2546a',.35,coat=.3),r)
        # lagrimas
        s.lag=[bola('lag',(.032,.022,.05),mat('lagr','#7cc8ff',.03,coat=1),r) for _ in range(6)]
    def boca(s,ab,an,so):
        w=dict(platano=.2,coco=.2,mango=.19).get(s.q,.18)*an;h=.012+.24*ab;R=.03 if s.q in('fresa','pina','manzana') else .02
        def pt(x,z,f):return s.sup(s.ex+x,s.mz+z,f)
        def z(x,up,h):
            c=max(0,1-(x/w)**2)**.5;return so*.16*((x/w)**2-.45)*(w/.18)+(h*.38*c if up else -h*.62*c)
        A=np.arange(s.nb)*2*pi/s.nb;P=[(w*math.cos(a),z(w*math.cos(a)*.9999,math.sin(a)>=0,h)) for a in A]
        O=np.array([pt(x,q,.012) for x,q in P]);me=s.lab.data;rr=R*(1+.35*np.abs(np.sin(A))*(1 if R>.025 else 0));me.vertices.foreach_set('co',tubo_v(O,rr,10,True).ravel());me.update()
        c=O.mean(0);s.bint.data.vertices.foreach_set('co',np.vstack([O+[0,-.004,0],c+[0,-.004,0]]).ravel());s.bint.data.update()
        X=np.linspace(-w*.86,w*.86,20);D=[]
        for x in X:
            u=z(x,True,h);b=max(z(x,False,h),u-.075);D+=[pt(x,u,.022),pt(x,b,.022)]
        s.die.data.vertices.foreach_set('co',np.array(D).ravel());s.die.data.update();s.die.hide_render=ab<.12
        T=[];lw=w*.6
        for i in range(40):
            a=2*pi*i/40;x=lw*math.cos(a);lo=z(x,False,h);k=(math.sin(a)+1)/2;T.append(pt(x,lo+.004+k*h*.3*math.sqrt(max(0,1-(x/lw)**2)+.02),.02))
        T=np.array(T);s.len.data.vertices.foreach_set('co',np.vstack([T,T.mean(0)+[0,-.02,0]]).ravel());s.len.data.update();s.len.hide_render=ab<.25
    def brazos(s):
        gm=mat('guante'+s.q,dict(fresa='#ffffff',platano='#ffffff',coco='#6b4022',pina='#6a1b86',mango='#f4902a',manzana='#2a1330')[s.q],.6,sheen=.2);bm=mat('brazo'+s.q,dict(fresa='#d8141f',platano='#15161c',coco='#111014',pina='#f0a51c',mango='#1f3d6d',manzana='#2a1330')[s.q],.55);s.br=[];s.ma=[]
        for sg in(-1,1):
            s.br.append(malla('br',np.random.rand(16*12,3),rejilla(16,12,cv=True),bm,s.root))
            L=[esfera((.105,.06,.12),14,18)]
            for k,(x,l,an) in enumerate([(-.075,.14,.22),(-.027,.17,.07),(.025,.17,-.07),(.072,.14,-.22)]):
                b=Vector((x,0,.07));d=Vector((-math.sin(an),-.12,math.cos(an)));L.append((tubo_v([b,b+d*l*.35,b+d*l*.7,b+d*l,b+d*(l+.025)],[.034,.036,.035,.03,.0005],10),rejilla(5,10,cv=True)))
            b=Vector((sg*.07,-.02,-.03));d=Vector((sg*.75,-.25,.6));L.append((tubo_v([b,b+d*.07,b+d*.13,b+d*.17],[.038,.038,.034,.0005],10),rejilla(4,10,cv=True)))
            L.append((tubo_v([(0,0,-.14),(0,0,-.1)],[.075,.08],14),rejilla(2,14,cv=True)));s.ma.append(junta('mano',L,gm,s.root))
    def piernas(s):
        z=mat('zap'+s.q,dict(fresa='#ffffff',pina='#c2093a').get(s.q,'#141214'),.25,coat=.6);p=mat('brazo'+s.q)
        cx=s.forma(.9,0)[0][0]+s.forma(.9,pi)[0][0];cx/=2
        for sg in(-1,1):
            tubo('pie',[(cx+sg*.2,0,.7),(cx+sg*.21,0,.12)],.075,p,s.root);bola('zap',(.13,.21,.1),z,s.root,(cx+sg*.22,-.07,.09))
    # ---- p: ab an so (boca) | ceja cang (cejas) | lid lidb linc | gx gz | mL mR (mano x,y,z) rL rR | incl giro cab sq | lagr
    def pose(s,p,t):
        g=p.get;R=s.er;s.boca(g('ab',0),g('an',1),g('so',.5))
        for i,sg in enumerate((-1,1)):
            s.ojos[i].rotation_euler=Euler((-g('gz',0)*.5,0,g('gx',0)*.55));l=g('lid',.12);k=1.12-1.35*l
            s.lids[i].rotation_euler=Euler((-k,-sg*g('linc',0),0));s.lidb[i].rotation_euler=Euler((1.2-1.0*g('lidb',.1),0,0))
            c=s.ojos[i].location;z=s.ez+R*1.32+.1*g('ceja',0);x=c.x+sg*.01;q=s.sup(x,z,.04);s.cejas[i].location=(x,min(q.y,c.y-R*.55),z);s.cejas[i].rotation_euler=Euler((0,-sg*g('cang',0),sg*.25))
            v=g('mL' if sg<0 else 'mR',(sg*.95,-.35,.85));w=Vector(v);cx=(s.forma(.62,0)[0][0]+s.forma(.62,pi)[0][0])/2;hw=(s.forma(.62,0)[0][0]-s.forma(.62,pi)[0][0])/2;zz=s.forma(.62,0)[0][2];a=Vector((cx+sg*hw*.93,-.05,zz));el=(a+w)/2+Vector((sg*.2,.12,-.16))
            T=np.linspace(0,1,16)[:,None];P=(1-T)**2*np.array(a)+2*T*(1-T)*np.array(el)+T*T*np.array(w);b=s.br[i].data;b.vertices.foreach_set('co',tubo_v(P,np.linspace(.088,.066,16),12).ravel());b.update()
            r=g('rL' if sg<0 else 'rR',None);m=s.ma[i];d=(w-el).normalized()
            if r is None:m.rotation_euler=Euler((math.atan2(-d.y,max(.2,abs(d.z))) if d.z>0 else pi-.3,math.atan2(d.x,abs(d.z)+.35)*.8,0))
            else:m.rotation_euler=Euler(r)
            m.location=w+d*.1
        la=g('lagr',0)
        for i,o in enumerate(s.lag):
            o.hide_render=la<=0
            if la>0:
                sg=(-1,1)[i%2];k=((t*.75+i*.37)%1);x=s.ex+sg*(s.ed+.02+.05*k);z=s.ez-R*.95-.62*k*k;o.location=s.sup(x,z,.012);o.scale=[min(1,k*6)*(1.0)]*3
        s.root.rotation_euler=Euler((g('cab',0),g('incl',0),g('giro',0)));q=g('sq',0);s.root.scale=(1-q*.5,1-q*.5,1+q)
    def ver(s,si):
        # las lagrimas, dientes y lengua los maneja pose()
        for o in s.root.children_recursive:
            if o in s.lag or o in(s.die,s.len):
                if not si:o.hide_render=True
            else:o.hide_render=not si
