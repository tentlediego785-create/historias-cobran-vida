# marioneta.py : anima un dibujo quieto (boca, parpados, cejas, cabeza, lagrimas) deformando la imagen. Coordenadas = pixeles del dibujo a 1x
import cv2,numpy as np,os,math
cv2.setNumThreads(1);AR,AB=110,340  # aire que se inventa arriba y abajo
# ojos: borde de arriba y de abajo; boca: linea entre los labios; cej: centro de cada ceja; cab: elipse de la cabeza; cue: cuello (eje); lab: grosor del labio de abajo; bar: hasta donde se nota la mandibula
R=dict(
fresa=dict(ojos=[([(242,417),(260,397),(285,386),(315,386),(340,397),(350,420)],[(242,422),(260,447),(290,457),(325,456),(345,440),(350,422)]),([(447,432),(455,407),(472,392),(500,386),(530,390),(550,407),(552,420)],[(447,440),(460,451),(490,454),(520,450),(540,440),(552,422)])],boca=[(338,561),(370,562),(400,561),(430,561),(458,561)],cej=[(290,330),(505,328)],cab=(385,415,255,280),cue=(393,690),lab=22,bar=105),
platano=dict(ojos=[([(248,422),(255,411),(275,401),(295,398),(311,400)],[(248,423),(257,442),(275,449),(295,442),(311,425)]),([(374,400),(385,394),(410,391),(435,400),(456,414)],[(374,412),(385,430),(410,439),(435,432),(456,416)])],boca=[(273,501),(290,506),(325,508),(365,504),(400,499),(424,492)],cej=[(275,345),(412,345)],cab=(390,375,180,290),cue=(400,645),lab=12,bar=95),
pina=dict(ojos=[([(242,442),(265,442),(290,444),(320,447),(340,455),(351,465)],[(242,450),(255,472),(280,485),(315,489),(340,482),(351,467)]),([(438,466),(450,455),(470,447),(510,442),(542,445)],[(438,468),(450,482),(480,491),(510,485),(535,467),(542,450)])],boca=[(317,605),(340,590),(365,581),(400,581),(430,582),(455,592),(476,605)],cej=[(295,405),(485,405)],cab=(400,500,265,300),cue=(400,790),lab=24,bar=130),
mango=dict(ojos=[([(225,308),(245,301),(270,297),(295,294)],[(225,311),(232,325),(252,330),(275,325),(290,310),(295,296)]),([(366,294),(380,292),(405,293),(435,297),(461,301)],[(366,297),(380,315),(405,325),(435,321),(455,309),(461,303)])],boca=[(240,431),(255,439),(285,443),(315,445),(350,441),(390,432),(425,421)],cej=[(250,228),(420,220)],cab=(400,390,265,325),cue=(400,705),lab=30,bar=140,arr=0),
coco=dict(ojos=[([(260,344),(280,327),(310,315),(335,315),(350,332),(355,340)],[(260,348),(280,356),(315,360),(340,356),(355,342)]),([(444,340),(450,321),(470,314),(500,321),(520,332),(533,346)],[(444,343),(455,352),(485,361),(515,357),(533,348)])],boca=[(300,481),(330,491),(360,496),(400,499),(440,496),(475,490),(500,481)],cej=[(285,245),(520,245)],pf=.12,arb=.3,cb=12,al=24,cab=(395,385,300,325),cue=(400,710),lab=16,bar=130),
manzana=dict(ojos=[([(192,422),(205,414),(230,410),(255,414),(280,427),(288,437)],[(192,425),(202,442),(225,452),(255,458),(280,454),(288,442)]),([(392,441),(405,425),(430,407),(460,402),(490,407),(515,416)],[(392,445),(410,451),(440,453),(475,450),(500,437),(515,419)])],boca=[(270,563),(290,566),(330,569),(360,566),(390,561),(411,556)],cej=[(262,345),(445,340)],cab=(385,430,290,300),cue=(380,720),lab=22,bar=110),
novia=dict(ojos=[([(229,420),(232,405),(245,396),(265,394),(277,405),(279,420)],[(229,421),(240,430),(260,431),(279,426)]),([(348,417),(352,400),(370,388),(390,388),(410,395),(425,405)],[(348,422),(375,421),(400,420),(417,415),(425,407)])],boca=[(274,510),(295,503),(320,503),(335,505),(350,507)],cej=[(250,350),(375,350)],cab=(380,385,195,215),cue=(392,592),lab=15,bar=70),
boda=dict(ojos=[([(291,507),(310,509),(335,512),(357,520)],[(291,510),(302,526),(325,534),(345,532),(357,522)]),([(410,520),(425,511),(450,506),(476,503)],[(410,522),(425,531),(445,533),(465,525),(476,507)])],boca=[(340,595),(357,586),(380,584),(405,585),(432,592)],cej=[(325,480),(445,480)],cab=(382,530,150,190),cue=(400,700),lab=14,bar=75))
R['velo']=dict(ojos=[([(257,665),(267,652),(287,644),(310,641),(329,650)],[(258,668),(272,687),(295,688),(317,680),(329,660)]),([(395,655),(400,646),(420,644),(450,650),(482,669)],[(396,667),(407,682),(430,690),(460,686),(482,673)])],boca=[(277,822),(290,816),(310,814),(335,819),(370,817),(400,822),(422,830)],cej=[(290,592),(445,595)],cab=(408,760,235,315),cue=(400,1070),lab=28,bar=125,arr=0)  # el Mango con el velo de Fresa
# La herencia de Don Aguacate
R['limon']=dict(ojos=[([(267,499),(280,492),(300,486),(320,486),(334,493),(342,498)],[(268,501),(280,509),(298,511),(318,508),(332,502),(342,499)]),([(415,496),(428,486),(445,482),(462,482),(478,488),(490,494)],[(416,498),(430,502),(448,504),(465,503),(480,499),(490,496)])],boca=[(309,649),(325,638),(345,631),(362,629),(380,631),(400,629),(420,630),(438,635),(452,644)],cej=[(292,447),(464,440)],cab=(393,513,245,250),cue=(395,780),lab=14,bar=80)
R['cereza']=dict(ojos=[([(236,648),(250,638),(270,631),(290,627),(312,631),(328,646),(337,668)],[(237,650),(250,668),(270,677),(295,678),(318,674),(337,669)]),([(428,668),(436,648),(452,631),(475,622),(505,627),(528,637),(541,646)],[(429,669),(450,672),(475,673),(505,670),(528,660),(541,648)])],boca=[(319,789),(335,781),(350,774),(362,772),(378,774),(395,773),(415,777),(441,787)],cej=[(285,575),(475,570)],cab=(409,649,262,240),cue=(410,890),lab=26,bar=85)
R['kiwi']=dict(ojos=[([(221,577),(240,568),(262,561),(285,558),(305,559),(316,562)],[(223,579),(235,592),(255,596),(278,592),(300,582),(316,564)]),([(410,556),(428,551),(450,549),(475,549),(498,553),(515,558)],[(411,558),(425,571),(445,579),(468,581),(492,576),(514,560)])],boca=[(280,740),(300,736),(318,731),(340,730),(360,730),(385,727),(405,727),(425,728),(456,730)],cej=[(262,492),(455,480)],cab=(396,640,243,270),cue=(396,920),lab=26,bar=100)
R['naranja']=dict(ojos=[([(191,588),(203,569),(220,557),(245,552),(265,560),(280,576),(291,602)],[(192,592),(205,609),(225,617),(250,617),(272,614),(291,609)]),([(406,606),(412,582),(425,562),(445,551),(470,551),(495,563),(515,578),(529,589)],[(407,609),(430,613),(455,614),(480,612),(505,605),(529,591)])],boca=[(277,764),(292,760),(308,758),(325,759),(340,758),(360,757),(380,760),(410,764)],cej=[(240,485),(455,482)],cab=(400,580,305,290),cue=(395,880),lab=26,bar=80)
R['aguacate']=dict(ojos=[([(274,527),(285,521),(305,519),(325,519),(345,522),(367,530)],[(275,529),(288,545),(305,551),(325,552),(345,547),(367,532)]),([(420,533),(435,527),(455,524),(480,524),(500,527),(519,533)],[(421,535),(435,549),(455,557),(475,556),(500,549),(519,536)])],boca=[(266,738),(282,725),(300,715),(320,711),(345,711),(370,716),(400,715),(425,718),(450,727),(470,738),(491,751)],cej=[(310,482),(478,483)],cab=(413,640,285,330),cue=(410,950),lab=26,bar=110)
R['licua']=dict(ojos=[([(297,476),(305,464),(318,456),(335,452),(350,456),(360,466),(366,484)],[(298,481),(305,491),(320,497),(340,498),(357,496),(366,486)]),([(436,484),(442,466),(452,456),(468,452),(485,456),(497,464),(505,476)],[(437,492),(450,497),(468,498),(485,496),(498,489),(505,478)])],boca=[(357,577),(368,573),(380,570),(398,570),(415,570),(426,573),(437,577)],cej=[(330,410),(470,408)],cab=(400,478,172,180),cue=(400,665),lab=14,bar=62)  # Fresa en la licuadora
R['doble']=dict(quieto=1,cab=(400,600,300,300))  # la doble boda
R['eco']=dict(quieto=1,cab=(400,700,300,300))  # la ecografia: dibujo sin cara que mover
_I={}
def carga(n,d):
    if n not in _I:
        f=f'{d}/{n}2.png';doble=os.path.exists(f);a=cv2.imread(f if doble else f'{d}/{n}.png')
        if not doble:a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
        h,w=a.shape[:2]
        if h/w<1.6:  # retrato: se prolonga arriba y abajo con el reflejo borroso
            e=cv2.copyMakeBorder(a,AR*2,AB*2,0,0,cv2.BORDER_REFLECT_101);b=cv2.GaussianBlur(e,(0,0),26);y=np.arange(e.shape[0],dtype=np.float32);k=np.maximum(np.clip((AR*2-y)/60,0,1),np.clip((y-(h+AR*2)+20)/50,0,1))[:,None,None]
            a=(e*(1-k)+b*k).astype(np.uint8);ar=AR
        else:ar=0
        _I[n]=(a,ar,w/2,h/2)
    return _I[n]
def ss(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def cur(P,x):
    p=np.array(P,np.float32);return np.interp(x,p[:,0],p[:,1]).astype(np.float32)
_S={}
def lisa(P,x):  # curva del parpado sin picos
    k=tuple(P)
    if k not in _S:
        a,b=P[0][0],P[-1][0];n=(b-a)*2+1;g=np.linspace(a,b,n);y=np.interp(g,[p[0] for p in P],[p[1] for p in P]);s=max(3,n*.055);r=int(s*3);w=np.exp(-(np.arange(-r,r+1)/s)**2/2);w/=w.sum();e=np.concatenate([2*y[0]-y[r:0:-1],y,2*y[-1]-y[-2:-r-2:-1]]);_S[k]=(g,np.convolve(e,w,'valid'))
    g,y=_S[k];return np.interp(x,g,y).astype(np.float32)
def dibuja(n,d,W,H,cam,g):
    """cam=(x,y del dibujo en el centro, escala, giro); g=gestos: ab boca abierta 0-1, an anchura, tri tristeza de la boca, par parpado 0-1, cej (subida), ang (angulo: + triste, - furioso), gir,dx,dy cabeza, mir (mirada), lag (tiempo de lagrimas o None)"""
    im,ar,w,h=carga(n,d);r=R[n];G=lambda k,z=0:g.get(k,z);cx,cy,e,gi=cam
    X,Y=np.meshgrid((np.arange(W,dtype=np.float32)-W/2)/e,(np.arange(H,dtype=np.float32)-H/2)/e);c,s=math.cos(gi),math.sin(gi);x=cx+X*c-Y*s;y=cy+X*s+Y*c
    if r.get('quieto'):return np.clip(cv2.remap(im,(x*2+.5).astype(np.float32),((y+ar)*2+.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101).astype(np.float32),0,255)
    # cabeza: giro alrededor del cuello, con caida suave fuera de ella
    ex,ey,rx,ry=r['cab'];q=np.sqrt(((x-ex)/rx)**2+((y-ey)/ry)**2);p=1-ss((q-.98)/.42);kx,ky=r['cue'];p*=1-ss((y-(ey+ry*.8))/(ry*.45))
    a=G('gir');dx,dy=x-kx,y-ky;c,s=math.cos(a),math.sin(a);x=x+p*(dx*c+dy*s-dx-G('dx'));y=y+p*(-dx*s+dy*c-dy-G('dy'))
    br=G('res');y=y-br*ss((y-ky)/60+.3)*0-br*(1-p)*ss((y-ky+40)/120)
    # cejas
    for i,(bx,by) in enumerate(r['cej']):
        sg=-1 if i==0 else 1;k=rx/265;m=np.exp(-((x-bx)/(75*k))**2-((y-by)/np.where(y>by,r.get('cb',34)*k,34*k))**2);y=y+m*(G('cej')*11*k+sg*-G('ang')*(x-bx)*.32)
    # ojos
    for i,(A,B) in enumerate(r['ojos']):
        x0,x1=A[0][0],A[-1][0];cxo=(x0+x1)/2;ro=(x1-x0)/2;t=lisa(A,x);b=lisa(B,x);an=np.maximum(b-t,0);b0=G('par') if i==0 or 'par2' not in g else g['par2'];al=r.get('al',34)*rx/265;pe=13*rx/265;f=1-ss((np.abs(x-cxo)-ro)/(ro*r.get('pf',.38)))
        yo=(min(v[1] for v in A)+max(v[1] for v in B))/2;ho=max(v[1] for v in B)-yo
        ab_=G('abr')
        if ab_>0:  # ojos como platos
            wd=ab_*2*ho*np.sqrt(np.clip(1-((x-cxo)/(ro*1.04))**2,0,1));l=t-wd;up=t-al-wd*1.3;y=np.where((y>=l)&(y<=b),b-(b-y)*an/np.maximum(an+wd,1e-3),np.where((y>up)&(y<l),up+(y-up)*(t-up)/np.maximum(l-up,1e-3),y))
        if b0>0:
            l=t+(an+7*rx/265)*b0*f;up=t-al;lp=l-pe;k=(y>up)&(y<l);y=np.where(k,np.where(y>lp,y-(l-t),up+(y-up)*(al-pe)/np.maximum(lp-up,1e-3)),y)
        mi=G('mir')*ro*.2
        if mi:k=np.clip(1-((x-cxo)/ro)**2-((y-yo)/ho)**2,0,1)**.7*(y>=t)*(y<=b);x=x-mi*k
    # boca
    P=r['boca'];x0,x1=P[0][0],P[-1][0];mx=(x0+x1)/2;mw=(x1-x0)/2;my=np.mean([v[1] for v in P]);D=r['bar']
    far=np.exp(-((x-mx)/(mw*1.45))**4-((y-my)/np.where(y<my,D*r.get('arb',.6),D*.75))**4)*(1-ss((np.sqrt(((x-ex)/rx)**2+((y-ey)/ry)**2)-.72)/.22));x=mx+(x-mx)*(1+far*(1/max(.74,G('an',1))-1));u=(x-mx)/mw;far=np.exp(-((x-mx)/(mw*1.5))**4-((y-my)/np.where(y<my,D*r.get('arb',.6),D*.75))**4);y=y-far*G('tri')*mw*.42*(np.clip(u,-1.3,1.3)**2-.45)
    ab=G('ab');ly=cur(P,x);L=r['lab'];mask=None
    if ab>.02:
        pr=np.clip(1-u*u,0,1)**.62;ho=ab*mw*G('alto',.8);do=ho*(.8 if r.get('arr')!=0 else 1)*pr;du=(ho*.2 if r.get('arr')!=0 else 0)*pr;v=y-ly
        inn=np.minimum(v+du,do-v);mask=np.clip(inn*e*.8+.5,0,1)*(pr>0)
        T=(v+du)/np.maximum(do+du,1e-3)
        abajo=np.where(v<do+L,v-do,L+(v-do-L)*(D-L)/np.maximum(D-L-do,1));abajo=np.where(v<D,abajo,v);U=26*rx/265;arri=np.where(v>-du-U,v+du,np.where(v>-U*3.5-du,-(U*3.5)+(v+U*3.5)*(2.5*U)/np.maximum(2.5*U-du,1),v))
        y=ly+np.where(v>0,np.where(v>=do,abajo,.5),np.where(v<=-du,arri,-.5))
    o=cv2.remap(im,(x*2+.5).astype(np.float32),((y+ar)*2+.5).astype(np.float32),cv2.INTER_CUBIC if e<1.9 else cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)
    if mask is not None and mask.any():
        ys,xs=np.where(mask>0);a0,a1,b0,b1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;sl=np.s_[a0:a1,b0:b1];m=mask[sl][...,None];uu=u[sl];tt=T[sl];al=(do+du)[sl];top=tt*al;ho2=max(ho,1)
        col=np.zeros(m.shape[:2]+(3,),np.float32)+np.array([20,10,62],np.float32);col*=(1-.45*ss(1-abs(tt-.5)*2))[...,None]
        # lengua
        lt=np.exp(-(uu/.62)**4);le=ss((tt-(.66+.1*uu*uu))/.10)*lt*min(1,ab*2.2);sh=(.62+.5*ss((tt-.6)/.4)-.25*np.exp(-(uu/.05)**2))[...,None];col=col*(1-le[...,None])+np.array([92,70,205],np.float32)*sh*le[...,None]
        # dientes de arriba
        th=min(mw*.2,ho2*.42);de=ss((th*(1-.25*uu*uu)-top)*e/1.6+.5)*(np.abs(uu)<.9);t2=.80+.2*ss(1-np.abs(uu))-.35*np.exp(-(top/(th*.3))**2);jun=1-.13*np.exp(-((((uu*4.0+.5)%1)-.5)/.07)**2)
        col=col*(1-de[...,None])+np.array([196,214,222],np.float32)*(t2*jun)[...,None]*de[...,None]
        bo=ss(inn[sl]/ (mw*.09));col*=(.45+.55*bo)[...,None];o[sl]=o[sl]*(1-m)+col*m
        # brillo de luz del dibujo
    if G('lag',None) is not None:
        for i,(A,B) in enumerate(r['ojos']):
            for j in range(3):
                ph=(G('lag')*.55+j/3+i*.17)%1;xx=B[len(B)//2][0]+(-14 if i==0 else 14)*(rx/265)*(1+ .5*math.sin(j*2.1+i));y0=max(v[1] for v in B)-3;ly2=y0+ph**1.4*(rx/265)*150
                k=rx/265*(5.6+1.6*math.sin(j*3+i))*min(1,ph*7)*min(1,(1-ph)*7)
                if k<.6:continue
                # gota en la cara ya movida: se busca por las coordenadas del dibujo
                gx=(x-xx)/k;gy=(y-ly2)/k;gy2=np.where(gy<0,gy*.55,gy);q2=gx*gx*(1+np.clip(-gy,0,3)*.7)+gy2*gy2
                if mask is not None:q2=q2+mask*9
                ys,xs=np.where(q2<1.4)
                if not len(ys):continue
                sl=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1];qq=q2[sl];m=np.clip((1.05-qq)*4,0,1)[...,None];bs=o[sl];lz=np.clip(gy[sl]*.5+.5,0,1)[...,None];col=bs*(.72+.55*lz)+np.array([70,62,52],np.float32)*(.45+.6*lz);col+=(255*np.exp(-((gx[sl]+.32)/.22)**2-((gy[sl]+.3)/.3)**2))[...,None]*.9
                o[sl]=bs*(1-m)+np.clip(col,0,255)*m
    return np.clip(o,0,255)
if __name__=='__main__':
    import sys
    d,sal=sys.argv[1:3];Z=[]
    for n in (sys.argv[3:] or [k for k in R if 'ojos' in R[k]]):
        ex,ey,rx,ry=R[n]['cab'];f=[]
        for g in (dict(),dict(ab=.45),dict(ab=1,an=.95,cej=1),dict(ab=.5,an=.62),dict(par=1),dict(tri=1,ang=-.6,cej=.6,lag=.9,par=.15),dict(ang=.4,cej=1.8,abr=.4,ab=.8,tri=.6)):
            f.append(dibuja(n,d,420,480,(ex,ey+ry*.05,190/rx*1.0,0),g))
        Z.append(np.hstack(f))
    cv2.imwrite(sal,np.vstack(Z))
