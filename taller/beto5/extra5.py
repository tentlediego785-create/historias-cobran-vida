# lo nuevo de la parte 5: el peso, el ticket, el gorro de jefe, la gorra de Bruno, la chancla de mama y el panteon
from extra4 import *
def hacer5(A,B,J):
    pl=N('dfe2ea',.42,.35);os_=N('3a3d48',.6)
    coleccion('peso');h=A['peso']=vacio();z=vacio((0,0,0),h,(math.pi/2,0,0));cil(.30,.035,(0,0,0),pl,z,b=.008,seg=60);dona(.285,.014,(0,0,.018),pl,z,seg=60);dona(.285,.014,(0,0,-.018),pl,z,seg=60)
    for i in range(36):a=i*math.pi/18;esfera(.009,(.255*math.cos(a),.255*math.sin(a),.018),pl,z)
    texto('1',.27,(0,-.022,.05),os_,pa=h,ex=.006);texto('PESO',.085,(0,-.022,-.10),os_,pa=h,ex=.006);texto('1986',.06,(0,-.022,-.18),os_,pa=h,ex=.006)
    pa_=N('fbf6e6',.75);ne=N('1c1614',.8);ro=N('d92a1c',.6)
    def ticket(nm):
        coleccion(nm);h=A[nm]=vacio();bm=bmesh.new();n=14;pts=[(-.25,.40),(.25,.40)]+[(.25-.5*k/n,-.40-(.025 if k%2 else 0)) for k in range(n+1)];F=[[bm.verts.new((x,y,q)) for x,q in pts] for y in(-.004,.004)];bm.faces.new(F[0]);bm.faces.new(F[1][::-1]);m=len(pts)
        for k in range(m):bm.faces.new((F[0][k],F[1][k],F[1][(k+1)%m],F[0][(k+1)%m]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);obj('tk',malla(bm,liso=False),pa=h,m=pa_)
        for t,q,s_,mm in(("BRUNO'S PIZZA",.33,.042,ro),('- - - - - - - - - - - - - -',.28,.024,ne),('100',.155,.185,ne),('PIZZAS',.035,.085,ne),('ENTREGAR EN:',-.045,.030,ne),('PANTEÓN',-.115,.085,ro),('12:00 A.M.',-.195,.050,ne),('CLIENTE: ???',-.265,.036,ne),('- - - - - - - - - - - - - -',-.32,.024,ne)):texto(t,s_,(0,-.007,q),mm,pa=h,ex=.001)
    ticket('ticket')
    # gorro de chef para Beto (encima de la gorra)
    coleccion('gorro');h=A['gorro']=vacio((0,0,.06),B.H);b2=N('fbf8f1',.55);cil(.44,.24,(0,.03,.98),b2,h,b=.03,seg=48)
    for i in range(7):a=i*2*math.pi/7;esfera(.21,(.28*math.cos(a),.03+.28*math.sin(a),1.20),b2,h,(1,1,.85))
    esfera(.31,(0,.03,1.24),b2,h,(1,1,.8));texto('JEFE',.17,(0,-.422,.98),N('c9241c',.5),pa=h,ex=.006)
    # gorra de repartidor para Bruno
    coleccion('gorra5');h=A['gorra5']=vacio((0,0,0),J.H);g=N('c9241c',.38,coat=.2);caja((1.0,.86,.30),(0,.01,.80),g,.14,h,seg=8,top=.93);caja((1.01,.87,.05),(0,.01,.685),N('8f1712',.4),.022,h);caja((.80,.30,.045),(0,-.51,.70),g,.02,h,(.12,0,0),seg=4);esfera(.035,(0,0,.955),g,h)
    cil(.12,.03,(0,-.425,.82),N('fff3dc',.5),h,(math.pi/2,0,0));torno([(0,-.012),(.085,-.012),(.085,.012),(0,.012)],(0,-.445,.815),N('f2b632',.5),h,(math.pi/2,math.pi/2,0),3)
    coleccion('chancla2');h=A['chancla2']=vacio();z=vacio((0,.04,0),h);caja((.17,.33,.045),(0,-.04,-.01),N('0f8a8a',.4),.02,z);caja((.15,.31,.02),(0,-.04,.018),N('35c4b8',.4),.01,z);tubo([(-.08,-.06,.0),(-.05,-.08,.10),(0,-.09,.125),(.05,-.08,.10),(.08,-.06,.0)],.026,N('ffd23f',.4),z);esfera(.035,(0,-.105,.145),N('ff5fa0',.4),z)
    # sudor
    coleccion('sudor');h=A['sudor']=vacio();sw=N('bfeaff',.08,em=.25,coat=1);A['gotas']=[]
    for x,z in((-.40,.70),(.41,.62),(-.44,.42),(.45,.33)):g_=torno([(0,-.045),(.028,-.035),(.036,-.012),(.022,.022),(0,.065)],(x,-.43,z),sw,h,seg=16);A['gotas'].append((g_,z))
    # panteon
    coleccion('panteon');r=random.Random(8);pi_=[N('6d7488',.9,tex='ruido',esc=5,h2='555b70',bump=.4),N('7d8296',.9,tex='ruido',esc=4,h2='5f6478',bump=.4)];ti=N('4a3a34',.95,tex='ruido',esc=4,h2='33413a',bump=.6);pa2=N('3d5a48',.9);nc=N('11101a',.8)
    caja((60,60,.1),(0,10,-.05),N('2f4238',.95,tex='ruido',esc=2,h2='26332f',bump=.4),0);caja((1.3,40,.03),(0,6,.005),N('8a7f78',.9,tex='ruido',esc=3,h2='6d6460',bump=.4),0)
    N_=['CHUY','LOLA','R.I.P.','AQUÍ YACE','NO MOLESTAR','CON EXTRA QUESO','YA VOY','R.I.P.','EN PAZ','R.I.P.','AL RATO','R.I.P.'];k=0;A['tum']=[]
    for f in range(5):
        for x in(-4.3,-2.8,-1.4,1.4,2.8,4.3):
            y=.6+f*2.3+r.uniform(-.25,.25);x_=x+r.uniform(-.15,.15);v=vacio((x_,y,0),None,(r.uniform(-.07,.07),r.uniform(-.09,.09),r.uniform(-.15,.15)));m=pi_[k%2]
            if k%4==2:caja((.20,.16,1.35),(0,0,.67),m,.02,v);caja((.80,.16,.20),(0,0,.95),m,.02,v)
            else:caja((.86,.2,.75),(0,0,.37),m,.02,v);cil(.43,.2,(0,0,.75),m,v,(math.pi/2,0,0),b=.02,seg=40);t=N_[k%len(N_)];texto(t,min(.17,.78/len(t)*1.35),(0,-.105,.72),nc,pa=v,ex=.002)
            caja((1.1,.45,.16),(0,0,.06),m,.03,v);caja((.95,1.3,.12),(0,-.75,.0),ti,.05,v)
            if r.random()<.6:
                for q in range(5):esfera(.05,(r.uniform(-.3,.3),-.32,.17+r.uniform(0,.08)),N(('ff8a1f','ffb02a','ff5fa0')[q%3],.7),v)
            A['tum'].append((x_,y));k+=1
    for x,y in((-5.6,13.),(5.9,9.5)): # arboles secos
        def rama(p,d,l,rr,n):
            q=p+d*l;tubo([tuple(p),tuple(p.lerp(q,.5)+V((r.uniform(-.1,.1),0,r.uniform(-.05,.1)))),tuple(q)],rr,N('241b22',.9),rs=[1,.85,.65])
            if n:
                for _ in range(3 if n>1 else 2):rama(q,(d+V((r.uniform(-.9,.9),r.uniform(-.5,.5),r.uniform(-.1,.6)))).normalized(),l*.66,rr*.62,n-1)
        rama(V((x,y,0)),V((0,0,1)),2.4,.22,4)
    for sx in(-1,1): # entrada y reja del fondo
        caja((.7,.7,4.6),(sx*1.7,16,2.3),pi_[0],.05);esfera(.4,(sx*1.7,16,4.9),pi_[1])
        for i in range(22):cil(.03,2.3,(sx*(2.3+i*.42),16,1.15),nc,seg=8)
        caja((9.5,.06,.08),(sx*6.8,16,2.0),nc,0);caja((9.5,.06,.08),(sx*6.8,16,.5),nc,0)
    dona(1.7,.09,(0,16,4.6),nc,rot=(math.pi/2,0,0));texto('PANTEÓN',.62,(0,15.8,5.1),N('ffcf7a',.5,em=1.4),ex=.05)
    esfera(3.6,(4.5,52,19),N('fff1cf',em=2.4));st=N('ffffff',em=4)
    for i in range(110):a=r.uniform(.3,2.84);q=r.uniform(5,48);esfera(r.uniform(.05,.12),(62*math.cos(a),62*math.sin(a),q),st)
    fo=N('ffb055',em=6)
    for x,y in((-1.05,-.2),(1.05,2.),(-1.05,4.3),(1.05,6.6),(-1.05,9.)):cil(.05,.13,(x,y,.07),N('f6ecd2',.6),seg=12);esfera(.035,(x,y,.18),fo,esc=(1,1,1.7))
    A['pl1']=luz('AREA',(4,16,12),2600,'9fb4ff',2,(0,4,0));A['pl2']=luz('AREA',(-6,-4,6),420,'7f8cff',3,(0,4,1),sombra=False);A['pl3']=luz('POINT',(0,5,.8),70,'ffb066',.5,sombra=False);A['pl4']=luz('POINT',(0,13.5,3.4),200,'7affc0',.6,sombra=False)
    coleccion('ojos5');A['ojos5']=[];oj=N('7dff1e',em=2.6)
    for i,(x,y) in enumerate(A['tum']):
        v=vacio((x+(.0),y+.05,1.26 if i%4!=2 else 1.5));A['ojos5'].append(v)
        for q in(-1,1):esfera(.05,(q*.11,0,0),oj,v,(1.2,.5,1))
    return A
