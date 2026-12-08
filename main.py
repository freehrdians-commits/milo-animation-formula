"""Milo Animation Formula: scene-locked prompt + workflow for
'Milo the Orange Cat and the Rain Lantern'. Writes entry.txt (<=1000 chars)."""
import os

ENTRY = """MILO FORMULA - Scene-Locked Animation
LOCK (repeat verbatim every scene): Milo, small orange tabby, round face, big amber eyes, white chest patch, dark-tipped tail; 3D Pixar-style, soft fur, head:body 1:1.2.
TEMPLATE: [LOCK] + [SCENE] + [ACTION] + [CAMERA] + [LIGHT] + [SOUND]. Negative: no extra cats, no text, no morphing, no colour shift.
SCENES: 1 Rainy night street, neon reflections, Milo under an awning, close-up, rain foley + low strings. 2 Alley chase, lantern glow ahead, tracking shot, footsteps + rain. 3 Lantern found, warm glow on fur, slow push-in, hum rises (432Hz sine, -18dB). 4 Lantern lights street, wide shot, dawn blue to gold, choir swell, rain fades.
CHAIN: storyboard 6 frames > Midjourney ref (seed 77, 16:9) > Runway video (24fps, 5s/scene, motion 4, camera lock) > ElevenLabs narrator; rain loop -20dB; hum -18dB > DaVinci edit (teal-amber LUT, grain 5%).
CHECK: first vs last frame per scene; drift>5%: re-render, same seed."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)

if __name__ == "__main__":
    main()
