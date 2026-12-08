import os

ENTRY = (
    "MILO LOCK (repeat verbatim every scene): orange tabby, amber eyes, white chest patch, "
    "red collar + brass bell; same proportions, same palette, 16:9, 24fps. "
    "FORMULA per scene: [SHOT wide/medium/close] + [MILO pose/action] + [Rain Lantern warm glow] + "
    "[rain, wet street, reflections] + [camera slow dolly or pan] + [light warm lantern vs cool blue rain] + "
    "[negative: no extra cats, no text, no morphing]. "
    "SOUND (same mix all scenes): rain loop -18dB, lantern hum low sine -24dB constant, soft piano, "
    "no dialogue, one meow per scene max. "
    "CHAIN: Runway Gen-4 image-to-video, seed 7 locked, motion 5 + ElevenLabs ambience + CapCut grade "
    "teal shadows, warm highlights, +10 saturation. "
    "SCENES: 1 wide rainy street, Milo shelters, finds lantern; 2 close lantern lights, rain slows, "
    "glow on wet fur; 3 medium Milo carries lantern home, glow follows, dawn breaks. "
    "CHECK: frame 1 cat = frame last cat, same collar, same bell."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
