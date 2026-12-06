#!/bin/bash
cd /tmp/claude-501/mg || exit 1
rm -rf cells; mkdir -p cells
n=0
shot(){ adb exec-out screencap -p > cur.png; }
# ダイアログが開いていれば上端の y を返す (開いていなければ空)
dlgtop(){
  local g
  g=$(magick cur.png -format '%[fx:int(255*p{20,1500}.r)]' info:)
  if [ "$g" -lt 20 ]; then return; fi
  magick cur.png -crop 1x1200+100+300 +repage -colorspace Gray -depth 8 txt:- | awk -F'[(),]' 'NR>1 && $3+0<12 {print NR-2+300; exit}'
}
shot
t=$(dlgtop)
if [ -n "$t" ]; then adb shell input tap 945 $((t+133)); sleep 0.8; fi
for i in 1 2 3 4 5 6 7 8; do adb shell input swipe 540 1000 540 2000 400; sleep 0.4; done
sleep 1
prev=""
for step in $(seq 1 30); do
  for y in 700 950 1200 1450 1700 1950; do
    for x in 217 378 540 701 862; do
      adb shell input tap $x $y; sleep 0.7; shot
      t=$(dlgtop)
      if [ -n "$t" ]; then
        n=$((n+1))
        magick cur.png -crop 560x620+260+$((t+130)) +repage cells/$(printf %04d $n).png
        adb shell input tap 945 $((t+133)); sleep 0.6
      fi
    done
  done
  shot
  h=$(magick cur.png -crop 1000x1500+40+600 +repage -format '%#' info:)
  if [ "$h" = "$prev" ]; then echo "end step $step"; break; fi
  prev=$h
  adb shell input swipe 540 1900 540 1250 1000; sleep 1.2
done
echo done $n
