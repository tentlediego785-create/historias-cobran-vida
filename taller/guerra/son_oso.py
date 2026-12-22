# musica alegre propia, en vez de la de la guerra
mus=np.zeros(N);b=60/104
def piz(f,d=.38): t=T(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+k*3))/k for k in(1,2,3))
AC2=[(43,[59,62,67]),(48,[60,64,67]),(45,[57,60,64]),(38,[57,62,66])]
clic=lp(rg.normal(size=int(.05*SR)),6000)*np.exp(-T(.05)*90)
mel=[2,None,1,None,0,1,2,None]
for i in range(int(D/(b*4))+1):
    r,c=AC2[i%4]
    for j in range(8):
        q=(i*4+j*.5)*b
        if j%4==0: put(mus,piz(hz(r),.5),q,.75)
        if j%4==2: put(mus,piz(hz(r+7),.5),q,.6)
        if j%2==1:
            for n_ in c: put(mus,piz(hz(n_)),q,.2)
        if mel[j] is not None: put(mus,piz(hz(c[mel[(j+i)%8] or 0]+12),.3),q,.26)
        put(mus,clic,q,.1 if j%2 else .05)
put(fx,golpe,at('oso')+.55,.28);put(fx,sello,at('soldado',17)+.55,.3)
put(fx,golpe,at('batalla')+.55,.3);put(fx,moneda,at('cabo')+.42,.12)
