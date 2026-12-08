#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern: a scene-locked animation formula.

Writes the production-ready formula (prompt template, character lock,
sound lock, workflow, tool chain, scene-by-scene application) to
/output/entry.txt. Python standard library only; no network, no clock,
no randomness: two runs write byte-identical text.
"""

import os

FORMULA = (
    "Milo the Orange Cat and the Rain Lantern\n"
    "\n"
    "TEMPLATE (verbatim, fill [ ]): '2D watercolour. Milo: small orange tabby, "
    "cream belly, white chest, green eyes, white tail tip — same every scene. "
    "[ACTION]. Rain: silver drizzle. Lantern: amber paper lantern, 220Hz hum. "
    "Light: blue-grey + lantern key. Palette: teal/amber. "
    "Sound: rain -18dB, music-box piano 72BPM, narrator. "
    "No drift.'\n"
    "\n"
    "LOCKS: Character — same Milo block, seed 42; check vs sheet. "
    "Sound — rain -18dB always; hum from S3; theme S1/S4/S6; one narrator.\n"
    "\n"
    "WORKFLOW: 1 lock sheet, voice, palette. 2 storyboard 6x8s. 3 keyframes "
    "seed 42. 4 animate 24fps, motion 0.3, cut on rain beats. 5 mix -14 LUFS. "
    "6 QC vs locks.\n"
    "\n"
    "SCENES: S1 rainy street, awning, wide. S2 lantern in puddle, close. "
    "S3 lantern lights, low. S4 carries it home, tracking. S5 window glow, "
    "medium. S6 lantern hangs, push-in; hum+piano end.\n"
    "\n"
    "TOOLS: MJ v7/Flux keyframes; Runway/Kling video; ElevenLabs narrator; "
    "Resolve grade, teal-amber LUT; Audacity mix."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
