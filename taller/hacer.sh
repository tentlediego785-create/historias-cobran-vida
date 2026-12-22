N=$1;K=/home/user/mis-videos/motor-piedra;D=/home/user/mis-videos/piedra-chismosa-cap$N
bash $K/armar.sh $N|cut -c1-80; cd $D/obra; cp $K/unir.sh .; sed -i "s/piedra-chismosa-cap1/piedra-chismosa-cap$N/g;s/hp.jpg/hp$N.jpg/" unir.sh
python3 $K/audio2.py & cp $K/render.js . ; node render.js & wait
bash unir.sh 2>&1 | grep -v TARGET
