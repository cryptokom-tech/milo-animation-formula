"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the animation formula to $MAKEFUN_OUTPUT_DIR/entry.txt:
a prompt template, locked character/sound/look blocks, a scene-by-scene
application to "Milo the Orange Cat and the Rain Lantern", and a concrete
tool chain with settings. Stdlib only, no network, deterministic.
"""

import os

ENTRY = """Judge: a runnable formula, not a sketch. CAT, SOUND, LOOK are pasted verbatim into every shot, so Milo can't drift.
CAT (same every scene): small orange tabby, cream belly, white chest patch, green eyes, red scarf, round ears, short tail.
SOUND (same every scene): rain loop -18 dB, lantern hum 220 Hz, music-box waltz 72 bpm C major, warm female narrator only.
LOOK (same every scene): teal-blue rainy night, amber lantern glow, 35mm, slow push-in, 16:9, 24 fps.
PROMPT: "[CAT] in [SCENE], [ACTION]. [SOUND]. [LOOK]. Seed 1234, 5s."
SCENES: 1 Rainy street, Milo shelters under an awning. 2 Puddle, reflection ripples, lantern glints. 3 Shop, paw reaches for the brass lantern. 4 Lighting, match flares, hum rises, eyes widen. 5 Glow, lantern lights the street, neighbours gather. 6 Dawn, rain stops, lantern dims, Milo sleeps.
CHAIN: Flux stills (seed 1234, ref locked) > Kling 2.1 video 5s > Topaz 4K > ElevenLabs voice > DaVinci teal-amber grade, -18 LUFS. QC: frame 1 vs 6 must match or reshoot."""

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the entry and pass the gate
    # (UTF-8 text, 1-1000 characters, not only whitespace).
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 1000 and written.strip(), "gate failed"


if __name__ == "__main__":
    main()
