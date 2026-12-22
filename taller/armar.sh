# uso: armar.sh N  -> prepara la carpeta del capitulo
N=$1; D=/home/user/mis-videos/piedra-chismosa-cap$N/obra; K=/home/user/mis-videos/motor-piedra; cp $K/{dibujos.js,base.js,mont.ttf} $D/; cp $K/esc$N.js $D/escenas.js; cd $D
cat > index.html <<H
<meta charset=utf8><style>@font-face{font-family:Mont;src:url(mont.ttf);font-weight:100 900}body{margin:0}</style><canvas id=c width=1080 height=1920></canvas><script src=datos.js></script><script src=dibujos.js></script><script src=base.js></script><script src=escenas.js></script>
H
python3 $K/prep2.py && node $K/hoja.js /tmp/claude-0/s/836039116076/scratchpad/pc$N.jpg
