from base_video import *
def e(n,t,v):x=S[n];pon(fx,x,t,10**(v/20)/np.abs(x).max())
I,E,pal=C.I,C.E,C.pal
m('fondo' if 'fondo' in S else 'comedia1',0,C.DUR,0,-25)
e('sting',pal(0,'que el')-.05,-18);e('pasos',I(1)-.1,-20);e('jadeo',I(3)-.05,-18);e('recuerdo',I(4)-.3,-19);e('amor',I(5)-.1,-22) if 'amor' in S and len(S['amor'])<12*SR else None
e('zoom',I(7)-.1,-17);e('golpe',E(8)+.05,-16);e('zoom',I(9)-.1,-16);e('sting',pal(11,'guaca')-.05,-16);e('portazo',I(12)-.15,-16);e('recuerdo',pal(12,'es una')-.15,-18);e('trueno',I(13)-.15,-16);e('sting',I(14)-.15,-15);e('golpe',E(14)+.15,-15)
