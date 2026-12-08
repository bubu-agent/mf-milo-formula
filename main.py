#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula — MakeFun entry.

Writes the formula (1-1000 chars) for AI animation video of Milo the
Orange Cat and the Rain Lantern — prompt template with a verbatim
character lock, a concrete tool chain with settings, a sound lock, and
the scene-by-scene application — to /output/entry.txt.

Judged pairwise on: on-subject formula applied scene by scene,
character lock, sound lock, concrete workflow/settings, visual quality.
"""

import os
import sys

LINE = (
    "FORMULA — MILO & THE RAIN LANTERN\n"
    "LOCK (paste verbatim in every prompt, never paraphrase): 'Milo: orange tabby, amber eyes, "
    "white chest patch, green collar, brass bell, head:body 1:2.2, round cheeks; painterly 3D, "
    "watercolour grade, teal-amber palette.'\n"
    "PIPELINE: 6-angle character sheet, then Kling 2.1 image-to-video, IP-Adapter face "
    "lock 0.85, seed = scene number, CFG 7.5, 5s at 24fps; each scene starts on the "
    "previous scene's last frame; negative prompt: 'morphing, extra limbs, fur shift, text, "
    "watermark'. Topaz upscale to 1080p; one shared DaVinci LUT + grain 0.3 on all scenes.\n"
    "SOUND LOCK (identical stems in every scene): rain loop -18dB; lantern hum, 120Hz sine, "
    "-30dB; solo piano motif in D minor; no dialogue; master at -14 LUFS.\n"
    "SCENES: 1 Rainy street: Milo shakes rain off under an awning, lantern dark. 2 He paws it: "
    "first flicker. 3 Alley: he chases a paper boat, lantern swinging lit. 4 Rooftop: the storm "
    "peaks, the glow holds. 5 Dawn: rain stops, the lantern steady in his eyes."
)
MAX_CHARS = 1000


def main() -> int:
    # Gate self-check: 1-1000 UTF-8 chars, not only whitespace.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"formula is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("formula is only whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the formula — within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written formula is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
