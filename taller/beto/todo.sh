# render de todos los cuadros en 3 procesos, por tandas: cada cuadro gasta ~3660 mapas de memoria (tope 65530) y Blender se cae si no se reinicia
O=$1;PY=$2;R=${3:-.}
for k in 0 1 2; do (for v in $(seq 40); do xvfb-run -a $PY hacer.py $O $k 3 16 >> $R/r$k.log 2>&1 && break; done) & done; wait
