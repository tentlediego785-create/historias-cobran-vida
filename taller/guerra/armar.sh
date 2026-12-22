# armar.sh N : junta el capitulo y saca una hoja de muestra
N=$1;K=/home/user/mis-videos/motor-guerra;D=/home/user/mis-videos/segunda-guerra-cap$N/obra;cd $D;cp $K/{util.js,dibujos.js,lugares2.js,lugares3.js,lugares4.js,mapas3.js,base.js,mont.ttf,render.js,unir.sh} .;cp $K/esc$N.js escenas.js
sed -i "s/piedra-chismosa-cap1/segunda-guerra-cap$N/g;s/hp.jpg/hg$N.jpg/" unir.sh
echo '<meta charset=utf8><style>@font-face{font-family:Mont;src:url(mont.ttf);font-weight:100 900}body{margin:0}</style><canvas id=c width=1080 height=1920></canvas>' > index.html
for f in datos mapa util dibujos lugares2 mapas3 lugares3 lugares4 base escenas;do echo "<script src=$f.js></script>">>index.html;done
python3 $K/prep2.py; node $K/hoja.js /tmp/claude-0/s/836039116076/scratchpad/g$N.jpg
