set -e
enc(){ # $1 bitrate $2 out
  ffmpeg -nostdin -v error -y -i task2_master.mp4 -c:v libx264 -preset slow -b:v $1 -pass 1 -passlogfile pl_$2 -an -f mp4 /dev/null
  ffmpeg -nostdin -v error -y -i task2_master.mp4 -c:v libx264 -preset slow -b:v $1 -maxrate $3 -bufsize $3 -pass 2 -passlogfile pl_$2 -c:a copy -movflags +faststart $2
  echo "done $2 $(stat -c %s $2)"
}
enc 22000k task2_kualiti_asal.mp4 30000k
enc 9500k task2_70mb.mp4 14000k
