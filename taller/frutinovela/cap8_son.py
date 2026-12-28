from base_video import *
def e(n,t,v):x=S[n];pon(fx,x,t,10**(v/20)/np.abs(x).max())
I,E,pal=C.I,C.E,C.pal
m('fondo' if 'fondo' in S else 'comedia1',0,C.DUR,0,-25)
e('sting',pal(1,'sin grumos')-.05,-16);e('jadeo',C.PLANOS[1]['t0']+.1,-18);e('sting',pal(4,'debajo')-.1,-18);e('zoom',C.PLANOS[2]['t0']+5.67,-17);e('golpe',C.PLANOS[3]['t0']+.95,-15);e('zoom',C.PLANOS[4]['t0']+.5,-15);e('sting',pal(8,'de rasu')-.05,-15);e('trueno',I(9)-.2,-20);e('recuerdo',I(10)-.4,-19);e('sting',pal(12,'de don')-.05,-15);e('golpe',E(13)+.2,-16)
