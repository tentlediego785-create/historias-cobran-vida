# poster.py dibujo.png salida.png : ajusta el poster (hecho con IA, 9:16) para que se vea entero en el recorte 3:4 del perfil de TikTok, con los bordes difuminados
import sys;from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
a=Image.open(sys.argv[1]).convert('RGB');W,H=1080,1920;w=860;h=round(a.height*w/a.width);b=a.resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2))
o=ImageEnhance.Brightness(a.resize((W,H)).filter(ImageFilter.GaussianBlur(46))).enhance(.55);m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rectangle((22,22,w-23,h-23),fill=255);m=m.filter(ImageFilter.GaussianBlur(11))
o.paste(b,((W-w)//2,round(960-.4705*h)),m);o.save(sys.argv[2])
