# armar_corto.sh nombre : junta un corto y saca una hoja de muestra
N=$1;K=/home/user/mis-videos/motor-guerra;D=/home/user/mis-videos/corto-$N/obra;cd $D;cp $K/{util.js,dibujos.js,lugares2.js,lugares3.js,lugares4.js,base.js,mont.ttf,render.js,unir.sh} .;cp $K/lugares_$N.js lugares5.js;cp $K/esc_$N.js escenas.js
sed -i "s/piedra-chismosa-cap1/corto-$N/g;s/hp.jpg/h$N.jpg/" unir.sh
echo '<meta charset=utf8><style>@font-face{font-family:Mont;src:url(mont.ttf);font-weight:100 900}body{margin:0}</style><canvas id=c width=1080 height=1920></canvas>' > index.html
for f in datos mapa util dibujos lugares2 lugares3 lugares4 lugares5 base escenas;do echo "<script src=$f.js></script>">>index.html;done
python3 $K/prep2.py; node $K/hoja.js /tmp/claude-0/s/836039116076/scratchpad/c$N.jpg
