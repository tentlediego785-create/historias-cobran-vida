# personas con forma humana: cara, manos, botas y ropa con pliegues. Sustituye a lib3d.persona
from lib3d import *
import lib3d as B
import bmesh
def tela(k,col,esc=1):
    if k in B._mc:return B._mc[k][0]
    m=mat(k,col,.88,0,.22,5);n=m.node_tree;b=n.nodes['Principled BSDF'];L=n.links.new;tc=n.nodes.new('ShaderNodeTexCoord');z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=9*esc;z.inputs['Detail'].default_value=3;z.inputs['Distortion'].default_value=1.4;L(tc.outputs['Object'],z.inputs['Vector']);bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.035;L(z.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if 'Sheen Weight' in b.inputs:b.inputs['Sheen Weight'].default_value=.25
    return m
def piel():
    if 'piel' in B._mc:return B._mc['piel'][0]
    m=mat('piel',(.46,.27,.185),.52,0,.10,9);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.02,.008,.004);return m
def funde(m,vox,suave=6):
    """une las piezas de una malla en una sola superficie continua"""
    o=m.obj('p');r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;r.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.factor=.5;s.iterations=suave
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));V_=[v.co[:] for v in me.vertices];F=[tuple(p.vertices) for p in me.polygons];bpy.data.objects.remove(o);bpy.data.meshes.remove(me);return V_,F
def persona(t=0,fase=0,pose='pie',sombrero=None,vox=.013,civil=False):
    sk=piel();R=[((.03,.045,.09),(.03,.045,.09)),((.115,.06,.032),(.16,.14,.09)),((.42,.24,.03),(.03,.045,.09)),((.22,.19,.11),(.2,.17,.1)),((.09,.13,.18),(.06,.06,.07)),((.2,.07,.06),(.06,.06,.07))][t%6]
    a=tela(f'ropa{t%6}',R[0]);b=tela(f'pant{t%6}',R[1],.8);k=mat('bota',(.018,.013,.010),.42,0,.3,14,.02);s=math.sin(fase)*(.55 if pose=='corre' else .06);z=.93;P,A,K,S,H=M(),M(),M(),M(),M()
    def miembro(m,pts,rs,mt):
        for i in range(len(pts)-1):m.tube(pts[i],pts[i+1],rs[i],mt,rs[i+1],12)
        for p,r in zip(pts,rs):m.ball(p,r*1.0,mt,12)
    def bota(x,y,zz=0,r=0):
        K.box((x+.055,y,zz+.018),(.29,.092,.034),k);K.ball((x+.13,y,zz+.045),(.075,.05,.048),k,14);K.ball((x+.04,y,zz+.06),(.10,.046,.06),k,14);K.ball((x-.035,y,zz+.05),(.052,.045,.05),k,12);K.tube((x-.01,y,zz+.06),(x-.012,y,zz+.21),.052,k,.062,14)
    def mano(p,d,ab=False):
        p,d=V(p),V(d).normalized();l=d.orthogonal().normalized();w=d.cross(l);q=p+d*.045;S.ball(tuple(q),(.034,.034,.04),sk,10)
        for i in range(4):
            u=l*(-.027+.018*i);e=q+u+d*(.055 if not ab else .075)+w*(.0 if ab else .018);S.tube(tuple(q+u*.8),tuple(e),.0115,sk,.010,8);S.tube(tuple(e),tuple(e+d*.022+w*(.004 if ab else .024)),.0105,sk,.0085,8);S.ball(tuple(e),.0112,sk,8)
        S.tube(tuple(q),tuple(q+d*.035-l*.045),.0135,sk,.0105,8)
    if pose=='sentado':
        for q in(-1,1):miembro(P,[(0,q*.10,.5),(.42,q*.14,.62),(.53,q*.13,.2)],[.10,.072,.058],b);bota(.55,q*.13,0)
        T=[(.45,.95,0),(.62,1,.02),(.78,1.05,.06),(.92,1.12,.1),(1.02,1.0,.14),(1.08,.55,.17)];hom=[(.12,q*.2,1.0) for q in(-1,1)];codo=[(.27,q*.29,.74) for q in(-1,1)];mu=[(.47,q*.10,.68) for q in(-1,1)];hx,hz=.25,1.2
    else:
        for q in(-1,1):
            x=q*s;c=max(0,-q*s)*.5 if pose=='corre' else 0;miembro(P,[(0,q*.09,z),(x*.55+.04+c*.3,q*.105,.5),(x,q*.105,.17+c*.35)],[.098,.072,.06],b);bota(x,q*.105,c*.35 if c>.02 else 0)
        l=.12 if pose=='corre' else 0;T=[(.915,.97,0),(.96,1.0,0),(1.08,.90,0),(1.22,1.02,0),(1.34,1.12,0),(1.43,1.02,0),(1.49,.55,0)];T=[(h,w,l*(h-.9)) for h,w,_ in T];hom=[(l*.5,q*.19,1.425) for q in(-1,1)];codo=[];mu=[];hx,hz=l*.7,1.665
        for i,q in enumerate((-1,1)):
            x=-q*s
            if pose=='binos':codo.append((.17,q*.31,1.30));mu.append((.215,q*.075,1.585))
            elif pose=='brazos':codo.append((.03,q*.36+.05*math.sin(fase*3+q)*0,1.66));mu.append((.02+.05*math.sin(fase+q),q*.31,1.91))
            elif pose=='corre':codo.append((x*.55-.05,q*.27,1.17));mu.append((x*.55+.17,q*.20,1.24+.1*x))
            else:codo.append((x*.45-.03,q*.265,1.16));mu.append((x*.45+.07,q*.255,.93))
    A.loft([[(x+.125*w*math.cos(c*pi/12),.182*w*math.sin(c*pi/12),h) for c in range(24)] for h,w,x in T],a)
    for h0,c,m0,q in zip(hom,codo,mu,(-1,1)):
        miembro(A,[h0,c,m0],[.066,.052,.04],a);d=V(m0)-V(c);mano(m0,d if pose!='binos' else V((.3,-q*.4,.6)),pose=='brazos')
        A.tube((h0[0],h0[1]*.35,h0[2]+.055),h0,.05,a,.062,12)
    cu=(hx-.02,0,hz-.165);A.loft([[(cu[0]+r*math.cos(c*pi/8),r*.95*math.sin(c*pi/8),cu[2]+h) for c in range(16)] for r,h in((.085,-.04),(.074,.0),(.071,.035),(.06,.03))],a)
    if pose!='sentado':P.loft([[(l*0+.118*math.cos(c*pi/12),.172*math.sin(c*pi/12),h) for c in range(24)] for h in(.86,.93)],b);K.loft([[(.123*math.cos(c*pi/12),.18*math.sin(c*pi/12),h) for c in range(24)] for h in(.905,.935)],k)
    # cabeza
    S.tube((hx-.018,0,hz-.2),(hx-.008,0,hz-.05),.052,sk,.05,14);S.ball((hx-.012,0,hz+.028),(.098,.076,.098),sk,20);S.ball((hx+.022,0,hz-.035),(.066,.058,.075),sk,18);S.ball((hx+.052,0,hz-.088),(.030,.030,.024),sk,12)
    for q in(-1,1):S.ball((hx+.043,q*.035,hz-.02),(.036,.025,.022),sk,12);S.ball((hx-.012,q*.077,hz-.008),(.020,.010,.031),sk,10);S.ball((hx+.066,q*.027,hz+.028),(.018,.024,.009),sk,10)
    S.tube((hx+.078,0,hz+.018),(hx+.099,0,hz-.022),.0095,sk,.0145,10);S.ball((hx+.096,0,hz-.024),(.015,.0165,.012),sk,10);S.ball((hx+.077,0,hz-.056),(.014,.026,.010),sk,10)
    o=M()
    for m,vx,su,mt in((A,vox,7,a),(P,vox,6,b),(K,vox*.8,4,k),(S,vox*.55,3,sk)):v,f=funde(m,vx,su);o.add(v,f,mt,True)
    bl=mat('ojo',(.62,.60,.56),.25);ir=mat('iris',(.02,.015,.012),.2);la=mat('labio',(.32,.13,.10),.55)
    for q in(-1,1):o.ball((hx+.0665,q*.0285,hz+.012),(.0125,.0155,.0095),bl,12);o.ball((hx+.0765,q*.0285,hz+.012),(.0045,.0068,.0068),ir,10);o.tube((hx+.081,q*.012,hz+.033),(hx+.070,q*.046,hz+.035),.0042,mat('ceja',(.03,.018,.01),.8),.0025,6)
    o.tube((hx+.089,-.021,hz-.0565),(hx+.089,.021,hz-.0565),.0035,la,.0035,6)
    pe=mat('pelo',(.022,.015,.01),.65,0,.4,30,.02) if t%6!=1 else None
    def gorro(m,bajo=0,e=1.06,n=28):
        r=[]
        for i in range(9):
            u=i/8;an=u*pi/2;f=[]
            for c in range(n):
                q=c*2*pi/n;co=math.cos(q);z0=(.07 if co>.55 else .07-(.55-co)*.075 if co>0 else .017+co*.095)-bajo*(co<.55);R=1 if co<.3 else 1-.02*(co-.3);z=z0+(.103*e+.03-z0)*math.sin(an);w=math.cos(an)**.75;f.append((hx-.013+.099*e*w*co*R,.078*e*w*math.sin(q),hz+z))
            r.append(f)
        o.loft(r,m)
    if sombrero=='paja':o.loft([[(hx+r*math.cos(c*pi/16),r*math.sin(c*pi/16),hz+h) for c in range(32)] for r,h in((.31,.02),(.30,.028),(.13,.10),(.07,.17),(.01,.2))],mat('paja',(.45,.32,.13),.8,0,.3,30,.02))
    elif t%6==1:gorro(mat('cuero',(.07,.035,.018),.5,0,.3,20,.01) if not civil else mat('pelo2',(.05,.028,.014),.7,0,.4,40,.03),.05*(not civil),1.09);[o.tube((hx+.092,q*.033,hz+.068),(hx+.100,q*.033,hz+.068),.026,k,.024,14) for q in((-1,1) if not civil else ())]
    elif t%6 in(0,2):gorro(pe,0,1.05);o.loft([[(hx-.012+r*math.cos(c*pi/12),r*.88*math.sin(c*pi/12),hz+h+.012*math.sin(c*pi/12)**2) for c in range(24)] for r,h in((.106,.062),(.112,.115),(.10,.118),(.098,.085))],mat('blanco',(.62,.62,.58),.7,0,.08,20));o.loft([[(hx-.012+r*math.cos(c*pi/12),r*.88*math.sin(c*pi/12),hz+h) for c in range(24)] for r,h in((.099,.09),(.095,.128),(.05,.145),(.01,.147))],mat('blanco',(.62,.62,.58),.7))
    elif t%6>3:gorro(pe,0,1.07)
    else:gorro(pe,0,1.05);o.loft([[(hx-.01+r*math.cos(c*pi/12),r*.9*math.sin(c*pi/12),hz+h) for c in range(24)] for r,h in((.103,.055),(.125,.115),(.10,.14),(.01,.142))],a);o.loft([[(hx+.07+.075*math.cos(c*pi/12),.075*math.sin(c*pi/12),hz+h-.02*math.cos(c*pi/12)) for c in range(24)] for h in(.058,.066)],k)
    if pose=='binos':
        for q in(-1,1):o.tube((hx+.085,q*.032,hz+.012),(hx+.20,q*.036,hz+.015),.022,k,.034,14)
        o.box((hx+.13,0,hz+.014),(.05,.05,.02),k)
    if t%6==1 and pose!='sentado' and not civil:
        o.tube((hx*.2+.128,0,1.0),(hx*.8+.115,0,1.44),.004,mat('metal',(.35,.35,.36),.35,.9),.004,6)
    return o.obj('persona')
