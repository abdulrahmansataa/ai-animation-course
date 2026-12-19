# Make one voice line per scene with edge-tts and save word times for captions.
import asyncio, json, subprocess, sys, edge_tts
VOICE = "en-US-AndrewNeural"
LINES = [
 ("hook",    "Fever. A terrible headache. A stiff neck. It could be meningitis."),
 ("what",    "Meningitis is swelling of the meninges, the thin layers that wrap your brain and spinal cord."),
 ("cause",   "Viruses cause most cases. Bacteria cause the most dangerous ones, and they can kill within twenty four hours."),
 ("signs",   "Know the signs. Sudden high fever. Severe headache. Stiff neck. Bright light hurts. Confusion or vomiting. A rash that does not fade under a glass."),
 ("spread",  "It spreads through coughs, sneezes, kissing, and shared bottles."),
 ("protect", "Protect yourself. Get vaccinated. Do not share drinks. Wash your hands."),
 ("act",     "See the signs? Do not wait. Go to the emergency room now. Fast treatment saves lives."),
]
async def one(key, text):
    c = edge_tts.Communicate(text, VOICE, rate="+4%", boundary="WordBoundary")
    words, audio = [], bytearray()
    async for ch in c.stream():
        if ch["type"] == "audio": audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            words.append({"w": ch["text"], "s": ch["offset"]/1e7, "e": (ch["offset"]+ch["duration"])/1e7})
    p = f"assets/audio/vo_{key}.mp3"; open(p, "wb").write(audio)
    d = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).decode())
    return {"key": key, "text": text, "dur": d, "words": words}
async def main():
    out = [await one(k, t) for k, t in LINES]
    json.dump(out, open("tools/vo.json","w"), indent=1)
    for o in out: print(o["key"], round(o["dur"],2), len(o["words"]))
asyncio.run(main())
