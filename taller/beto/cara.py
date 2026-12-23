# dibuja las caras (cejas, ojos, boca) como textura transparente
import skia,os
def C(h,a=255): return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),a)
def P(c,w=None,a=255,blur=0):
    p=skia.Paint(AntiAlias=True,Color=C(c,a))
    if w: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
EST={'beto':dict(pelo='1c1210',iris='6b3d1e',labio='9c4a3a',rubor='e0563a'),
     'jefe':dict(pelo='2a1a12',iris='3b2a1c',labio='a34a3c',rubor='e2452e'),
     'pizza':dict(pelo='3a1a08',iris='3a1a08',labio='7a1d12',rubor='e0563a'),
     'lola':dict(pelo='8a5a9c',iris='7a3f8c',labio='d12f5f',rubor='ff5a9a'),
     'mama':dict(pelo='1c1210',iris='5a3018',labio='c2264a',rubor='ff5a5a'),
     'chuy':dict(pelo='dfeaf5',iris='3f7fb0',labio='5f86b0',rubor='7fb7ff')}
def gato(br=0,bh=0,ab=1.,gx=0,gy=0,boca='x',lag=0,N=1024):
    "don Michi: ojos verdes de gato, hocico blanco y rayas"
    s=skia.Surface(N,N);c=s.getCanvas();c.clear(0)
    for k,(x,l) in enumerate(((512,190),(430,140),(594,140))):
        p=skia.Path();p.moveTo(x-24,0);p.lineTo(x+24,0);p.lineTo(x+(512-x)*.12,l);p.close();c.drawPath(p,P('a8480f'))
    for sx in(-1,1):
        for k in(0,1,2):
            y=560+k*85;p=skia.Path();p.moveTo(512+sx*512,y-20);p.lineTo(512+sx*512,y+20);p.lineTo(512+sx*(395+k*12),y+6);p.close();c.drawPath(p,P('a8480f'))
    for sx in(-1,1):c.drawOval(skia.Rect.MakeXYWH(512+sx*105-150,600,300,260),P('fff4e2'))
    c.drawOval(skia.Rect.MakeXYWH(382,760,260,170),P('fff4e2'))
    for sx in(-1,1):
        X=512+sx*205;Y=430;W=112;H=104*max(ab,.02)
        if ab<.12:
            p=skia.Path();p.moveTo(X-W,Y+4);p.quadTo(X,Y+50,X+W,Y+4);c.drawPath(p,P('2a1208',19))
        else:
            o=skia.Path();o.moveTo(X-sx*W*.95,Y+26);o.cubicTo(X-sx*W*.6,Y-H*1.05,X+sx*W*.5,Y-H*1.35,X+sx*W,Y-16);o.cubicTo(X+sx*W*.7,Y+H*.95,X-sx*W*.5,Y+H*1.05,X-sx*W*.95,Y+26);o.close()
            c.save();c.clipPath(o,True);c.drawPath(o,P('d9f25a'));ix=X+gx*40;iy=Y-2+gy*28;c.drawCircle(ix,iy,88,P('8fd12e'));c.drawCircle(ix,iy,88,P('4d8a12',9))
            w=30 if ab<1.15 else 52;c.drawOval(skia.Rect.MakeXYWH(ix-w,iy-74,2*w,148),P('0c0706'));c.drawCircle(ix-24,iy-30,17,P('ffffff'));c.drawCircle(ix+20,iy+26,8,P('ffffff',a=190))
            c.drawRect(skia.Rect.MakeXYWH(X-W,Y-H*1.25,2*W,H*.4),P('000000',a=70,blur=14));c.restore();c.drawPath(o,P('2a1208',15))
        by=Y-150-bh*44-(ab-1)*20;ii=X-sx*85;oo=X+sx*95;p=skia.Path();p.moveTo(ii,by+br*44);p.quadTo(X+sx*15,by-34,oo,by-br*22+10);c.drawPath(p,P('7a300a',26))
    Mx,My=512,735
    def w_(k=1.):
        p=skia.Path();p.moveTo(Mx,My-45);p.lineTo(Mx,My);c.drawPath(p,P('5a2413',12))
        for sx in(-1,1):p=skia.Path();p.moveTo(Mx,My);p.cubicTo(Mx+sx*22,My+48*k,Mx+sx*88,My+48*k,Mx+sx*112,My-22*k);c.drawPath(p,P('5a2413',14))
    def ab_(w,h):
        p=skia.Path();p.moveTo(Mx-w,My+8);p.quadTo(Mx,My+34,Mx+w,My+8);p.cubicTo(Mx+w*.8,My+h*1.35,Mx-w*.8,My+h*1.35,Mx-w,My+8);p.close();c.save();c.clipPath(p,True);c.drawPath(p,P('4a0f14'));c.drawOval(skia.Rect.MakeXYWH(Mx-w*.6,My+h*.55,w*1.2,h*.8),P('ee7f86'))
        for sx in(-1,1):q=skia.Path();q.moveTo(Mx+sx*w*.72,My+4);q.lineTo(Mx+sx*w*.38,My+10);q.lineTo(Mx+sx*w*.52,My+20+h*.45);q.close();c.drawPath(q,P('ffffff'))
        c.restore();c.drawPath(p,P('5a2413',11));w_()
    {'x':lambda:w_(.7),'m':lambda:w_(.5),'sonrie':lambda:w_(1.6),'triste':lambda:w_(-.7),'chueca':lambda:w_(.25),'A':lambda:ab_(82,110),'E':lambda:ab_(88,62),'O':lambda:ab_(52,88),'c':lambda:ab_(66,38),'S':lambda:ab_(100,150),'feliz':lambda:ab_(100,100)}[boca]()
    for sx in(-1,1):
        for k in(0,1,2):c.drawCircle(512+sx*(95+k*38),672+((k+1)%2)*22,7,P('c98a5a'))
    return s.makeImageSnapshot()
def cara(q,br=0,bh=0,ab=1.,gx=0,gy=0,boca='x',lag=0,N=1024):
    """br: enojo(+)/tristeza(-)  bh: cejas arriba  ab: ojos abiertos  g: mirada"""
    if q=='michi':return gato(br,bh,ab,gx,gy,boca,lag,N)
    e=EST[q];s=skia.Surface(N,N);c=s.getCanvas();c.clear(0)
    for sx in(-1,1):
        X=512+sx*205;Y=430
        c.drawOval(skia.Rect.MakeXYWH(X-75+sx*55,Y+130,150,70),P(e['rubor'],a=80,blur=26))
        h=max(ab,.02);W=98;H=86*h
        if ab<.12:
            p=skia.Path();p.moveTo(X-W,Y+8);p.quadTo(X,Y+46,X+W,Y+8);c.drawPath(p,P('140c0a',17))
        else:
            o=skia.Path();o.moveTo(X-W,Y+6);o.cubicTo(X-W*.7,Y-H*1.25,X+W*.7,Y-H*1.25,X+W,Y+6);o.cubicTo(X+W*.6,Y+H*.95,X-W*.6,Y+H*.95,X-W,Y+6);o.close()
            c.save();c.clipPath(o,True);c.drawPath(o,P('f7f4ee'))
            r=52 if ab<1.2 else 40;ix=X+gx*42;iy=Y-2+gy*30
            c.drawCircle(ix,iy,r,P(e['iris']));c.drawCircle(ix,iy,r-3,P('120a08',7));c.drawCircle(ix,iy,r*.55,P('0c0706'))
            c.drawCircle(ix-17,iy-19,13,P('ffffff'));c.drawCircle(ix+16,iy+15,6,P('ffffff',a=190))
            c.drawRect(skia.Rect.MakeXYWH(X-W,Y-H*1.1,2*W,H*.35),P('000000',a=70,blur=14));c.restore()
            p=skia.Path();p.moveTo(X-W,Y+6);p.cubicTo(X-W*.7,Y-H*1.25,X+W*.7,Y-H*1.25,X+W,Y+6);c.drawPath(p,P('140c0a',17))
            p=skia.Path();p.moveTo(X-W*.6,Y+H*.62+10);p.quadTo(X,Y+H*.8+14,X+W*.6,Y+H*.62+10);c.drawPath(p,P('5a2c1c',5,a=120))
        if q in('lola','mama'): # pestanas y lunar
            for k in(0,1,2):
                x0=X+sx*(W-6-k*30);y0=Y+2-H*(.0,.42,.66)[k]*.95;c.drawLine(x0,y0,x0+sx*(34-k*8),y0-30-k*5,P('140c0a',13))
            if sx>0 and q=='lola':c.drawCircle(512+150,700,11,P('4a1f33'))
        if lag:
            p=skia.Path();x0=X+sx*20;p.moveTo(x0,Y+70);p.cubicTo(x0-14,Y+150,x0+16,Y+200,x0,Y+270+lag*60);c.drawPath(p,P('9fe3ff',26,a=210));c.drawCircle(x0,Y+280+lag*60,20,P('c9f1ff',a=235))
        # cejas gruesas
        by=Y-138-bh*46-(ab-1)*20;ii=X-sx*92;oo=X+sx*100
        p=skia.Path();yi=by+br*42;yo=by-br*22+14
        p.moveTo(ii,yi-19);p.quadTo(X+sx*20,by-44,oo,yo);p.quadTo(X+sx*20,by-2,ii,yi+19);p.close()
        c.drawPath(p,P(e['pelo']));c.drawPath(p,P(e['pelo'],10))
    p=skia.Path();p.moveTo(478,590);p.quadTo(512,620,546,590);c.drawPath(p,P('5a2a1a',9,a=150))
    if q=='beto': # bigotito, candado y barba corta
        for sx in(-1,1):
            p=skia.Path();p.moveTo(512+sx*6,668);p.cubicTo(512+sx*50,640,512+sx*110,662,512+sx*138,712);p.cubicTo(512+sx*90,694,512+sx*50,688,512+sx*6,690);p.close();c.drawPath(p,P(e['pelo']))
        dy={'A':70,'S':130,'O':50,'E':34}.get(boca,0)
        p=skia.Path();p.moveTo(462,842+dy);p.quadTo(512,824+dy,562,842+dy);p.quadTo(552,915+dy*.6,512,922+dy*.6);p.quadTo(472,915+dy*.6,462,842+dy);p.close();c.drawPath(p,P(e['pelo']))
    Mx,My=512,762
    def abierta(w,h,len_=True,di=True):
        p=skia.Path();p.moveTo(Mx-w,My-h*.35);p.cubicTo(Mx-w*.5,My-h*.75,Mx+w*.5,My-h*.75,Mx+w,My-h*.35);p.cubicTo(Mx+w*.95,My+h*1.05,Mx-w*.95,My+h*1.05,Mx-w,My-h*.35);p.close()
        c.save();c.clipPath(p,True);c.drawPath(p,P('3a0d10'))
        if len_:c.drawOval(skia.Rect.MakeXYWH(Mx-w*.6,My+h*.3,w*1.2,h*.8),P('d8555a'))
        if di:c.drawRoundRect(skia.Rect.MakeXYWH(Mx-w*.8,My-h*.8,w*1.6,h*.42+14),12,12,P('fbf8f0'))
        c.restore();c.drawPath(p,P(e['labio'],15))
    def linea(k,w=88,dx=0):
        p=skia.Path();p.moveTo(Mx-w,My-k*22+dx);p.quadTo(Mx,My+k*30,Mx+w,My-k*22-dx);c.drawPath(p,P(e['labio'],20));c.drawPath(p,P('4a1712',8))
    {'x':lambda:linea(.15,70),'sonrie':lambda:linea(1.3,115),'triste':lambda:linea(-1.2,90),'chueca':lambda:linea(.3,95,16),
     'A':lambda:abierta(86,74),'E':lambda:abierta(104,44),'O':lambda:abierta(52,58,di=False),'m':lambda:linea(0,62),'c':lambda:abierta(74,26,False),
     'S':lambda:abierta(125,140),'feliz':lambda:abierta(125,78)}[boca]()
    return s.makeImageSnapshot()
if __name__=='__main__':
    import sys
    s=skia.Surface(1500,1000);k=s.getCanvas();k.clear(C('b0754f'))
    for i,(q,a) in enumerate([('beto',{}),('beto',dict(br=.6,ab=.7,gx=.8,boca='chueca')),('beto',dict(br=-1,bh=1,ab=1.35,boca='S')),('jefe',dict(br=1.2,ab=.75,boca='A')),('chuy',dict(br=-1,ab=.8,boca='triste',lag=1)),('beto',dict(ab=0,boca='E'))]):
        k.drawImageRect(cara(q,**a),skia.Rect.MakeXYWH(i%3*500,i//3*500,500,500),skia.SamplingOptions(skia.FilterMode.kLinear))
    s.makeImageSnapshot().save(sys.argv[1])
