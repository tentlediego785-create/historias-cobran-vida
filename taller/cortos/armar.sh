# armar.sh N CARPETA [hoja|video] : N=1 o 2. CARPETA ya tiene la voz (voz.py N CARPETA)
set -e; N=$1; D=$(realpath $2); K=$(cd "$(dirname "$0")"; pwd); cd $D
[ -f datos.js ] || python3 $K/../guerra/prep2.py
cp $K/../guerra/{util.js,dibujos.js} $K/dibujos2.js $K/../mont.ttf .; cp $K/e$N.js escenas.js
# etiqueta «HISTORIA REAL» en lugar del número de capítulo
sed 's/`CAPÍTULO ${CAP}`/CAP/' $K/../guerra/base.js > base.js
{ echo '<meta charset=utf8><style>@font-face{font-family:Mont;src:url(mont.ttf);font-weight:100 900}body{margin:0}</style><canvas id=c width=1080 height=1920></canvas>'; for f in datos util dibujos dibujos2 base escenas;do echo "<script src=$f.js></script>";done; } > index.html
if [ "$3" = video ]; then
 python3 $K/../guerra/audio3.py $K/son$N.py & a=$!; node $K/../guerra/render.js; wait $a
 printf "file parte%s.mp4\n" 0 1 2 3 > l.txt
 ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart corto$N.mp4
else node $K/../guerra/hoja.js hoja.jpg; fi
