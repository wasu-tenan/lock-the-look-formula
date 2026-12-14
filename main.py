"""Lock the Character, Lock the Look.

Writes one reusable AI video formula (<=1000 chars) that keeps the
same named character, Nara, recognisable across scenes, shots,
expressions and poses, with one consistent voice.
"""

import os
from pathlib import Path

FORMULA_LINES = [
    "NARA-7: 7 anchors,6 steps,10 checks lock Nara,142cm lighthouse keeper,",
    "round face,left-cheek mole,black bob+brass pin,mustard coat #E3A008,",
    "teal scarf #0E7C7B,red boots,head:body 1:4.5. ",
    "1)SHEET front/3-4/profile/back,6 expressions,4 poses,grey bg;",
    "3 heroes. ",
    "2)LOCK seed 481516,ref weight .85,char LoRA .70,style .35,CFG 6.5,",
    "denoise .45;coat/scarf/boots/pin never change. ",
    "3)SHOT:[anchors]+[action]+[CU/MS/WS,35mm,move]+[place,time]+",
    "[warm key,soft rim]+[painterly] ",
    "NEG extra fingers,mole flip,new outfit,text. ",
    "4)CONTINUITY last frame=next first frame;match prop hand,eyeline,",
    "bg palette;cut on motion,.3s dissolve. ",
    "5)VOICE one clone,alto 185Hz,150wpm,.4s pauses,-14LUFS;",
    "lines <=12 words/5s,lip offset -40ms,check p/b/m;",
    "sea -28dB,piano 72bpm ducked -6dB,true-peak -1dB,SFX on action frame. ",
    "6)QC upscale 1080x1920,interp 24>30fps,deflicker,fix hands/eyes,",
    "export H.264 16Mbps. ",
    "REJECT mole/part flips,scarf lost,voice shifts. ",
    "FIX drift ref .90;flicker denoise .35;lip lag shift 1 frame;",
    "hands merge regen as CU.",
]

FORMULA = "".join(FORMULA_LINES)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORMULA, encoding="ascii")
    print(f"wrote {len(FORMULA)} chars")


if __name__ == "__main__":
    main()
