#!/bin/bash
cd /tmp/claude-501/mg || exit 1
rm -rf fcells; mkdir -p fcells
prev=""
n=0
for i in $(seq 1 150); do
  adb exec-out screencap -p > fcur.png
  magick fcur.png -crop 1080x1320+0+300 +repage fcells/tmp.png
  h=$(md5 -q fcells/tmp.png)
  if [ "$h" = "$prev" ]; then echo "end at $i"; rm fcells/tmp.png; break; fi
  prev=$h
  n=$((n+1))
  mv fcells/tmp.png fcells/$(printf %04d $n).png
  adb shell input tap 925 1370
  sleep 0.9
done
echo done $n
