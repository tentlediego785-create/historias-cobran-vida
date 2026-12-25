from base_video import *
def e(n,t,v):x=S[n];pon(fx,x,t,10**(v/20)/np.abs(x).max())
I,E,pal=C.I,C.E,C.pal
m('fondo' if 'fondo' in S else 'comedia1',0,C.DUR,0,-25)
e('zoom',I(4)-.2,-16);e('golpe',C.PLANOS[3]['t0']+.1,-15);e('sting',E(6)+.02,-17);e('recuerdo',I(8)-.1,-19);e('sting',C.PLANOS[6]['t0']+.1,-16);e('golpe',I(12)-.02,-16);e('golpe',E(13)+1.6,-14)
