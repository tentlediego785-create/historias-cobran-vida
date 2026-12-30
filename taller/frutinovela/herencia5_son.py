from base_video import *
def e(n,t,v):x=S[n];pon(fx,x,t,10**(v/20)/np.abs(x).max())
I,E,pal=C.I,C.E,C.pal
m('fondo' if 'fondo' in S else 'comedia1',0,C.DUR,0,-25)
e('golpe',I(0)-.1,-17);e('zoom',I(4)+1.6,-16);e('sting',pal(5,'rabito')-.05,-17);e('jadeo',I(8)-.1,-17);e('sting',pal(8,'cereza')-.05,-15);e('trueno',I(9)-.1,-17);e('golpe',pal(10,'cancel')+.1,-16);e('recuerdo',I(11)-.2,-19);e('zoom',I(13)-.1,-17);e('golpe',E(14)+.12,-15)
