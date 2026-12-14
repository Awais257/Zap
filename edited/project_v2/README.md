# AISH05 skincare reel: v2 (reference style, full 9:16, 4K)

Files for `edited/aish05_skincare_reel_v2_4k.mp4`. The video itself is not in git because of its size.

- `build.py` is the shot plan: titles, captions, hook, end card and sound cues.
- `SqBlocks.tsx` holds the new blocks: RfTitle, RfCaption, RfHook, RfEndCard, full-frame SqClip and the colour grade.
- `render4k.sh` renders at 2x scale, adds the enhanced voice and sound effects, and applies the sharpening.
- Voice enhancement (ffmpeg): highpass 80 Hz, afftdn, -2.5 dB at 300 Hz, +3 dB at 3.5 kHz, +2 dB high shelf, gentle compressor, loudnorm to -14 LUFS.
