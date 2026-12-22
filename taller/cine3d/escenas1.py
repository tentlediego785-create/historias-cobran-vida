# escenas1.py CARPETA escena[,escena] [muestra] : «Los aviones que no podían volver»
from lib3d import *
from cuerpo import persona
import time
from PIL import Image,ImageDraw,ImageFont
VEL=11
def gr(giro=.6,ola=2.4,exp=.2,T=3,**k):cielo('gris',giro,1.15,4.2,exp=exp);mar(T,ola,17,**k)
def porta_en_marcha(T,n=15,gente=0,cab=1.,avance=1):
    p=portaaviones(n,gente);e=estela(260,15,-105);e.parent=p;f=lambda t:V((VEL*t*avance,0,math.sin(t*.75+1)*cab*1.6))
    anim(p,lambda t:(f(t),(0.01*math.sin(t*.6),-.021*cab*math.sin(t*.75+.3),0)),T);return p,f
from proa import ola_proa
def roc_proa(T,f,n=22,r=9,alto=16):ola_proa(T,f,(1,0,0),115,11.5,62,5.2)
# ---- mapa de papel
def mapa_img():
    P=SKY+'/mapa.png'
    W,H=3000,1500;im=Image.new('RGB',(W,H),(150,168,160));d=ImageDraw.Draw(im);pj=lambda a,b:((((a+360) if a<0 else a)-95)/160*W,(68-b)/76*H)
    A=dict(ASIA=[(60,85),(180,69),(178,64),(170,60),(163,60),(162,56),(156,51),(155,58),(143,59),(135,54),(141,53),(140,48),(135,43),(132,43),(129,41),(127.5,39.5),(129.4,37),(129,35.2),(126.4,34.4),(126.5,37),(125,39.6),(121.5,39),(121.5,40.8),(118,39),(119,37.3),(122.4,37),(119.5,35),(121.8,31.5),(122,30),(120,26),(116.5,23),(114,22),(110.4,21),(108,21.6),(105.7,18.8),(109,12.5),(106.5,10.4),(105,8.7),(101,13),(99.5,9),(103.5,1.5),(100,6),(98,9),(97.5,16),(90,20),(60,20)],J1=[(131,34),(133,34.4),(135.2,33.6),(136.9,34.3),(138.8,34.7),(140,35.3),(140.9,36),(141,38.3),(142,39.6),(141.4,41.4),(140,40.6),(139.8,38.8),(137.4,37.4),(136,35.8),(133,35.5),(131,34.6)],J2=[(130,33.6),(131.7,33.5),(131.4,31.4),(130.2,31.2),(129.8,32.7)],J3=[(132.5,34),(134.5,34.2),(134.2,33.3),(133,32.8),(132.2,33.4)],J4=[(140.2,41.6),(141.2,42.4),(143.2,42),(145.5,43.4),(144.3,44),(142,45.4),(141.5,43.3)],TW=[(120.2,23.2),(121.5,25.2),(121.9,24.8),(120.9,22)],LU=[(120.4,16),(120.7,18.5),(122.1,18.4),(121.5,15.8),(124,13),(123.6,12.6),(120.7,13.8)],MI=[(122,7.4),(125.5,9.7),(126.4,7.5),(125.4,5.7)],BO=[(109,1.5),(113,3.2),(117,7),(119,5),(117.5,0),(116,-4),(110.3,-3)],NG=[(131,-1),(134.2,-3.3),(141,-2.6),(147.8,-6),(150.8,-10.5),(146,-9),(143,-9),(138,-8.2)],SA=[(142,46),(143.4,49.3),(142.6,54.3),(141.8,51)],AM=[(-168,66),(-161.5,64),(-165,60.5),(-162,58.7),(-157.5,58.6),(-164,54.8),(-153,58),(-150,60.8),(-144,60),(-136,58),(-130.5,54.5),(-124,48.4),(-124.2,43),(-124,40),(-122.4,37),(-120.6,34.6),(-117.1,32.5),(-114.8,28),(-109.6,23),(-105,20),(-60,10),(-60,85),(-168,72)])
    rng=random.Random(2)
    for lon in range(100,256,10):d.line([pj(lon,80),pj(lon,-20)],fill=(128,146,140),width=2)
    for lat in range(-10,70,10):d.line([pj(90,lat),pj(260,lat)],fill=(128,146,140),width=2)
    for k,q in A.items():
        q=[pj(*z) for z in q];c=(176,92,66) if k[0]=='J' else (205,184,140)
        for w,cc in((26,(136,156,150)),(12,(118,140,136))):d.line(q+[q[0]],fill=cc,width=w,joint='curve')
        d.polygon(q,fill=c);d.line(q+[q[0]],fill=(70,52,38),width=5,joint='curve')
    for a,b in((-155.5,19.6),(-156.4,20.8),(-158,21.5),(-159.5,22)):x,y=pj(a,b);d.ellipse((x-9,y-7,x+9,y+7),fill=(205,184,140),outline=(70,52,38),width=3)
    F=lambda s:ImageFont.truetype(AQUI+'/../mont.ttf',s)
    def tx(s,a,b,z,c=(60,42,30)):
        f=F(z);f.set_variation_by_axes([800]) if hasattr(f,'set_variation_by_axes') else 0;x,y=pj(a,b);d.text((x,y),s,font=f,fill=c,anchor='mm')
    tx('CHINA',112,31,62);tx('TOKIO',147,38.6,52,(120,24,18));tx('ESTADOS UNIDOS',-114,42,46);tx('HAWÁI',-157,25,34);tx('O C É A N O   P A C Í F I C O',-175,12,54,(84,104,100));tx('UNIÓN SOVIÉTICA',135,58,46)
    a=np.asarray(im).astype(np.float32)/255;n=np.random.default_rng(1).normal(size=(H//6,W//6,1));n=np.asarray(Image.fromarray(((n[...,0]-n.min())/(n.max()-n.min())*255).astype('uint8')).resize((W,H),3)).astype(np.float32)/255;g=np.random.default_rng(2).normal(size=(12,24));g=np.asarray(Image.fromarray(((g-g.min())/(g.max()-g.min())*255).astype('uint8')).resize((W,H),3)).astype(np.float32)/255
    a*=(.86+.18*n+.22*(g-.5))[...,None];a*=np.array([1,.94,.80]);yy,xx=np.mgrid[0:H,0:W];
    for u in(.25,.5,.75):a*=(1-.22*np.exp(-((xx/W-u)*600)**2))[...,None]
    a*=(1-.22*np.exp(-((yy/H-.5)*400)**2))[...,None];Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(P);return P
def mesa_mapa(T,rutas,cam,lens=50,foco=2,avion=None):
    w=bpy.data.worlds.new('w');G.s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.014,.022,1);G.fog=(500,(0,0,0))
    im=bpy.data.images.load(mapa_img());m=bpy.data.materials.new('mapa');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];t=n.nodes.new('ShaderNodeTexImage');t.image=im;n.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.75
    me=bpy.data.meshes.new('m');N=60;v=[];f=[];LX,LY=8,4
    for i in range(N+1):
        for j in range(N+1):x,y=(i/N-.5)*LX,(j/N-.5)*LY;v.append((x,y,.012*noise.noise(V((x*1.3,y*1.3,0)))-.02*sum(math.exp(-((x-c)*9)**2) for c in(-2,0,2))))
    f=[(i*(N+1)+j,(i+1)*(N+1)+j,(i+1)*(N+1)+j+1,i*(N+1)+j+1) for i in range(N) for j in range(N)];me.from_pydata(v,[],f);u=me.uv_layers.new();u.data.foreach_set('uv',[c for l in me.loops for c in(me.vertices[l.vertex_index].co.x/LX+.5,me.vertices[l.vertex_index].co.y/LY+.5)]);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(m);link(bpy.data.objects.new('m',me))
    q=M();q.box((0,0,-.13),(14,9,.2),mat('mesa',(.10,.05,.025),.35,0,.4,2,0,(3,.35,.01,1)));q.obj()
    P=lambda a,b,h=.0:V(((((a+360) if a<0 else a)-95)/160*LX-LX/2,(68-b)/76*-LY+LY/2,h));rj=mat('ruta',(.75,.03,.02),.35,emi=.35)
    for a,b2,t0,t1,arc in rutas:
        c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=.013;s=c.splines.new('POLY');s.points.add(40)
        for i in range(41):k=i/40;p=P(*a).lerp(P(*b2),k);s.points[i].co=(p.x,p.y,.03+arc*4*k*(1-k),1)
        c.materials.append(rj);link(bpy.data.objects.new('r',c))
        for fr in range(-1,int(T*G.fps)+3):k=max(0,min(1,(fr/G.fps-t0)/(t1-t0)));c.bevel_factor_end=max(.0001,k*k*(3-2*k));c.keyframe_insert('bevel_factor_end',frame=fr)
        for z in(a,b2):p=P(*z);q=M();q.tube(p,p+V((0,0,.16)),.006,mat('metal',(.35,.35,.36),.35,.9));q.ball(p+V((0,0,.18)),.035,rj,16);q.obj()
    if avion:
        a,b2,t0,t1,arc=avion;o=b25(helices=True);d=(P(*b2)-P(*a)).normalized();yaw=math.atan2(d.y,d.x)
        def fa(t):k=max(0,min(1,(t-t0)/(t1-t0)));k=k*k*(3-2*k);p=P(*a).lerp(P(*b2),k);return (p.x,p.y,.13+arc*4*k*(1-k)),(0,-(.5-k)*arc*3,yaw),.026
        anim(o,fa,T)
    for p,e,c in(((-1.5,2.2,2.6),130,(1,.68,.36)),((3,-3,3),45,(.4,.6,1))):l=bpy.data.lights.new('l','AREA');l.size=.8;l.energy=e;l.color=c;o=link(bpy.data.objects.new('l',l));o.location=p;o.rotation_euler=(-V(p)).to_track_quat('-Z','Y').to_euler()
    G.s.view_settings.exposure=.35;camara(lambda t:cam(t,P),T,lens,.05,foco,2.2)
# ---- indicador de gasolina
def indicador(T,fn,alarma=0):
    w=bpy.data.worlds.new('w');G.s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.045,1);G.fog=(500,(0,0,0));Z=1024;im=Image.new('RGB',(Z,Z),(9,9,10));d=ImageDraw.Draw(im);c=Z/2
    F=lambda s:ImageFont.truetype(AQUI+'/../mont.ttf',s);B=(225,216,186)
    for i in range(41):
        a=math.radians(210-i*6);r=430;L=(80 if i%10==0 else 34);w2=13 if i%10==0 else 5;d.line([(c+r*math.cos(a),c-r*math.sin(a)),(c+(r-L)*math.cos(a),c-(r-L)*math.sin(a))],fill=(210,40,25) if i<6 else B,width=w2)
    for i,s in enumerate(('0','¼','½','¾','LL.')):a=math.radians(210-i*60);d.text((c+290*math.cos(a),c-290*math.sin(a)),s,font=F(76 if i<4 else 60),fill=B,anchor='mm',stroke_width=2,stroke_fill=B)
    d.text((c,c+190),'GASOLINA',font=F(66),fill=B,anchor='mm',stroke_width=2,stroke_fill=B);d.text((c,c+262),'GALONES',font=F(30),fill=B,anchor='mm');p=SKY+'/dial.png';im.save(p)
    bm=bpy.data.images.load(p);m=bpy.data.materials.new('dial');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];t=n.nodes.new('ShaderNodeTexImage');t.image=bm;n.links.new(t.outputs[0],b.inputs['Base Color']);n.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.35;b.inputs['Roughness'].default_value=.7
    me=bpy.data.meshes.new('d');me.from_pydata([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[],[(0,1,2,3)]);u=me.uv_layers.new();u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]);me.materials.append(m);link(bpy.data.objects.new('d',me))
    k=mat('panel',(.035,.038,.036),.55,.3,.35,3,.004);me2=mat('metal',(.35,.35,.36),.35,.9,.3,6);q=M();N=64
    R=lambda r,y:[(r*math.cos(a*2*pi/N),y,r*math.sin(a*2*pi/N)) for a in range(N)]
    q.loft([R(1.02,.0),R(.97,-.1),R(1.0,-.2),R(1.14,-.2),R(1.18,-.06),R(4.5,-.05)],k,False)
    for x,z in((1.05,1.05),(-1.05,1.05),(1.05,-1.05),(-1.05,-1.05)):q.tube((x,-.03,z),(x,-.13,z),.1,me2,n=20);q.box((x,-.135,z),(.15,.01,.025),k)
    for x,z in((0,2.55),(0,-2.55),(2.3,0),(-2.3,0)):
        q.loft([[(x+r*math.cos(a*2*pi/N),y,z+r*math.sin(a*2*pi/N)) for a in range(N)] for r,y in((.9,-.05),(.9,-.2),(1.02,-.2),(1.04,-.05))],k,False);q.loft([[(x+.9*math.cos(a*2*pi/N),-.055,z+.9*math.sin(a*2*pi/N)) for a in range(N)]]*2,negro())
        for a in range(12):an=a*pi/6;q.tube((x+.7*math.cos(an),-.07,z+.7*math.sin(an)),(x+.84*math.cos(an),-.07,z+.84*math.sin(an)),.012,mat('marca',(.6,.56,.45),.6),n=4)
        q.tube((x,-.09,z),(x+.5,-.09,z+.4),.02,mat('marca',(.6,.56,.45),.6),.006)
    q.obj();q=M();q.add([(-.04,-.09,-.18),(.04,-.09,-.18),(.014,-.09,.80),(-.014,-.09,.80)],[(0,1,2,3)],mat('aguja',(.75,.12,.03),.4,emi=.8));q.tube((0,-.03,0),(0,-.13,0),.085,me2,n=24);o=q.obj()
    anim(o,lambda t:((0,0,0),(0,math.radians(-120+240*fn(t)+1.6*noise.noise(V((t*9,0,0)))),0)),T)
    for p,e,c in(((-2.6,-2.6,2.8),190,(1,.72,.42)),((3,-2,-1.5),80,(.35,.55,1))):l=bpy.data.lights.new('l','AREA');l.size=.7;l.energy=e;l.color=c;ob=link(bpy.data.objects.new('l',l));ob.location=p;ob.rotation_euler=(-V(p)).to_track_quat('-Z','Y').to_euler()
    if alarma:
        l=bpy.data.lights.new('l','POINT');l.color=(1,.05,.02);ob=link(bpy.data.objects.new('l',l));ob.location=(1.5,-2.2,1.6)
        for f in range(-1,int(T*G.fps)+3):l.energy=140*max(0,math.sin(f/G.fps*9));l.keyframe_insert('energy',frame=f)
    camara(lambda t:((.9-.35*t,-4.7+.35*t,.35),(0,0,0)),T,50,.12,5,1.6)
def lluvia(T,n=500,col=(.5,.56,.66)):
    m=bpy.data.materials.new('ll');m.use_nodes=True;nt=m.node_tree;e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=.28;tr=nt.nodes.new('ShaderNodeBsdfTransparent');mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.4;nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(e.outputs[0],mx.inputs[2]);_f=nt.nodes['Material Output'];nt.links.new(mx.outputs[0],_f.inputs[0]);q=M()
    for i in range(n):
        d=random.uniform(3,26);x=random.uniform(-.5,.5)*d*1.1;y=random.uniform(-1.2,1.2)*d;l=.55+.03*d;q.add([(x,y,-d),(x+.0008*d+.003,y,-d),(x+.0008*d+.003-l*.12,y+l,-d),(x-l*.12,y+l,-d)],[(0,1,2,3)],m)
    o=q.obj('lluvia');o.parent=G.cam;o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;o.cycles.use_motion_blur=False
    for f in range(-1,int(T*G.fps)+3):o.location=(random.uniform(-.8,.8),random.uniform(-3,3),0);o.keyframe_insert('location',frame=f)
def rayos(T,ts,base=1.,pico=5):
    b=G.s.world.node_tree.nodes['Background'].inputs[1];l=bpy.data.objects['sol'].data;e0=l.energy
    for f in range(-1,int(T*G.fps)+3):
        t=f/G.fps;k=sum(math.exp(-(t-a)*7)*(t>=a) for a in ts);b.default_value=base*(1+pico*k);b.keyframe_insert('default_value',frame=f);l.energy=e0*(1+pico*1.6*k);l.keyframe_insert('energy',frame=f)
def tokio(T,humos=0,prop=1):
    cielo('dia',2.2,1,4.2,niebla=5200,exp=.1);r=random.Random(5);gm=mat('suelo',(.13,.115,.09),.95,0,.35,.02);q=M();q.box((0,0,-1),(26000,26000,2),gm);q.obj();agua=mat('bahia',(.02,.07,.09),.12);q=M();q.box((300,-3600,-.6),(26000,5200,2),agua);q.box((400,300,-.7),(8000,70,2),agua);q.obj()
    cas=[casa(0,k) for k in range(6)];ed=[edificio(k) for k in range(6)];fb=fabrica()
    for o in cas+ed+[fb]:o.location=(0,0,-500)
    n=0
    for i in range(-22,76):
        for j in range(-34,34):
            x=i*24+r.uniform(-3,3);y=j*21+r.uniform(-3,3)
            if i%8==0 or j%7==0 or 255<y<345:continue
            z=r.random()
            if z<.05 and abs(j)<18:copia(r.choice(ed),(x,y,0),(0,0,r.choice((0,pi/2))))
            elif z<.93:copia(r.choice(cas),(x,y,0),(0,0,r.choice((0,pi/2))+r.uniform(-.05,.05)),r.uniform(1.15,1.5))
    for x,y in((520,120),(900,-420),(700,430),(1300,60)):copia(fb,(x,y,0),(0,0,r.uniform(-.2,.2)),1.4)
    vd=mat('arbol',(.045,.075,.03),.95,0,.4,.3);t=M();t.ball((0,0,4.6),(4,4,3.6),vd,8);t=t.obj();t.location=(0,0,-500)
    for _ in range(500):copia(t,(r.uniform(-800,2000),r.uniform(-900,780),0),(0,0,r.random()*6),r.uniform(.7,1.5))
    # Fuji a lo lejos
    m=bpy.data.materials.new('fuji');m.use_nodes=True;nt=m.node_tree;L=nt.links.new;gy=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');L(gy.outputs['Position'],sp.inputs[0]);ns=nt.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=.004;ns.inputs['Detail'].default_value=8;L(gy.outputs['Position'],ns.inputs[0]);ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=900;L(ns.outputs[0],ad.inputs[0]);L(sp.outputs[2],ad.inputs[2]);mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=3000;mr.inputs[2].default_value=3300;L(ad.outputs[0],mr.inputs[0]);em=nt.nodes.new('ShaderNodeMix');em.data_type='RGBA';L(mr.outputs[0],em.inputs[0]);em.inputs[6].default_value=(.06,.11,.20,1);em.inputs[7].default_value=(.85,.88,.95,1);b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=1;L(em.outputs[2],b.inputs['Base Color']);mix=nt.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.22;e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*G.fog[1],1);L(b.outputs[0],mix.inputs[1]);L(e.outputs[0],mix.inputs[2]);L(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
    def fj(x,y):
        d=math.hypot(x-26000,y-3500);h=4700*math.exp(-max(0,d-420)/4300)*(1+.03*noise.noise(V((x*.0012,y*.0012,0))));return min(h,4150+60*noise.noise(V((x*.004,y*.004,0))))-190
    terreno(fj,(12000,40000,-11000,18000),110,m)
def montanas(T,ck,col=(.05,.075,.03),alt=520,exp=0,niebla=2600,giro=0,s=.0011,**k):
    cielo(ck,giro,1,k.get('sol',3),niebla=niebla,exp=exp);m=mat('monte',col,.95,0,.55,.03,3.);o=terreno(lambda x,y:monte(x,y,s,alt)-120,(-300,5200,-2300,2300),230,m);return o
def bosque(n,area,fn,r=random.Random(3),nieve=0,esc=(.8,1.6)):
    v=mat('pino',(.025,.05,.028) if not nieve else (.10,.13,.12),.95,0,.4,.6);t=M();t.tube((0,0,0),(0,0,3),.25,mat('tronco',(.06,.04,.025),.9))
    for i in range(4):t.tube((0,0,1.8+i*2.1),(0,0,5+i*2.2),2.7-i*.55,v,.05,9)
    t=t.obj();t.location=(0,0,-900)
    for _ in range(n):x,y=r.uniform(*area[:2]),r.uniform(*area[2:]);copia(t,(x,y,fn(x,y)-.3),(0,0,r.random()*6),r.uniform(*esc))
def aldea(T,arde=0):
    cielo('noche' if not arde else 'tarde',.5 if arde else 0,1.2 if not arde else .5,2.5 if not arde else 2,niebla=900 if not arde else 1500,exp=1.5 if not arde else -.1);alt=lambda x,y:8*noise.noise(V((x*.012,y*.012,0)))+max(0,x-160)*.55*(1+.5*noise.noise(V((x*.006,y*.006,3))))
    terreno(alt,(-60,1500,-600,600),140,mat('prado',(.07,.075,.035),.95,0,.5,.12,.3));r=random.Random(4);random.seed(11);P=[]
    luz=mat('luzcasa',(1,.48,.14),.5,emi=9 if not arde else 0.02)
    for i,(x,y,a) in enumerate(((52,-17,.3),(60,8,-.2),(86,-32,.1),(92,24,.5),(112,-6,-.1),(128,-48,.3),(138,34,0))):
        o=casa(0,i);z=alt(x,y);o.location=(x,y,z);o.rotation_euler=(0,0,a-pi/2);P.append(V((x,y,z)))
        if not arde:
            q=M();q.box((-1.4,-6.2,1.6),(1.7,.2,1.5),luz);q.box((1.9,-6.2,1.5),(1.1,.2,2.2),luz);h=q.obj();h.parent=o;l=bpy.data.lights.new('l','POINT');l.color=(1,.5,.18);l.energy=900;l.shadow_soft_size=.6;e=link(bpy.data.objects.new('l',l));e.parent=o;e.location=(0,-8,2.6)
    bosque(260,(140,620,-320,320),alt,r);return P,alt
# =================== escenas
def e01(T):
    gr(.55,2.4,T=T);p,f=porta_en_marcha(T,8);b=b25(True);anim(b,lambda t:(V((108+44*t,0,21.5+2.2*t+2.6*t*t)),(.05*math.sin(t*3),-.10-.05*t,0)),T);camara(lambda t:((176+VEL*t*1.3,-26,17),(112+44*t*.92,0,22+3*t+2.*t*t)),T,40,.25);roc_proa(T,f)
def e02(T):
    gr(.55,2.4,T=T);p,f=porta_en_marcha(T,9);b=b25();anim(b,lambda t:(V((205+52*t,14,62+5*t)),(-.12+.04*math.sin(t*2),-.09,.02)),T);camara(lambda t:((236+55*t,2+t,70+5*t),(195+48*t,14,58+4*t)),T,34,.25)
def e03(T):
    cielo('dia',.2,1,4.5,exp=.05);mar(T,.35,5,col=(.012,.075,.09),espuma=0,corto=.6);a=acorazado();a.location=(0,0,0);copia(a,(215,8,0));copia(a,(-215,-4,0));copia(a,(60,48,0))
    terreno(lambda x,y:max(-3,(y-420)*.22)*(1+.7*noise.noise(V((x*.0016,y*.0016,1))))-2,(-3000,3500,380,3200),120,mat('isla',(.05,.09,.03),.95,0,.5,.01,2));camara(lambda t:((150-9*t,-118,20+1.2*t),(60-5*t,10,17)),T,38,.08)
def e04(T):
    cielo('tarde',1.,.75,3,niebla=5000,exp=.15);mar(T,.5,7,col=(.015,.04,.05),espuma=.3);G.s.cycles.samples=6;a=acorazado();a.rotation_euler=(.07,.02,0);b=copia(a,(218,14,-1),(-.05,-.02,0))
    camara(lambda t:((128-6*t,-105+3*t,12),(36,0,30)),T,33,.5);columna(T,(4,0,18),170,24,20,vel=.15,fuego=20,viento=(-.3,.1));columna(T,(212,10,14),190,26,14,vel=.13,fuego=8,viento=(-.3,.1))
    for t0,p,r in((.25,(52,0,13),24),(.95,(-38,-4,10),20),(1.5,(80,-8,6),16)):explosion(T,t0,p,r)
    q=M();O=mat('zero',(.34,.36,.33),.4)
    for d in((-1,0),):q.loft([ani(x,0,0,w,h,2,14) for x,w,h in((-4.4,.08,.12),(-2,.4,.5),(1,.55,.75),(3.6,.6,.6),(4.2,.2,.2))],O);q.ball((.3,0,.75),(1.3,.4,.45),vid(),12)
    for s in(-1,1):q.loft([perfil(.6,c,s*y,-.2+.03*y,.12) for y,c in((.3,2.6),(3.5,2.1),(5.8,1.1),(6,.3))],O);q.loft([perfil(-3.9,c,s*y,.2,.1) for y,c in((.05,1.2),(2.2,.6))],O)
    q.loft([perfil(-3.8,c,0,z,.09,vert=True) for z,c in((.2,1.5),(1.7,.7))],O);z=q.obj('zero')
    for i in range(3):
        o=z if i==0 else copia(z);anim(o,lambda t,i=i:(V((-70+70*t-i*16,-42+i*11,48+i*5-4*t)),(.35,.06,.12)),T)
def e05(T):
    mesa_mapa(T,[((-122.4,37.8),(139.7,35.7),.9,3.3,.18)],lambda t,P:(P(-126,6,2.5).lerp(P(150,10,1.7),max(0,min(1,(t-.7)/2.7))),P(-126,36).lerp(P(143,34),max(0,min(1,(t-.7)/2.7)))),40,2.6)
def e06(T):
    cielo('dia',.5,1,4.5,exp=.05);mar(T,.3,5,col=(.012,.055,.07),espuma=0);p=portaaviones(7);b=b25(True)
    anim(b,lambda t:(V((14,3,20.15+max(0,7.5-2.1*t))),(0.03*math.sin(t*1.3),.02*math.sin(t),.05*math.sin(t*.8)+.5)),T);q=M();k=mat('grua',(.42,.27,.04),.5,.2)
    for x,y in((-1,-1),(1,-1),(1,1),(-1,1)):q.tube((14+x,30+y,2),(14+x*.7,30+y*.7,56),.22,k)
    for i in range(13):
        for s in(-1,1):q.tube((14-s,29,3+i*4),(14+s,29,7+i*4),.12,k)
    for d in((-.8,0),(.8,0),(0,1.4)):q.tube((14+d[0],32,56+d[1]),(14+d[0]*.5,-2,60+d[1]),.2,k)
    for i in range(10):q.tube((13.3,30-i*3.2,56.3+i*.4),(14.6,28.4-i*3.2,56.6+i*.4),.09,k)
    q.obj();c=M();c.tube((0,0,1.2),(0,0,36),.06,negro())
    for x in(-2,2.4):c.tube((0,0,4.5),(x,1.5,.9),.04,negro());c.tube((0,0,4.5),(x,-1.5,.9),.04,negro())
    c=c.obj();c.parent=b
    for i,(x,y,a) in enumerate(((22,-3,2.4),(24,1,2.8),(8,-6,.8),(6,9,-.7),(20,9,-2.2),(28,6,2.9))):h=persona([0,2,3,0,2,0][i],1,'brazos' if i in(1,3) else 'pie');h.location=(x,y,17.27);h.rotation_euler=(0,0,a)
    camara(lambda t:((44-2.2*t,-14+1.5*t,20.4+.5*t),(14,2,24-.7*t)),T,34,.1)
def e07(T):
    gr(.2,1.2,T=T,espuma=.6);p,f=porta_en_marcha(T,0,0,.4);b=b25(True)
    def fb(t):
        if t<1.2:return V((40+34*t+16*t*t,0,20.1+max(0,t-.5)**2*9)),(0,-.13*min(1,t),0)
        return V((40+34*1.2+23+72*(t-1.2),0,24.5+9*(t-1.2))),(0,-.13,0)
    anim(b,fb,T);camara(lambda t:((96+22*t,-46,20+2*t),fb(t)[0]+V((0,0,.5))),T,40,.2)
def e08(T):
    gr(.2,1.4,T=T,espuma=.6);p,f=porta_en_marcha(T,0,0,.4);b=b25(True);b.parent=p;b.location=(-55,0,20.1)
    for i,(x,y) in enumerate(((-38,10.5),(-42,10.8),(-66,10.4),(-45,-10.5))):h=persona([0,2,3,0][i],i,'pie');h.parent=p;h.location=(x,y,17.27);h.rotation_euler=(0,0,-1.6 if y>0 else 1.6)
    camara(lambda t:(f(t)+V((-38+1.5*t,-9.5+2*t,20.2+1.4*t)),f(t)+V((-54,.5,20.4))),T,30,.12)
def e09(T):
    mesa_mapa(T,[((152,35.5),(139.7,35.7),0,.5,.05),((139.7,35.7),(118,29),.55,1.55,.09)],lambda t,P:(P(138-3*t,12,1.75),P(131-3*t,32)),44,2.0,avion=((139.7,35.7),(118,29),.55,1.7,.09))
def e10(T):
    gr(-1.5,2.8,T=T);p=pesquero();bal=lambda t:(V((5*t,0,.6+1.1*math.sin(t*1.7))),(.14*math.sin(t*1.5),-.11*math.sin(t*1.7+1.2),.05*math.sin(t)));anim(p,bal,T);h=persona(4,0,'binos');h.parent=p;h.location=(2.6,-.9,2.62);h.rotation_euler=(0,0,-.1);h=persona(4,0);h.parent=p;h.location=(.4,-1.5,2.62)
    c=portaaviones(0);c.location=(1500,900,0);c.rotation_euler=(0,0,2.6);camara(lambda t:((8+5*t,-10.5+.8*t,5.2),(1+5*t,-.4,4.5)),T,32,.35);rocio(T,(13,0,.8),14,2.2,4,mueve=lambda t:V((5*t,0,0)),vel=1.2)
def e11(T):
    gr(.2,2,T=T);p,f=porta_en_marcha(T,6,0,1);b=b25(True);b.parent=p;b.location=(2,0,20.1)
    for i in range(9):
        h=persona([1,1,0,2,1,1,3,1,2][i],i*1.3,'corre');h.parent=p;x0,y=-14+i*4.2,[-7.5,-6.4,7,8,-8.6,6.4,-7.2,-9.3,9][i]
        for fr in range(-1,int(T*G.fps)+3):h.location=(x0+5.5*fr/G.fps,-y,17.27);h.keyframe_insert('location',frame=fr)
        h.rotation_euler=(0,.08,0)
    camara(lambda t:(f(t)+V((25-2*t,9.6,18.7)),f(t)+V((4,1.5,19.4))),T,30,.45)
def e12(T):
    gr(.75,3,T=T,n=11);p,f=porta_en_marcha(T,15);c=crucero();c.location=(330,210,0);e=estela(180,10,-80);e.parent=c;anim(c,lambda t:(V((330+VEL*t,210,math.sin(t))),(0,.02*math.sin(t*.8),0)),T);d=copia(c,(-260,260,0));roc_proa(T,f)
    camara(lambda t:((250+16*t,-150+8*t,88-6*t),(20+VEL*t,20,8)),T,38,.12)
def e13(T):indicador(T,lambda t:.96-.72*min(1,max(0,(t-.25)/1.5))**.8)
def e14(T):
    gr(.25,2,T=T);p,f=porta_en_marcha(T,0,0,.8);b=b25(True);b.parent=p;b.location=(10,0,20.1);a=copia(b);a.parent=p;a.location=(-10,5,20.1);a.rotation_euler=(0,0,-.1);h=persona(1,0,'pie');h.parent=p;h.location=(20.6,-2.7,17.27);h.rotation_euler=(0,0,-.25)
    camara(lambda t:(f(t)+V((26.4-.5*t,-4.2,18.5+.05*t)),f(t)+V((15,-.9,19.75))),T,34,.1)
def e15(T):
    gr(.1,3,T=T);p,f=porta_en_marcha(T,0,0,1.6);b=b25(True);b.parent=p;b.location=(38,0,20.1);roc_proa(T,f,26,12,24);camara(lambda t:(f(t)+V((10+2*t,1.,26.5)),f(t)+V((130,0,13+4*math.sin(t*.9)))),T,28,.3)
def e16(T):
    gr(.5,4.4,T=T);p=portaaviones(10);P=lambda t:(V((VEL*t,0,1+4.5*math.sin(t*1.15+.4))),(.03*math.sin(t*.9),-.062*math.cos(t*1.15+.1),0));anim(p,P,T);e=estela(260,18,-105);e.parent=p;ola_proa(T,lambda t:V((VEL*t,0,0)),(1,0,0),117,11.5,70,8.5,n=80);camara(lambda t:((212+VEL*t,-46,9+1.6*math.sin(t*1.3)),(92+VEL*t,0,17)),T,36,.4)
def e17(T):
    gr(.1,2.6,T=T);p,f=porta_en_marcha(T,0,0,.8);b=b25(True);z=lambda t:max(0,t-.95);X=lambda t:f(t).x+10+20*t+20*t*t
    fb=lambda t:(V((X(t),0,20.1+f(t).z*(t<.95)+f(.95).z*(t>=.95)+6.5*z(t)+1.5*z(t)**2)),(.05*math.sin(t*4)*min(1,z(t)*3),-.02-.16*min(1,z(t)*2.5),0));anim(b,fb,T);roc_proa(T,f,16,10,16)
    camara(lambda t:(fb(t)[0]+V((-25-3*t,-6.5+1.6*t,4.4-.9*z(t))),fb(t)[0]+V((10,0,.2))),T,33,.45)
def e18(T):
    cielo('nubes',-.5,1,4.2,exp=.05);b=b25();O=[b]+[copia(b) for _ in range(14)]
    for i,o in enumerate(O):r,c=i//3,i%3;x,y,z=-r*30-(c==1)*-13,(c-1)*25+(r%2)*9,(r%3)*6-r*2.2;anim(o,lambda t,x=x,y=y,z=z,i=i:(V((x+70*t,y,z+1.2*math.sin(t*1.4+i))),(.05*math.sin(t*1.1+i),-.02,0)),T)
    camara(lambda t:((34+72*t,-25,9),(-18+70*t,1,-1)),T,34,.2);nubecitas(T,5,((20,190),(-70,60),(-60,-26)),(30,60),alfa=.5)
def e19(T):
    cielo('dia',-.5,1,4.5,exp=.05);mar(T,1.1,9,col=(.012,.06,.08),n=11,centro=(150,0));b=b25();c=copia(b);d=copia(b);F=lambda t:V((78*t,0,7.4+.6*math.sin(t*2.2)));anim(b,lambda t:(F(t),(.05*math.sin(t*1.7),-.01,0)),T);anim(c,lambda t:(V((78*t-30,24,10)),(-.04,0,0)),T);anim(d,lambda t:(V((78*t-62,-4,9)),(.03,0,0)),T)
    camara(lambda t:(F(t)+V((21-3*t,-15,-.6+1.4*t)),F(t)+V((-3,1,1))),T,34,.4);rocio(T,(-7,0,.8),18,5,2.4,mueve=lambda t:V((78*t,0,0)),vel=2.4)
def e20(T):
    tokio(T);b=b25();c=copia(b);d=copia(b);F=lambda t:V((-210+86*t,-20,150));anim(b,lambda t:(F(t),(.06*math.sin(t*1.5)-.05,0,0)),T);anim(c,lambda t:(F(t)+V((46,34,9)),(.03,0,0)),T);anim(d,lambda t:(F(t)+V((88,-20,-10)),(-.05,0,0)),T);camara(lambda t:(F(t)+V((-25+1.5*t,-8,6.5)),F(t)+V((60,6,-1))),T,34,.22)
def e21(T):
    tokio(T);b=b25(bomba=True);F=lambda t:V((330+80*t,30,215));anim(b,lambda t:(F(t),(0,0,0)),T);q=M();v=mat('bomba',(.10,.11,.07),.5);q.loft([ani(x,0,0,r,r,2,18) for x,r in((-1.05,.05),(-.8,.12),(-.3,.23),(.4,.23),(.7,.17),(.85,.03))],v)
    for a in range(4):q.box((-1.0,.17*math.cos(a*pi/2+.78),.17*math.sin(a*pi/2+.78)),(.42,.22,.22),v)
    o=q.obj('bomba');O=[o]+[copia(o) for _ in range(3)]
    for i,o in enumerate(O):s=lambda t,i=i:max(0,t+.62-i*.27);anim(o,lambda t,i=i,s=s:(F(t)+V((.7-.55*i-2*s(t),.12*(-1)**i,-1.1-4.9*s(t)**2)),(0,min(1.2,s(t)*.75),0),1.25),T)
    camara(lambda t:(F(t)+V((-7.5,-9.5,1.8+1.2*t)),F(t)+V((1,.6,-4.8-2.*t))),T,26,.2)
def e22(T):
    tokio(T);camara(lambda t:((60+14*t,-250,120+3*t),(620,60,34)),T,38,.18)
    for p,a,w,f in(((560,120,14),260,34,10),((900,-400,14),240,36,8),((690,420,14),260,36,6),((430,-120,6),150,20,6)):columna(T,p,a,w,16,vel=.09,fuego=f,viento=(-.25,.12))
    explosion(T,.3,(470,20,8),26)
def e23(T):
    cielo('tarde',.25,1,3.4,exp=.2);b=b25();c=copia(b);d=copia(b);F=lambda t:V((80*t,0,0))
    for o,q in((b,(0,0,0)),(c,(36,22,6)),(d,(64,-10,-5))):anim(o,lambda t,q=q:(F(t)+V(q),(.07*math.sin(t*1.6+q[0]),-.02,0)),T)
    camara(lambda t:(F(t)+V((-21,-9,2.6)),F(t)+V((26,4,-.2))),T,38,.2)
def e24(T):
    cielo('noche',1.2,1.1,2.4,exp=1.25);b=b25();F=lambda t:V((72*t,0,0));anim(b,lambda t:(F(t)+V((0,0,1.1*math.sin(t*3.1))),(.16*math.sin(t*2.3),.05*math.sin(t*2.9),0)),T);camara(lambda t:(F(t)+V((21,-17,-1)),F(t)+V((-1,0,.4))),T,36,.7);rayos(T,(.35,.55,1.6),1.1,7);nubecitas(T,12,((0,200),(-60,50),(-26,26)),(26,60),(.05,.065,.095),.55);lluvia(T,520)
def e25(T):indicador(T,lambda t:.2*(1-min(1,t/1.1)),1)
def e26(T):
    montanas(T,'noche',(.03,.045,.03),430,.75,1500,.8,sol=1.3,s=.0008);camara(lambda t:((-60,-20,520-5*t),(120,30,488-9*t)),T,50,.25);p=paracaidas()
    for i,(x,y,z,s) in enumerate(((-22,-10,508,1),(24,18,494,1),(56,-2,522,1),(98,46,488,1),(120,14,512,1))):
        o=p if i==0 else copia(p);o.parent=None;anim(o,lambda t,x=x,y=y,z=z,i=i:(V((x+2*t,y+1.5*t,z-5.5*t)),(.13*math.sin(t*1.5+i),.1*math.sin(t*1.2+i*2),i)),T)
    b=b25();anim(b,lambda t:(V((230+45*t,150-50*t,545-10*t)),(-.25,.14,-.8)),T);columna(T,(226,152,545),30,7,12,vel=.5,fuego=6,viento=(-1.8,1.2),mueve=lambda t:V((45*t,-50*t,-10*t)));lluvia(T,380);rayos(T,(1.0,1.15),1.1,5)
def e27(T):
    cielo('gris',.9,1.25,3,niebla=700,exp=.75);h=lambda x,y:1.2*noise.noise(V((x*.03,y*.03,0)));terreno(h,(-120,500,-300,300),120,mat('nieve',(.72,.76,.82),.7,0,.06,.4,.05));bosque(420,(60,420,-240,240),h,nieve=1,esc=(1,2.2));b=b25(True,helices=False);b.location=(16,4,2.95+.2);b.rotation_euler=(0,0,-2.5)
    for i,(x,y,a,t) in enumerate(((2,-3.6,.5,1),(3.4,-5,1.,1),(5.2,-4.6,1.5,1),(7.4,-7.8,2.4,3),(8.6,-6.6,2.7,3))):p=persona(t,i*.7,'pie');p.location=(x,y,h(x,y));p.rotation_euler=(0,0,a)
    camara(lambda t:((-6.5+.5*t,-15+.6*t,2.6),(8,0,3.1)),T,36,.1)
    for i in range(46):
        q=V((random.uniform(-6,14),random.uniform(-13,2),random.uniform(0,9)));z=random.uniform(.05,.12);puff(T,lambda t,q=q,z=z:(q+V((.8*t,.2*math.sin(t*2+q.x),-1.1*t)),z,.9),'espuma',(.8,.84,.9))
def e28(T):
    P,alt=aldea(T);farol=mat('farol',(1,.55,.18),.5,emi=30)
    for i,(x,y,t,s,ps) in enumerate(((9,-2.1,4,'paja','camina'),(10.6,-.6,1,None,'camina'),(11.8,.7,1,None,'camina'),(12.6,-1.9,5,None,'camina'),(14.6,.2,1,None,'camina'),(16,-1.4,4,'paja','camina'))):
        h=persona(t,i*1.3+.7,'corre' if 0 else 'pie',s);anim(h,lambda t,x=x,y=y,i=i:(V((x+1.25*t,y+.08*t,alt(x+1.25*t,y)+.05*abs(math.sin(t*5+i)))),(0,.04,.05*math.sin(t*5+i))),T)
        if i in(0,5):
            q=M();q.tube((.25,-.26,.62),(.25,-.26,.86),.09,farol,n=10);q.tube((.25,-.26,.86),(.2,-.26,1.02),.01,negro());f=q.obj();f.parent=h;l=bpy.data.lights.new('l','POINT');l.color=(1,.55,.2);l.energy=95;l.shadow_soft_size=.1;e=link(bpy.data.objects.new('l',l));e.parent=h;e.location=(.35,-.36,.75)
    camara(lambda t:((2.5+1.05*t,-1.3,alt(4,0)+1.85+.05*t),(24+1.*t,-.6,alt(20,0)+2.1)),T,36,.12);nubecitas(T,9,((30,150),(-60,60),(0,9)),(26,50),(.05,.065,.09),.35,V((0,1.5,0)))
def e29(T):
    P,alt=aldea(T,1);camara(lambda t:((-26+1.6*t,-6,alt(0,0)+11+.3*t),(96,-3,alt(80,0)+13)),T,42,.08)
    for i,p in enumerate(P):columna(T,p+V((0,0,4)),75+i*6,8,13,vel=.1,fuego=5,viento=(.15,.35),col=(.035,.028,.028));l=bpy.data.lights.new('l','POINT');l.color=(1,.36,.08);l.energy=26000;l.shadow_soft_size=3;e=link(bpy.data.objects.new('l',l));e.location=p+V((-9,0,7))
def e30(T):
    al=lambda x,y:10*noise.noise(V((x*.02,y*.02,2)))+max(0,x-40)*.5*(1+.6*noise.noise(V((x*.007,y*.007,3))));cielo('gris',2.6,1.2,3.2,niebla=600,exp=.55);terreno(al,(-60,900,-420,420),190,mat('ladera',(.085,.085,.045),.95,0,.55,.35,.25));bosque(330,(46,460,-240,240),al);b=b25(helices=False);b.location=(20,5,al(20,5)+.75);b.rotation_euler=(.2,.09,-2.65);r=random.Random(6);q=M()
    for i in range(46):x,y=r.uniform(4,34),r.uniform(-9,14);q.box((x,y,al(x,y)+.12),(r.uniform(.2,1.3),r.uniform(.1,.9),r.uniform(.05,.3)),olive() if i%3 else mat('metal',(.35,.35,.36),.35,.9),r.random()*3)
    q.obj();a=M();a.box((9.05,-2.2,al(9,-2.2)+.2),(.6,.7,.6),mat('roca',(.12,.115,.10),.95,0,.4,2,.05));a.obj();p=persona(1,0,'sentado');p.location=(9,-2.2,al(9,-2.2)+.05);p.rotation_euler=(0,0,-2.2);camara(lambda t:((1.2+.45*t,-9.5+.45*t,al(2,-9)+2.1+.1*t),(12.2,.4,al(10,-1)+1.7)),T,36,.06);columna(T,(19,6,al(19,6)+2),34,3.4,14,vel=.09,viento=(.3,.25),col=(.09,.09,.095),alfa=.8)
def e31(T):
    w=bpy.data.worlds.new('w');G.s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.03,.035,.05,1);G.fog=(900,(0,0,0));au=mat('oro',(.95,.62,.18),.24,1,.12,5);vd=mat('laurel',(.02,.16,.05),.3,.5,.3,5);az=mat('cinta',(.10,.26,.55),.85,0,.08,30);bl=mat('blanco2',(.85,.85,.82),.6);q=M();q.box((0,.45,0),(30,.1,30),mat('tercio',(.018,.014,.03),.95,0,.4,.8,.05));q.obj();q=M()
    st=lambda r,y,ri=.40:[(math.sin(a*pi/5)*(r if a%2 else r*ri),y,math.cos(a*pi/5)*(r if a%2 else r*ri)) for a in range(10)]
    v=st(1.25,0)+st(1.25,-.1)+[(0,-.36,0)];q.add(v,[(a,(a+1)%10,10+(a+1)%10,10+a) for a in range(10)]+[(10+a,10+(a+1)%10,20) for a in range(10)],au)
    for a in range(5):an=(2*a+1)*pi/5;q.ball((1.29*math.sin(an),-.06,1.29*math.cos(an)),.09,au,16)
    N=60;q.loft([[((1.02+.085*math.cos(b))*math.cos(a*2*pi/N),-.06+.085*math.sin(b),(1.02+.085*math.cos(b))*math.sin(a*2*pi/N)) for b in[c*pi/5 for c in range(10)]] for a in range(N+1)],vd,False)
    for a in range(28):an=a*2*pi/28;p=V((1.02*math.cos(an),-.15,1.02*math.sin(an)));q.ball(p,(.07,.04,.11),vd,8)
    q.tube((0,-.2,0),(0,-.4,0),.36,au,.30,40);q.ball((0,-.4,0),(.29,.09,.29),au,24);q.box((0,-.08,1.52),(1.2,.12,.18),au)
    n=24
    for s in(-1,1):
        R=[]
        for i in range(n):k=i/(n-1);z=1.6+k*3.2;x=s*k*1.55;y=-.05-.16*math.sin(k*pi*1.6)*(1 if s>0 else .7)-.05*(s>0);R.append([(x-.52,y,z),(x+.52,y,z),(x+.52,y+.02,z),(x-.52,y+.02,z)])
        q.loft(R,az,True)
    for a in range(13):r=[0,.16,.32][a%3];x,z=[(-.34,1.8),(-.12,1.76),(.12,1.76),(.34,1.8),(-.24,1.97),(0,1.95),(.24,1.97),(-.36,2.14),(-.12,2.12),(.12,2.12),(.36,2.14),(-.2,2.3),(.2,2.3)][a];q.add([(x+math.sin(b*pi/5)*(.07 if b%2==0 else .03),-.21,z+math.cos(b*pi/5)*(.07 if b%2==0 else .03)) for b in range(10)],[tuple(range(10))],bl)
    o=q.obj();anim(o,lambda t:((0,0,0),(0,0,.42-.34*t)),T)
    for p,e,c in(((-3.5,-4,4),330,(1,.86,.66)),((4,-2.5,1),160,(.55,.7,1)),((0,-5,-3),70,(1,.7,.4))):l=bpy.data.lights.new('l','AREA');l.size=1.6;l.energy=e;l.color=c;ob=link(bpy.data.objects.new('l',l));ob.location=p;ob.rotation_euler=(-V(p)).to_track_quat('-Z','Y').to_euler()
    camara(lambda t:((.5-.3*t,-8.2+.5*t,.7),(0,0,1.0)),T,56,.03,8.2,2)
def e32(T):
    cielo('tarde',-.12,1,3.2,exp=.2);b=b25();c=copia(b);F=lambda t:V((66*t,0,0));anim(b,lambda t:(F(t),(-.10-.07*t,-.03,0)),T);anim(c,lambda t:(F(t)+V((-28,26,4)),(-.06,-.03,0)),T);camara(lambda t:(F(t)+V((17,-19+1.2*t,3.)),F(t)+V((-1.5,1.5,1.2))),T,36,.15)
CORTES=[('01',0),('02',2),('03',4.35),('04',7.23),('05',9.23),('06',13.4),('07',18.15),('08',20.75),('09',22.43),('10',24.43),('11',27.85),('12',29.35),('13',32.83),('14',34.95),('15',36.98),('16',38.66),('17',41.15),('18',43.33),('19',45.35),('20',47.39),('21',49.79),('22',51.11),('23',53.),('24',54.35),('25',56.71),('26',58.5),('27',60.83),('28',63.07),('29',68.43),('30',72.67),('31',76.75),('32',78.85)];FIN=80.94
if __name__=='__main__':
    d,q=sys.argv[1:3];mu=len(sys.argv)>3;gr_=mu and sys.argv[3][0]=='g'
    if gr_:sys.argv[3]=sys.argv[3][1:] # g.5 : un cuadro a tamaño real
    for k in(q.split(',') if q!='todo' else [c[0] for c in CORTES]):
        i=[c[0] for c in CORTES].index(k);T=(CORTES[i+1][1] if i+1<len(CORTES) else FIN)-CORTES[i][1];t=time.time()
        try:
            escena(*((270,480,8) if mu and not gr_ else (1080,1920,8)),15);globals()['e'+k](T)
            if mu:
                f=int(T*G.fps*(float(sys.argv[3]) if sys.argv[3]!='m' else .6));render(f'{d}/{k}',T,[f]);os.replace(f'{d}/{k}/{f:04d}.jpg',f'{d}/m{k}.jpg')
            else:render(f'{d}/{k}',T)
            print('ok',k,round(T,2),round(time.time()-t,1),flush=True)
        except Exception as e:import traceback;traceback.print_exc();print('ERROR',k,e,flush=True)
