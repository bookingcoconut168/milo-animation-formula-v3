import os

FORMULA = (
    "MILO FORMULA \u2014 scene-locked, 9:16, 24fps, 6x5s. TEMPLATE per scene: "
    "[CHAR-LOCK]+[S n/6 action]+[camera]+[light]+[sound]. "
    "CHAR-LOCK, paste verbatim: Milo, small orange tabby, amber eyes, white chest, "
    "short tail, round head, tail tip bent left, cel-shaded 3D; seed 42, "
    "--cref milo.png --cw 100. "
    "S1 rainy street, Milo under awning, lantern unlit, wide. "
    "S2 alley, Milo finds lantern, close-up, first flicker. "
    "S3 lantern lights, glow on cobbles, low angle. "
    "S4 Milo carries lantern through rain, tracking. "
    "S5 storm peaks, Milo shields lantern, hum loudest. "
    "S6 dawn, rain stops, glow fades, Milo home, static wide. "
    "SOUND-LOCK: rain -18dB always; hum 220Hz -24dB, rising S3-S5; "
    "piano C-Am-F-G 72bpm; no dialogue; narrator S6 only. "
    "CHAIN: Midjourney v7 > Runway Gen-4 motion 5 > Topaz 1080p > "
    "Resolve teal/amber > Reaper -14 LUFS. "
    "STEPS: 3-view sheet > storyboard > keyframes > video > upscale > mix > QC. "
    "RULE: last frame N = first frame N+1. "
    "LOOK: teal night, amber key, 35mm, slow dolly, no jump cuts."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORMULA)
