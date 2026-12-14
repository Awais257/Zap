# AISH05 skincare reel: edit project (v1)

These are the source files for `edited/aish05_skincare_reel_v1.mp4`. The video itself isn't in git: at 138 MB it is over GitHub's 100 MB limit.

They plug into the Square Explainer Fast Cut kit (`square_fastcut_kit`, from the skill PDF):
- `build.py` is the shot plan. It goes in `work/aish1/` and writes `editPlan.json` and `sfx.json`.
- `SqBlocks.tsx` is the kit's block file. New blocks are added at the end: SqClip, SqHook, SqStepTag, SqSpec, SqBubbles and SqCoupon.
- `repair_frames.py` is the kit script, with a fix for reading the frame rate on Linux.

To rebuild: copy the files into the kit, run `zsh tools/prepare.sh <video> aish1 hi`, then `.venv/bin/python work/aish1/build.py`, then `bash tools/render.sh aish1 <video>`.
