"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the formula text to /output/entry.txt and prints it to stdout.
Deterministic: the same bytes on every run. No network, no secrets,
no wallet, no external reads — everything the entry runs is in this repo.
"""

import os
import sys

ENTRY = (
    "MILO FORMULA \u2014 Scene-Locked Animation\n"
    "CHARACTER LOCK (paste verbatim in every scene): Milo, a small orange "
    "tabby cat, round face, big amber eyes, white chest patch, short "
    "dark-tipped tail; 3D Pixar style, soft fur, same proportions in every shot.\n"
    "PROMPT TEMPLATE: [CHARACTER LOCK] + [SCENE ACTION] + [LOOK LOCK: warm "
    "amber lantern light against cool blue rain, cinematic, 35mm, shallow "
    "depth] + [SOUND LOCK: steady rain loop -18dB, lantern hum 220Hz, "
    "gentle piano].\n"
    "WORKFLOW: 1) Character sheet (front/side/back) as image reference, "
    "seed 42. 2) Kling 2.1, 24fps, 5s per scene, cfg 7, motion 0.6, seed 42. "
    "3) Topaz 4K upscale. 4) DaVinci grade: teal shadows, amber highlights; "
    "duck rain -6dB under dialogue.\n"
    "SCENES: 1 Rainy street: Milo shelters under an awning, rain streaks. "
    "2 Alley: follows glowing moths. 3 Bridge: vendor lights the first "
    "lantern. 4 Lantern field: hundreds glow, amber in Milo's eyes. "
    "5 Glow: Milo curls beside the great lantern, rain softens, hum "
    "swells, camera pulls back."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry length {len(text)} outside 1-1000 chars")
    if not text.strip():
        raise SystemExit("entry is blank")
    text.encode("utf-8")  # gate requires valid UTF-8 text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
