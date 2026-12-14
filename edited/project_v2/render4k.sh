set -e
cd /home/user/square_fastcut_kit
CH=/usr/bin/google-chrome; ID=SQ-aish3; LAST=2396
: > out/.aish3_parts.txt
for ((a=0; a<=LAST; a+=600)); do
  b=$(( a+599 < LAST ? a+599 : LAST ))
  for try in 1 2; do
    npx remotion render $ID out/.aish3_$a.mp4 --frames=$a-$b --muted --scale=2 --jpeg-quality=100 --browser-executable="$CH" \
      --gl=angle --codec=h264 --crf=14 --pixel-format=yuv420p --concurrency=4 --timeout=120000 > work/aish3/render_$a.log 2>&1 && break
    [ $try = 2 ] && { echo "render failed at $a"; exit 1; }
  done
  echo "file '.aish3_$a.mp4'" >> out/.aish3_parts.txt; echo "rendered frames $a-$b"
done
ffmpeg -v error -y -f concat -safe 0 -i out/.aish3_parts.txt -c copy out/.aish3_raw.mp4
.venv/bin/python tools/sfx_mix.py aish3 out/.aish3_raw.mp4 work/aish3/voice_enhanced.wav work/aish3/sfx.json out/.aish3_sfx.mp4
# light "4K" sharpening on the final encode, BT.709 tags
ffmpeg -v error -y -i out/.aish3_sfx.mp4 -vf "unsharp=5:5:0.6:5:5:0.0,format=yuv420p" -c:v libx264 -preset slow -crf 16 -profile:v high -level 5.1 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart out/aish3_4k_final.mp4
rm -f out/.aish3_[0-9]*.mp4; rm -rf /tmp/remotion-webpack-bundle-*
echo "DONE"
