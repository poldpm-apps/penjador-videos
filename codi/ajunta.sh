# ajunta el curt i la pantalla final: bash ajunta.sh veus|calor es|en yt|sh sortida.mp4
cd /tmp/s; m=m-$1-$2.mp4; f=fin-$2-$3.mp4; t=$(mktemp -d)
printf "file '%s'\nfile '%s'\n" $PWD/$m $PWD/$f > $t/l
d=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $m)
ffmpeg -y -v error -f concat -safe 0 -i $t/l -i $m -i $f.wav -filter_complex "[1:a]aresample=48000,apad,atrim=0:$d,asetpts=PTS-STARTPTS[a];[2:a]aresample=48000,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]" -map 0:v -map '[o]' -c:v copy -c:a aac -b:a 192k -movflags +faststart $4
