from lib import *
import cara as K,hashlib
CD=os.environ.get('CARAS','/tmp/caras');os.makedirs(CD,exist_ok=True)
IM={}
def imagen(q,kw):
    k=q+hashlib.md5(repr(sorted(kw.items())).encode()).hexdigest()[:12]
    if k not in IM:
        p=f'{CD}/{k}.png'
        if not os.path.exists(p):K.cara(q,**kw).save(p+f'.{os.getpid()}');os.replace(p+f'.{os.getpid()}',p)
        IM[k]=bpy.data.images.load(p)
        if len(IM)>60:
            a=next(iter(IM));bpy.data.images.remove(IM.pop(a))
    return IM[k]
def plano_cara(w,h,img0,em=0,pa=None,loc=(0,0,0)):
    bm=bmesh.new();uv=bm.loops.layers.uv.new();n=1
    vs=[bm.verts.new((x*w/2,0,z*h/2)) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))];f=bm.faces.new(vs)
    for l,c in zip(f.loops,((0,0),(1,0),(1,1),(0,1))):l[uv].uv=c
    m=bpy.data.materials.new('cara');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];t=N.new('ShaderNodeTexImage');t.image=img0;t.extension='CLIP'
    L.new(t.outputs[0],b.inputs['Base Color']);tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');L.new(t.outputs[1],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(b.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],N['Material Output'].inputs['Surface']);b.inputs['Roughness'].default_value=.45
    if em:L.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    m.surface_render_method='BLENDED';o=obj('cara',malla(bm,liso=False),loc,(0,0,0),pa,m);o.visible_shadow=False;return o,t
class Gente:
    def __init__(s,q):
        s.q=q;coleccion(q);s.r=vacio();s.B=vacio((0,0,.78),s.r);s.H=vacio((0,0,.60),s.B)
        {'beto':s._beto,'jefe':s._jefe,'chuy':s._chuy}[q]()
        s.cara,s.tex=plano_cara(.86,.80,imagen(q,{}),.5 if q=='chuy' else .05,s.H,(0,-.4035,.42));s.l=[None]*4
    def cabeza(s,piel):
        s.piel=piel;caja((.94,.80,.84),(0,0,.43),piel,.13,s.H,seg=8)
        for x in(-1,1):caja((.09,.17,.22),(x*.49,.02,.40),piel,.04,s.H,seg=4)
        capsula(.13,.16,piel,loc=(0,0,-.1),pa=s.H)
    def miembros(s,man,ant,pan,zap,ma=None,an=3,rb=.098):
        s.br={};s.pi={}
        for n,x in(('R',-1),('L',1)):
            u=capsula(rb,.27,man,rb*.93,anillos=an,pa=s.r);f=capsula(rb*.95,.23,ant,rb*.74,anillos=an if an else 0,pa=s.r)
            puno=dona(rb*.78,.022,(0,0,.245),ma or man,f)
            hs={p:mano(s.piel,p,-x) for p in('abierta','puno','punta')}
            for h in hs.values():h.parent=f;h.location=(0,0,.26)
            s.br[n]=(u,f,hs,x)
            if pan:
                t=capsula(.125,.34,pan,.108,pa=s.r);c=capsula(.11,.33,pan,.108,pa=s.r);z=vacio(pa=s.r);zap(z);s.pi[n]=(t,c,z,x)
    def tenis(s,z):
        b=mat('f4f1ea',.4);caja((.18,.34,.05),(0,-.06,.025),b,.022,z);caja((.17,.32,.11),(0,-.05,.09),mat('d9472b',.4),.05,z,seg=5,top=.86);caja((.12,.1,.04),(0,-.17,.12),b,.02,z);dona(.095,.022,(0,.03,.14),b,z)
    def zapato(s,z):
        caja((.18,.34,.13),(0,-.05,.065),mat('1b1412',.25),.055,z,seg=5)
    def _beto(s):
        cu=mat('e8541d',.32,coat=.4);ne=mat('1d2230',.45);az=mat('26406e',.6);cr=mat('fff3dc',.5);s.cabeza(mat('b0734a',.45))
        caja((.60,.40,.34),(0,0,.44),cu,.13,s.B,seg=7,top=.94);caja((.61,.41,.24),(0,0,.22),cu,.11,s.B,seg=7);caja((.55,.37,.16),(0,0,.07),ne,.05,s.B,seg=4)
        caja((.05,.02,.46),(0,-.203,.33),ne,.008,s.B);caja((.022,.02,.40),(0,-.212,.34),mat('d8d8d8',.25,1),.006,s.B)
        dona(.17,.055,(0,0,.605),cu,s.B)
        cil(.075,.02,(.17,-.206,.45),cr,s.B,(math.pi/2,0,0));cil(.055,.024,(.17,-.21,.45),mat('f2b632',.5),s.B,(math.pi/2,0,0))
        for x,z in((-.02,.02),(.022,.0),(0,-.025)):cil(.013,.03,(.17+x,-.211,.45+z),mat('c22a1f',.5),s.B,(math.pi/2,0,0))
        for x in(-1,1):tubo([(x*.06,-.2,.58),(x*.07,-.235,.5),(x*.065,-.235,.40)],.011,cr,s.B)
        # pelo y gorra
        pe=mat('17100e',.5);caja((.965,.62,.34),(0,.105,.60),pe,.07,s.H,seg=5)
        g=mat('c9241c',.38,coat=.2);caja((1.0,.86,.30),(0,.01,.80),g,.14,s.H,seg=8,top=.93);caja((1.01,.87,.05),(0,.01,.685),mat('8f1712',.4),.022,s.H)
        caja((.80,.30,.045),(0,-.51,.70),g,.02,s.H,(.12,0,0),seg=4,top=1);esfera(.035,(0,0,.955),g,s.H)
        cil(.12,.03,(0,-.425,.82),cr,s.H,(math.pi/2,0,0));p=torno([(0,-.012),(.085,-.012),(.085,.012),(0,.012)],(0,-.445,.815),mat('f2b632',.5),s.H,(math.pi/2,math.pi/2,0),3);
        for x,z in((-.018,.03),(.02,.025),(0,-.02)):cil(.012,.01,(x,-.46,.815+z),mat('c22a1f',.5),s.H,(math.pi/2,0,0),seg=12)
        s.miembros(cu,cu,az,s.tenis,ne)
    def _jefe(s):
        bl=mat('f1ede4',.5);s.cabeza(mat('d99a72',.45));caja((.82,.56,.62),(0,-.01,.33),bl,.2,s.B,seg=8);ro=mat('b3271e',.5)
        caja((.66,.04,.62),(0,-.29,.2),ro,.018,s.B);tubo([(-.3,-.27,.5),(0,-.31,.60),(.3,-.27,.5)],.022,ro,s.B);texto('BRUNO',.12,(0,-.313,.3),bl,pa=s.B,ex=.004)
        dona(.18,.05,(0,0,.61),ro,s.B)
        pe=mat('2a1a12',.5);caja((.965,.6,.30),(0,.12,.62),pe,.09,s.H,seg=5);b2=mat('fbf8f1',.55);cil(.42,.2,(0,0,.92),b2,s.H,b=.03)
        for i in range(7):a=i*2*math.pi/7;esfera(.2,(.27*math.cos(a),.27*math.sin(a),1.12),b2,s.H,(1,1,.85))
        esfera(.3,(0,0,1.16),b2,s.H,(1,1,.8))
        for x in(-1,1):tubo([(x*.01,-.44,.29),(x*.12,-.46,.275),(x*.22,-.44,.25),(x*.29,-.42,.31)],.05,pe,s.H,rs=[1,1.15,.8,.25])
        esfera(.075,(0,-.44,.36),mat('d4886a',.4),s.H)
        s.miembros(bl,s.piel,mat('2b2b33',.6),s.zapato,bl,0,.105)
        r=s.rod=vacio(pa=s.br['R'][1],loc=(0,0,.32),rot=(0,math.pi/2,0));w=mat('c98f55',.5,tex='madera',esc=14,h2='a86f3a');cil(.06,.5,(0,0,.0),w,r);cil(.025,.76,(0,0,0),w,r)
    def _chuy(s):
        s.brillo=[]
        def f(h,e=.55,ro=.4):
            m=mat(h,ro,em=e);s.brillo.append((m,e));return m
        s.cabeza(f('7fb4dc',.45));ba=f('5a3f9e',.5);so=f('b9a4f0',.6);bl=f('e8f4ff',.7)
        caja((.62,.42,.62),(0,0,.32),ba,.15,s.B,seg=7);torno([(.27,.05),(.30,-.15),(.35,-.4),(.40,-.62),(.38,-.64),(.2,-.6),(0,-.58)],(0,0,0),ba,s.B,seg=60,esc=(1.05,.8,1),ondas=.035)
        for x in(-1,1):tubo([(x*.2,-.1,.63),(x*.13,-.215,.48),(x*.02,-.235,.16)],.045,so,s.B)
        dona(.285,.032,(0,0,.1),so,s.B).scale=(1.12,.80,1);tubo([(.05,-.25,.1),(.09,-.29,-.05),(.07,-.32,-.22)],.02,so,s.B);tubo([(-.02,-.25,.1),(-.05,-.29,-.05),(-.04,-.31,-.18)],.02,so,s.B)
        caja((.965,.42,.30),(0,.2,.36),bl,.1,s.H,seg=5)
        go=f('8d6be0',.5);torno([(.50,0),(.49,.1),(.42,.26),(.28,.42),(.13,.55),(0,.6)],(0,.02,.80),go,s.H,esc=(1,.92,1));caja((1.05,.92,.13),(0,0,.80),bl,.06,s.H,seg=5)
        tubo([(0,.02,1.3),(.18,.02,1.36),(.42,.0,1.2),(.56,-.02,.98)],.09,go,s.H,rs=[1,.9,.7,.5]);esfera(.1,(.58,-.02,.92),bl,s.H)
        for x in(-1,1):tubo([(x*.01,-.44,.29),(x*.13,-.47,.27),(x*.25,-.45,.2),(x*.33,-.42,.12)],.062,bl,s.H,rs=[1,1.2,.9,.3])
        esfera(.075,(0,-.45,.37),f('9cc6ea',.5),s.H)
        s.miembros(ba,ba,None,None,so,0,.1)
        s.chan=[]
        for x in(-1,1):
            z=vacio((x*.14,-.05,.02),s.r);capsula(.06,.2,s.piel,loc=(0,.05,.09),pa=z);caja((.14,.26,.09),(0,-.03,.05),s.piel,.04,z);caja((.17,.33,.04),(0,-.04,-.01),bl,.018,z);tubo([(-.075,-.06,.0),(0,-.09,.125),(.075,-.06,.0)],.022,f('ff8a4a',.5),z);s.chan.append(z)
    # ---- poses
    def pon(s,loc=(0,0,0),giro=0,cab=(0,0,0),R=None,L=None,mR='abierta',mL='abierta',pie=None,cad=0,inc=0,lado=0,cara=None,sent=0,esc=1):
        COL[s.q].hide_render=False
        s.r.location=loc;s.r.rotation_euler=(0,0,giro);s.r.scale=(esc,)*3
        s.B.location=(0,0,.78+cad-sent*.0);s.B.rotation_euler=(inc,lado,0);s.H.rotation_euler=(cab[0],cab[1],cab[2])
        MB=Matrix.Translation(s.B.location)@s.B.rotation_euler.to_matrix().to_4x4()
        for n,T,p in(('R',R,mR),('L',L,mL)):
            u,f,hs,x=s.br[n];S=MB@V((x*(.36 if s.q!='jefe' else .43),0,.50));T=V(T) if T else V((x*.47,-.05,.80+cad))
            e,w=ik(S,T,.29,.33,V((x*.7,.55,-.6)))
            u.location=S;u.rotation_mode='QUATERNION';u.rotation_quaternion=(e-S).to_track_quat('Z','Y')
            d=(w-e).normalized();ax=V((0,1,0))
            if abs(d.dot(ax))>.8:ax=V((0,0,1))
            y=(ax-d*ax.dot(d)).normalized();xx=y.cross(d);f.location=e;f.rotation_mode='QUATERNION';f.rotation_quaternion=Matrix((xx,y,d)).transposed().to_quaternion()
            for k,h in hs.items():visible(h,k==p)
        for n,(t,c,z,x) in s.pi.items():
            A=MB@V((x*.145,0,.0));P=V((pie or {}).get(n,(x*.17,0,0)));an=P+V((0,.03,.13));k,w=ik(A,an,.36,.34,V((x*.15,-1,.1)))
            t.location=A;t.rotation_mode='QUATERNION';t.rotation_quaternion=(k-A).to_track_quat('Z','Y');c.location=k;c.rotation_mode='QUATERNION';c.rotation_quaternion=(w-k).to_track_quat('Z','Y');z.location=P
        if cara is not None:s.tex.image=imagen(s.q,cara)
    def anda(s,f,a=.24):
        "paso: devuelve pies y altura"
        r={}
        for n,x,o in(('R',-1,0),('L',1,math.pi)):
            q=f+o;r[n]=(x*.15,-a*math.cos(q),max(0,math.sin(q))*.13)
        return r,abs(math.sin(f))*.035-.03
