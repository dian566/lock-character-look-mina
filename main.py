import os

ENTRY = """LOCK-LOOK Mina,9:round face,amber eyes,black bob+red clip,mustard hoodie,teal shorts,sneakers,3-head,flat cel,thick outline,#F2B705/#0E7C7B.
1 REF:front/side/back+6 expressions+4 poses,neutral light,white bg;pick 1 hero,crop face/outfit/full.Never regen identity:reuse hero as image-ref each shot(.75-.9)+LoRA if supported;fixed seed/scene.
2 SHOT:'[anchors verbatim]+[action/emotion]+[place/props]+[wide/MS/CU,angle,move]+[soft daylight,rim]+[style] 9:16' NEG:'new face/hair/outfit,extra fingers,morphing,blur,text'.
3 CONTINUITY:same wardrobe/prop colors,reuse bg plate,match eyeline/direction,1st frame=prev last,cut on action;change 1 variable/shot.
4 SOUND:1 voice(pitch+2,speed.95);≤14 words/5s;TTS first,animate to waveform,lip-sync visemes,check p/b/m;ambience-24dB,music-18dB ducked,SFX on hits,-14LUFS.
5 QC:reject drift/flicker/warped hands;inpaint,RIFE24→48fps if smooth,upscale2x last;H.264 1080x1920 12Mbps sRGB.
FIX:drift→↑ref,↓motion;lip off→re-time;flicker→lock seed,still camera."""

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000 gate"
assert ENTRY.strip(), "entry must not be only whitespace"
for required in ("REF:", "SHOT:", "CONTINUITY:", "SOUND:", "QC:", "FIX:"):
    assert required in ENTRY, f"missing section {required}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
