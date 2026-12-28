from base_video import *
def e(n,t,v):x=S[n];pon(fx,x,t,10**(v/20)/np.abs(x).max())
I,E,pal=C.I,C.E,C.pal
m('fondo' if 'fondo' in S else 'comedia1',0,C.DUR,0,-25)
e('golpe',C.PLANOS[0]['t0']+.1,-15);e('golpe',pal(0,'que pare')-.1,-17);e('jadeo',C.PLANOS[1]['t0'],-20);e('sting',pal(3,'y a la')-.05,-15);e('zoom',C.PLANOS[2]['t0']+4.05,-17);e('sting',pal(6,'por temp')-.05,-15);e('golpe',pal(8,'eres sill')-.05,-15);e('sting',pal(9,'la que')-.05,-17);e('recuerdo',C.PLANOS[6]['t0'],-20);e('zoom',pal(12,'mañana')-.1,-16);e('trueno',C.PLANOS[7]['t0']+4.96,-15);e('sting',I(13),-15)
