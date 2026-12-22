# ola que abre la proa: espuma baja y suave pegada por fuera del casco
from lib3d import *
import lib3d as B
def ola_proa(T,f,d,xp,ancho,L,alto,col=(.62,.69,.74),n=64,entrada=.55,v=14):
    """f(t): sitio del barco; d: hacia dónde va; xp: proa; ancho: media manga; L: largo de la ola"""
    d=V(d).normalized();lado=V((-d.y,d.x,0))
    for i in range(n):
        a=(i+random.random())/n;s=1 if i%2 else -1;h=random.uniform(.35,1)**1.3;g=random.uniform(.7,1.2)
        def fn(t,a=a,s=s,h=h,g=g):
            k=(a+t*v/L)%1;y=ancho*min(1,k/entrada)**.8+alto*(.22+.55*k*g);z=alto*(.05+h*1.15*math.sin(pi*min(1,k*1.15)**.6)*(1-k*.45));p=f(t);return V((p.x,p.y,0))+d*(xp-k*L)+lado*(s*y)+V((0,0,max(.1,z))),alto*(.28+.75*k)*g,.42*min(1,k*14)*(1-k)**.9
        B.puff(T,fn,'espuma',col)
