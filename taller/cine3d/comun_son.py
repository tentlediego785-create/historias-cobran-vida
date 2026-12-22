# ambientes: ruido(d,f) mar/viento, motor(d) hélices, bomba, trueno
def ruido(d,f,g=.35):
    t=T(d);x=lp(rg.normal(size=len(t)),f);x/=np.abs(x).max()+1e-9;return x*(1-g+g*np.sin(2*np.pi*.33*t+rg.random()*6))
def motor(d,f=46,sube=0):
    t=T(d);p=2*np.pi*np.cumsum(f*(1+sube*t/d))/SR;x=sum(np.sin(p*k*(1+.004*q)+q)/k**.75 for k in(1,2,3,4,6,8) for q in(0,1,2));x=x*(1+.35*np.sin(p*.5))+2*lp(rg.normal(size=len(t)),500);return x/np.abs(x).max()
def bordes(x,a=.12):
    n=min(len(x)//2,int(a*SR));e=np.ones(len(x));e[:n]=np.linspace(0,1,n);e[-n:]=np.linspace(1,0,n);return x*e
bomba=lp(rg.normal(size=len(T(1.8))),380)*np.exp(-T(1.8)*2.6);bomba=bomba/np.abs(bomba).max()+.8*tono(46,1.8,3.5);bomba/=np.abs(bomba).max()
soplido=soplo(.7);soplido/=np.abs(soplido).max()
_c=dict(CORTES);_k=[c[0] for c in CORTES]+['fin'];_t=[c[1] for c in CORTES]+[D]
def amb(ks,x,g):
    for k in ks:
        i=_k.index(k);d=_t[i+1]-_t[i]+.12;put(fx,bordes(x(d)),_t[i]-.06,g)
golpe2=tono(58,1.1,4)+.5*tono(87,1.1,6)
for i,a in enumerate(_t[1:-1]):
    put(fx,soplido,a-.42,.035)
