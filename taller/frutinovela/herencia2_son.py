def e(n,t,v):x=S[n];pon(fx,x,t,10**(v/20)/np.abs(x).max())
I,E,pal=C.I,C.E,C.pal
m('fondo' if 'fondo' in S else 'comedia1',0,C.DUR,0,-25)
e('golpe',E(0)+.02,-16);e('sting',E(1)-.1,-17);e('zoom',I(7)-.2,-15);e('sting',pal(7,'sin')-.1,-17);e('golpe',pal(10,'me mandó')-.1,-17);e('sting',E(11)-.2,-15)
e('golpe',C.PLANOS[7]['t0']+.3,-15);e('golpe',I(13)-.05,-17);e('sting',pal(14,'de tacos')-.1,-16)
