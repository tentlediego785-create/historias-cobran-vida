# cielos.py CARPETA [ancho] : cielos panorámicos con nubes por trazado de rayos -> .npy (alto,ancho,3) lineal
import numpy as np,sys,math,time,os
from numba import njit,prange
@njit(inline='always')
def h3(x,y,z):
    n=(x*374761393+y*668265263+z*2147483647)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    return ((n^(n>>16))&0xffffff)/16777215.
@njit(fastmath=True)
def vn(x,y,z):
    i=math.floor(x);j=math.floor(y);k=math.floor(z);x-=i;y-=j;z-=k;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);i=int(i);j=int(j);k=int(k)
    a=h3(i,j,k)*(1-x)+h3(i+1,j,k)*x;b=h3(i,j+1,k)*(1-x)+h3(i+1,j+1,k)*x;c=h3(i,j,k+1)*(1-x)+h3(i+1,j,k+1)*x;d=h3(i,j+1,k+1)*(1-x)+h3(i+1,j+1,k+1)*x
    return (a*(1-y)+b*y)*(1-z)+(c*(1-y)+d*y)*z
@njit(fastmath=True)
def wor(x,y,z):
    i=int(math.floor(x));j=int(math.floor(y));k=int(math.floor(z));m=9.
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):
                p=i+a;q=j+b;r=k+c;dx=p+h3(p,q,r)-x;dy=q+h3(p+91,q,r)-y;dz=r+h3(p,q+57,r)-z;d=dx*dx+dy*dy+dz*dz
                if d<m:m=d
    return math.sqrt(m)
@njit(fastmath=True)
def dens(x,y,z,z0,z1,cov,esc,fino):
    h=(z-z0)/(z1-z0)
    if h<0 or h>1:return 0.
    s=1/esc;b=vn(x*s,y*s,z*s*1.2)*.6+vn(x*s*2.1+7,y*s*2.1,z*s*2.4)*.4
    prof=min(1,h*7)*(1-h)**.55
    d=b*prof**.5-(1-cov)
    if d<=0:return 0.
    if d<.35:
        d-=.17*wor(x*s*4.3,y*s*4.3,z*s*4.3)*(1.2-d)
        if d<=0:return 0.
        if fino:d-=.10*wor(x*s*12,y*s*12,z*s*12)*.9+.05*vn(x*s*34,y*s*34,z*s*34)
    return max(0.,min(1.,d*4.5))
@njit(parallel=True,fastmath=True)
def pinta(W,H,cam,z0,z1,cov,esc,sun,csol,amb1,amb2,zen,hor,suelo,glow,ext,haze):
    o=np.zeros((H,W,3),np.float32)
    for j in prange(H):
        el=(.5-(j+.5)/H)*math.pi
        for i in range(W):
            az=((i+.5)/W-.5)*2*math.pi;dx=math.cos(el)*math.cos(az);dy=-math.cos(el)*math.sin(az);dz=math.sin(el)
            mu=dx*sun[0]+dy*sun[1]+dz*sun[2];u=max(0.,dz)**.45;g=max(0.,mu)
            s0=np.zeros(3)
            for c in range(3):
                s0[c]=hor[c]*(1-u)+zen[c]*u+csol[c]*glow*(.10*g**6+.35*g**60+3*g**1500)
                if dz<0:s0[c]=s0[c]*math.exp(dz*14)+suelo[c]*(1-math.exp(dz*14))
            T=1.;L0=0.;L1=0.;tm=0.;ws=0.
            if abs(dz)>.004:
                ta=(z0-cam)/dz;tb=(z1-cam)/dz
                if ta>tb:ta,tb=tb,ta
                ta=max(0.,ta);tb=min(tb,ta+26*esc,45000.)
                if tb>ta and ta<45000:
                    n=int(min(110,30+(tb-ta)/esc*9));st=(tb-ta)/n;t=ta+st*h3(i,j,5);ph=.55+.9*max(0.,mu)**8
                    for q in range(n):
                        x=dx*t;y=dy*t;z=cam+dz*t;d=dens(x,y,z,z0,z1,cov,esc,t<14000)
                        if d>.002:
                            od=0.;ls=esc*.09
                            for r in range(1,6):
                                a=ls*r*r*.5;od+=dens(x+sun[0]*a,y+sun[1]*a,z+sun[2]*a,z0,z1,cov,esc,False)*ls*r
                            lit=(math.exp(-od*ext*.55)*.75+.25*math.exp(-od*ext*.12))*(1-.55*math.exp(-d*6))*ph
                            a=1-math.exp(-d*ext*st);w=T*a;L0+=w*lit;L1+=w*((z-z0)/(z1-z0));tm+=w*t;ws+=w;T*=1-a
                            if T<.01:break
                        t+=st
            hz=0.
            if ws>0:hz=1-math.exp(-(tm/ws)/haze)
            for c in range(3):
                k=ws and L1/ws or 0.;nub=csol[c]*L0+ws*(amb1[c]*(1-k)+amb2[c]*k)
                o[j,i,c]=s0[c]*T+(nub*(1-hz)+s0[c]*ws*hz)
    return o
V=lambda *a:np.array(a,float)
def sol(az,el):a,e=math.radians(az),math.radians(el);return V(math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e))
# nombre: (altura cámara, z0,z1, cobertura, escala, sol, color sol, ambiente abajo/arriba, cenit, horizonte, suelo, brillo, extinción, neblina)
C={
'nubes':(3300,900,2300,.73,2300,sol(35,28),V(3.2,2.9,2.5),V(.22,.30,.42),V(.55,.68,.88),V(.035,.11,.34),V(.42,.60,.80),V(.10,.20,.28),.8,.006,24000),
'dia':(20,1000,2600,.55,2600,sol(35,38),V(3.0,2.8,2.4),V(.30,.38,.48),V(.6,.7,.85),V(.05,.15,.42),V(.52,.68,.82),V(.05,.12,.17),.8,.005,20000),
'gris':(20,700,2100,.74,2400,sol(20,16),V(1.9,1.6,1.25),V(.12,.15,.19),V(.32,.37,.43),V(.10,.15,.22),V(.50,.53,.54),V(.05,.08,.10),.9,.006,15000),
'tarde':(2600,700,1900,.70,2200,sol(15,5),V(3.6,1.55,.55),V(.16,.12,.22),V(.40,.28,.36),V(.05,.09,.25),V(.95,.48,.26),V(.12,.08,.12),1.2,.006,20000),
'noche':(1500,300,3300,.70,2600,sol(30,40),V(.16,.21,.32),V(.010,.014,.024),V(.03,.04,.065),V(.006,.010,.024),V(.035,.05,.08),V(.006,.01,.016),.5,.005,9000)}
if __name__=='__main__':
    d=sys.argv[1];W=int(sys.argv[2]) if len(sys.argv)>2 else 4096;os.makedirs(d,exist_ok=True);from PIL import Image
    for k in(sys.argv[3].split(',') if len(sys.argv)>3 else C):
        t=time.time();a=pinta(W,W//2,*C[k]);np.save(f'{d}/{k}.npy',a);x=a/(1+a*.55);Image.fromarray((np.clip(x*1.1,0,1)**(1/2.2)*255).astype('uint8')).resize((1024,512)).save(f'{d}/{k}.jpg');print(k,round(time.time()-t,1),flush=True)
