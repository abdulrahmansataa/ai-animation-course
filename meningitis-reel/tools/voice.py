# Make one voice line per scene with edge-tts and save word times for captions.
import asyncio, json, subprocess, sys, edge_tts
VOICE = "en-US-AndrewNeural"
LINES = [
 ("hook",     "Fever. A terrible headache. A stiff neck. It could be meningitis, and every hour counts."),
 ("what",     "Meningitis is inflammation of the meninges, three thin layers that protect your brain and spinal cord."),
 ("layers",   "The tough dura mater on the outside. The web like arachnoid. And the delicate pia mater, hugging the brain. Between them flows cerebrospinal fluid."),
 ("infect",   "When germs get into this fluid, the layers swell and press on the brain."),
 ("cause",    "Viruses cause most cases, and people usually recover. Bacteria are rarer, but far more dangerous. They can kill within twenty four hours."),
 ("risk",     "Anyone can get it. The risk is highest for babies, teenagers and young adults, and people in crowded places like dorms, camps and pilgrimages."),
 ("spread",   "The bacteria spread through coughs, sneezes, kissing, and shared cups or bottles."),
 ("signs",    "Know the signs. Sudden high fever. Severe headache. Stiff neck. Bright light hurts. Confusion, sleepiness or vomiting. And a rash that does not fade when you press a glass on it."),
 ("babies",   "In babies, look for a bulging soft spot on the head, a floppy body, refusing to feed, and a high pitched cry."),
 ("diagnose", "Doctors confirm it with a lumbar puncture. A thin needle takes a little fluid from the lower back, below where the spinal cord ends."),
 ("treat",    "Bacterial meningitis needs antibiotics through a drip, fast. Even with treatment, about one in six people die, and one in five survivors live with hearing loss, seizures or brain damage."),
 ("protect",  "Vaccines protect against the main causes: Hib, pneumococcus and meningococcus. Do not share drinks, cover your coughs, and wash your hands."),
 ("act",      "See the signs? Do not wait. Go to the emergency room now. Fast treatment saves lives."),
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
