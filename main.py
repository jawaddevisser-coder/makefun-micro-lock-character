#!/usr/bin/env python3
"""Write the character-lock formula entry to the grader output path."""

import os
from pathlib import Path

ENTRY = """LOCK THE LOOK (verbatim):
1 REF: front/side/back+6 faces, 1 seed; hero=char-ref w.8-.9+style ref, or LoRA(15-25 imgs, trigger).
2 ANCHOR: 'Milo,8,round face,copper bowl-cut,chipped tooth,teal hoodie #0E7C7B,red sneakers,key necklace,3.5-head,flat 2D,bold lines.' Never paraphrase; palette/outfit/prop change=logged beat only.
3 SHOT: [ANCHOR]+[action+face+pose]+[size,lens,move]+[place,time,light]+[style], 3-5s. NEG: new face/hair/outfit,extra fingers,morph,flicker,3D.
4 CONTINUITY: seed=base+shot#; N+1 from N's last frame(img2vid); wardrobe/props/bg fixed/scene; eyeline/180°; match-cut motion; drift>1 trait=regenerate.
5 SOUND: 1 voice ID,pitch/pace locked,1 session; ≤12 words/5s,.3s pauses; lip-sync post-lock,phoneme mouths,close-ups checked; room tone/place,music -18dB under speech,SFX=visible action.
6 FINISH: denoise→deflicker→pans 24→48fps→2x upscale last; 1080×1920 H.264 CRF16,-14 LUFS.
FIX: drift→ref w↑/closer; outfit swap→anchor 1st; lip slip→re-time line; flicker→motion/CFG↓.
"""


def candidate_paths():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path(__file__).resolve().parent / "entry.txt"


def main():
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY, encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
