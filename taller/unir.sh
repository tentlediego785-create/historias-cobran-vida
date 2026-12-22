set -e
printf "file parte%s.mp4\n" 0 1 2 3 > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart ../piedra-chismosa-cap1.mp4
cd ..; ls -la *.mp4; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of compact piedra-chismosa-cap1.mp4
ffmpeg -hide_banner -i piedra-chismosa-cap1.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:" &
ffmpeg -v error -y -i piedra-chismosa-cap1.mp4 -vf "fps=1/1.6,scale=216:-1,tile=10x5" -frames:v 1 /tmp/claude-0/s/836039116076/scratchpad/hp.jpg & wait
