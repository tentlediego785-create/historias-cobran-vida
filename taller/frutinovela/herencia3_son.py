from base_video import *
def e(n,t,v):x=S[n];pon(fx,x,t,10**(v/20)/np.abs(x).max())
I,E,pal=C.I,C.E,C.pal
m('fondo' if 'fondo' in S else 'comedia1',0,C.DUR,0,-25)
e('sting',pal(0,'en la taq')-.1,-17);e('golpe',C.PLANOS[2]['t0']+.35,-16);e('sting',pal(5,'su salsa')-.05,-16);e('zoom',C.PLANOS[4]['t0'],-16);e('golpe',C.PLANOS[5]['t0'],-16);e('sting',pal(9,'es fruta')-.05,-15);e('recuerdo',I(11)-.2,-19);e('trueno',C.PLANOS[7]['t0']+4.8,-18);e('sting',pal(13,'a llorar')-.1,-15)
