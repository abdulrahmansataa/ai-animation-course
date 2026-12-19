"""Writes story.json for 'Shadows Leave At Sunset'. One S(...) line per shot, in order, with the word index it starts on.
usage: python projects/shadows/make_story.py   (run from the studio folder)
Helpers (scenes, camera recipes, crowds, sound rules) are adapted from the skill's long-story example; the story is new."""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(W[i]["t"] * 30)
shots = []

# ---------------------------------------------------------------- looks
BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.36, "cloudScale": 1.3, "cloudSeed": 5}
DAY = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.004},
       "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95}, "key": {"color": "#fff0d8", "intensity": 3.2, "from": [0.55, 0.62, 0.6], "shadow": True}},
       "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.92}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}
DUSK = {"sky": {"top": "#7f5f96", "horizon": "#f0a888", "gradientHeight": 0.55, "haze": "#eab0a8", "hazeHeight": 0.06, "cloudLight": "#f6c8c0", "cloudDark": "#8f6488", "cloudCover": 0.5, "cloudScale": 1.2, "cloudSeed": 4},
        "lights": {"hemi": {"sky": "#c79ab4", "ground": "#4a2a30", "intensity": 1.0}, "key": {"color": "#ffc4a4", "intensity": 2.4, "from": [0.4, 0.45, 0.8], "shadow": True}}}
DAWN = {"sky": {"top": "#6f7fb6", "horizon": "#ffc08a", "gradientHeight": 0.5, "haze": "#f4c8a8", "hazeHeight": 0.07, "cloudLight": "#ffd8c0", "cloudDark": "#8a7a9a", "cloudCover": 0.45, "cloudScale": 1.2, "cloudSeed": 9},
        "lights": {"hemi": {"sky": "#d8c0c8", "ground": "#5a4a48", "intensity": 1.1}, "key": {"color": "#ffd8b0", "intensity": 2.6, "from": [0.45, 0.4, 0.8], "shadow": True}}}
NIGHT_POST = {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.36, "radius": 0.8, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0.01, 0.01, 0.03], "gain": [1.0, 0.98, 0.95], "gamma": 1, "vignette": 0}}
NIGHT_L = {"post": NIGHT_POST, "lights": {"hemi": {"sky": "#8a7a90", "ground": "#3a2a28", "intensity": 1.6}, "key": {"color": "#ffd8c0", "intensity": 2.8, "from": [0.35, 0.6, 0.8], "shadow": True}}}
STORM_POST = {**NIGHT_POST, "exposure": 0.95, "bloom": {"strength": 0.3, "radius": 0.8, "threshold": 0.9}, "grade": {**NIGHT_POST["grade"], "saturation": 0.85, "gain": [0.92, 0.97, 1.08]}}
STORM = {"post": STORM_POST, "fog": {"color": "#2e2a3a", "density": 0.012},
         "lights": {"hemi": {"sky": "#7a80a0", "ground": "#2a2630", "intensity": 1.7}, "key": {"color": "#d8e0ff", "intensity": 2.6, "from": [0.35, 0.65, 0.8], "shadow": True}}}
LATE = {"lights": {"hemi": {"sky": "#e8cdb8", "ground": "#8a6a58", "intensity": 0.85}, "key": {"color": "#ffe2c0", "intensity": 2.5, "from": [0.5, 0.42, 0.7], "shadow": True}},
        "sky": {**BLUE_SKY, "top": "#5a7ec8", "horizon": "#f2c8a0", "haze": "#f0d8c0"}, "fog": {"color": "#e8d2bc", "density": 0.004},
        "post": {"toneMapping": "none", "exposure": 0.85, "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 0.95}, "ao": {"radius": 1.2, "intensity": 1.0}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.04, 0.99, 0.93], "gamma": 1, "vignette": 0}}}
ROOM_NIGHT = {"lights": {"hemi": {"sky": "#8a8aa8", "ground": "#3a3040", "intensity": 1.3}, "key": {"color": "#ffd8a8", "intensity": 1.9, "from": [0.3, 0.55, 0.8], "shadow": True}}, "post": NIGHT_POST}
SIGN_AWAY = {"sign": {"x": -9.55, "y": -80, "z": -18, "w": 4, "h": 7, "panel": "#786a92", "trim": "#847690", "glyph": "#8f8068", "yaw": 0}}
TOWN_NEAR = {"houses": {"z": -70, "count": 16, "lit": 0.6, "height": [8, 14]}}
SCENES = {
    "dusk":    dict(set="fireStreet", setParams={"houses": {"lit": 0.4}}, look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [0, 0, -8], "extent": 44}),
    "night":   dict(set="fireStreet", setParams={"houses": {"lit": 0.85}}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -8], "extent": 44}),
    "storm":   dict(set="fireStreet", setParams={"houses": {"lit": 0}, "flames": False}, look="NIGHT_EMBER", lookOverrides=STORM, shadow={"focus": [0, 0, -8], "extent": 44}),
    "dawnSt":  dict(set="fireStreet", setParams={"houses": {"lit": 0.2}, "flames": False}, look="DUSK_MAGENTA", lookOverrides=DAWN, shadow={"focus": [0, 0, -8], "extent": 44}),
    "late":    dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=LATE, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plaza":   dict(set="tabletPlaza", setParams=SIGN_AWAY, look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -4], "extent": 30}),
    "plazaS":  dict(set="tabletPlaza", setParams=SIGN_AWAY, look="NIGHT_EMBER", lookOverrides=STORM, shadow={"focus": [0, 0, -4], "extent": 30}),
    "room":    dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_NIGHT, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "fieldDay": dict(set="nightField", setParams=TOWN_NEAR, look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -10], "extent": 60}),
    "field":   dict(set="nightField", setParams=TOWN_NEAR, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -10], "extent": 60}),
    "fieldS":  dict(set="nightField", setParams={"houses": {"z": -70, "count": 16, "lit": 0, "height": [8, 14]}, "ground": {"dark": "#5a4a3c", "light": "#7a6a56"}}, look="NIGHT_EMBER", lookOverrides=STORM, shadow={"focus": [0, 0, -10], "extent": 60}),
    "fieldDawn": dict(set="nightField", setParams={"houses": {"z": -70, "count": 16, "lit": 0.1, "height": [8, 14]}}, look="DUSK_MAGENTA", lookOverrides=DAWN, shadow={"focus": [0, 0, -10], "extent": 60}),
    "yardS":   dict(set="fireCourtyard", setParams={"torches": False}, look="NIGHT_EMBER", lookOverrides=STORM, shadow={"focus": [0, 0, -8], "extent": 50}),
}

# ---------------------------------------------------------------- helpers
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": ch, "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if clips: a["clips"] = [({"clip": c, "word": w} if isinstance(w, int) and w >= 0 else {"clip": c, "at": -w - 1000}) for c, w in clips]
    a.update(kw); return a
TALKERS = {"neutralTalk", "bigHappy", "smug", "angryTalk", "dotSmile", "worried", "deadpan", "happyArcs", "angryFrown", "nervous", "laugh", "eyesClosedTalk"}
PAIR = {"neutralTalk": "eyesClosedTalk", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs",
        "dotSmile": "happyArcs", "happyArcs": "dotSmile", "angryFrown": "angryTalk", "angryTalk": "angryFrown", "hollowShock": "blank", "scream": "hollowShock", "grittedAngry": "angryTalk", "disgust": "deadpan"}
HELD = lambda clip: (clip, -990)
WALK = ("walk", -1000); RUN = ("runLeaning", -1000)

def cam(target, frm, push=0.2, whip=None, out=None, shake=None, fov=47, rise=0, pan=None, to=None, roll=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.08) if near else push * 1.3) for i in range(3)]; p1[1] += rise
    if not to: p1[0] += 0.9 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    t1 = pan if pan else t
    keys += ([{"u": 0.9, "pos": p1, "target": t1, "ease": "linear"}, {"u": 1.07, "pos": p1, "target": [t1[0] + out, t1[1], t1[2]], "ease": "easeInQuart"}] if out
             else [{"u": 1, "pos": p1, "target": t1, "ease": "linear"}])
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    if roll is not None: c["roll"] = roll
    return c
def med(x, z, side=3.0, dist=11.5, h=4.4, ty=3.9, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.7, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=7, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def track(target, frm, delta, push=0.0, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] + (t1[i] - frm[i] - delta[i]) * push for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake: c["shake"] = shake
    return c
IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=50: [{"f0": f, "f1": f + n, "ampDeg": [0.04, 0.5], "mode": "alt", "bursts": 2}]
DREAD = lambda f=0, n=25: [{"f0": f, "f1": f + n, "ampDeg": [0.25, 0.35], "mode": "random"}]
CUE = [0]
def at(cue): CUE[0] = cue; return cue
lf = lambda w: fr(w) - fr(CUE[0])          # local frame of word w inside the current shot

SMOKE = "#2e2624"
RAIN = lambda c=(0, 13, -4), n=2600: {"type": "rain", "count": n, "box": [44, 30, 34], "centre": list(c)}
STEAM = lambda pos, n=14, size=7, color="#e6e2de", op=0.35: {"type": "steam", "pos": list(pos), "count": n, "spread": 8, "rise": 9, "size": size, "color": color, "opacity": op}
def props(*items, **kw): return {"type": "props", "items": [dict(i) for i in items], **kw}
def crowd(area, n, pal="water", facing=0, cheer=0.0, seed=1, **kw): return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, **kw}
def TOWN(seed=1, mood="calm", walk=0.4, z0=-70, z1=-14):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True)
    return [crowd([-8, z0, 12, z1], 30, "water", 0, 0, seed, **w), crowd([-8, z0, 12, z1], 24, "fire", 0, 0, seed + 7, **w), crowd([-8, z0 - 70, 14, z0 - 4], 24, "water", 0, 0, seed + 3, **w)]
def SHADOWS(area, n=40, seed=1, mood="calm", walk=0.0, facing=0, **kw): return crowd(area, n, "shadow", facing, kw.pop("cheer", 0.0), seed, mood=mood, walk=walk, **kw)
GONE_SHADOWS = lambda seed=2: [SHADOWS([-8, -80, 12, -20], 40, seed, "happyArcs" and "calm", 0.9, 180, walkDir=180)]   # shadows strolling away from town

# Grandma's glass jar with a candle: glass, lid, candle and a small flame (glow on the candle only)
def JAR(x, z, y=0.0):
    return [dict(shape="cyl", pos=[x, y + 0.45, z], size=[0.36, 0.9], color="#a8d4d8", glow=0.35), dict(shape="cyl", pos=[x, y + 0.94, z], size=[0.3, 0.1], color="#8a6a40"),
            dict(shape="cyl", pos=[x, y + 0.35, z], size=[0.14, 0.5], color="#f4ecd8", glow=0.6), dict(shape="cyl", pos=[x, y + 0.66, z], size=[0.06, 0.14], color="#ffcf60", glow=2.2)]
def JARFX(x, z, y=0.0, follow=None):
    fx = [props(*JAR(x, z, y)), {"type": "flame", "pos": [x, y + 0.7, z], "size": 0.32, "light": 4}]
    if follow is not None:
        for f in fx: f["follow"] = follow
    return fx
# the hero's shadow stretched along the ground from the jar toward town (-Z): a body strip, shoulders and a head
def LONG_SHADOW(x, z, length, width=1.9):
    zc = z - length / 2
    return props(dict(shape="box", pos=[x, 0.035, zc], size=[width, 0.04, length], color="#07070b"),
                 dict(shape="box", pos=[x, 0.04, z - length + 0.6], size=[width * 2.1, 0.04, length * 0.1 + 0.6], color="#07070b"),
                 dict(shape="box", pos=[x, 0.045, z - length - length * 0.06], size=[width * 1.1, 0.04, length * 0.09 + 0.8], color="#07070b"))
ARC = lambda x: -46 + 0.012 * x * x          # the ring's near edge, curving round the town at z -70
def FOOTPRINTS(*_, n=220, seed=3):
    it = []
    for k in range(n):
        x = -45 + 90 * k / n + math.sin(k * 7.1 + seed) * 0.3
        for row in (-1.2, 0, 1.2):
            it.append(dict(shape="box", pos=[x, 0.03, ARC(x) + row + math.sin(k * 3.3 + row) * 0.4], size=[1.3, 0.05, 2.1], color="#d8c49a", rotY=math.degrees(math.atan(0.024 * x))))
    return it
def RING(*_, n=40, seed=1, mood="calm"):
    """shadows standing shoulder to shoulder along the ring round the town, facing out into the dark field"""
    return [SHADOWS([x0, ARC((x0 + x0 + 15) / 2) - 1.5, x0 + 15, ARC((x0 + x0 + 15) / 2) + 1.5], n, seed + k, mood, facing=math.degrees(math.atan(-0.024 * (x0 + 7.5))))
            for k, x0 in enumerate(range(-45, 45, 15))]
BOWLING = [dict(shape="cyl", pos=[x, 0.55, -14 - 0.6 * abs(x)], size=[0.22, 1.1, 0.3], color="#efe9e2") for x in (-0.9, -0.3, 0.3, 0.9, -0.6, 0, 0.6)] + \
          [dict(shape="box", pos=[0, 0.02, -8], size=[2.6, 0.03, 14], color="#c8a070"), dict(shape="cyl", pos=[-0.8, 0.45, -5.2], size=[0.45, 0.9], color="#1a1b26")]
BELL = [dict(shape="box", pos=[0, 9.5, -12], size=[0.5, 0.5, 9], color="#5a4030"), dict(shape="cyl", pos=[0, 8.3, -12], size=[0.5, 1.6, 1.2], color="#c8a040"),
        dict(shape="box", pos=[-4, 4.8, -12], size=[0.6, 9.6, 0.6], color="#5a4030"), dict(shape="box", pos=[4, 4.8, -12], size=[0.6, 9.6, 0.6], color="#5a4030"),
        dict(shape="cyl", pos=[0, 4.2, -12], size=[0.04, 7.2], color="#d8c8a0")]
WINDOW_JARS = [p for z in (-2, -14, -26, -38, -50) for p in JAR(-15.6, z, 3.2)] + [dict(shape="box", pos=[-15.6, 3.15, z], size=[1.4, 0.12, 1.0], color="#6a4a30") for z in (-2, -14, -26, -38, -50)]

# set dressing (from the example): stalls, barrels and banners for the street; a bed, shelf and rug for the room
def stall(x, z, col, rot=0):
    return [dict(shape="box", pos=[x, 1.3, z], size=[4.2, 2.6, 2.2], color="#7a5a3c", rotY=rot), dict(shape="box", pos=[x, 2.75, z], size=[4.4, 0.3, 2.4], color="#c9a878", rotY=rot),
            dict(shape="box", pos=[x - 2, 3.6, z - 1], size=[0.25, 7.2, 0.25], color="#5a4030"), dict(shape="box", pos=[x + 2, 3.6, z - 1], size=[0.25, 7.2, 0.25], color="#5a4030"),
            dict(shape="box", pos=[x, 7.3, z - 0.2], size=[5.2, 0.35, 3.4], color=col, rotX=14, rotY=rot)]
def barrel(x, z): return [dict(shape="cyl", pos=[x, 0.9, z], size=[0.75, 1.8, 0.65], color="#6a4a30"), dict(shape="cyl", pos=[x, 1.5, z], size=[0.78, 0.14], color="#2a2420")]
def banner(x, z, col): return [dict(shape="cyl", pos=[x, 5, z], size=[0.14, 10], color="#4a3a30"), dict(shape="box", pos=[x + 0.9, 8.2, z], size=[1.7, 3.2, 0.08], color=col)]
STREET_DRESS = stall(-6.6, -24, "#c8382c", 8) + stall(7.5, -32, "#2f8f83", -10) + stall(-6.2, -52, "#e8b83a", 5) + barrel(-8.4, -3) + barrel(-7.2, -3.6) + barrel(9, -15) + \
               banner(-8.8, -12, "#c8382c") + banner(-8.8, -40, "#2f8f83") + banner(11, -24, "#e8b83a")
PLAZA_DRESS = stall(-10.5, -16, "#c8382c", 20) + stall(11, -18, "#2f8f83", -20) + barrel(-6.5, -22) + barrel(-5.2, -23) + barrel(8, -24) + banner(-13.5, -24, "#e8b83a") + banner(13.5, -24, "#c8382c")
ROOM_DRESS = [dict(shape="box", pos=[3.5, 0.9, -8.5], size=[6, 1.0, 3.2], color="#6a4a8a"), dict(shape="box", pos=[3.5, 1.5, -8.5], size=[5.8, 0.3, 3.0], color="#e8e0d0"),
              dict(shape="box", pos=[1.2, 1.9, -8.5], size=[1.4, 0.5, 2.4], color="#f2f0ee"), dict(shape="box", pos=[3.5, 1.2, -10.4], size=[6.2, 2.4, 0.4], color="#5a3a26"),
              dict(shape="box", pos=[-1.2, 1.0, -9.4], size=[1.8, 2.0, 1.6], color="#8a5a3a"), dict(shape="box", pos=[-10.5, 3.2, -10], size=[5, 6.4, 1.4], color="#8a5a3a"),
              dict(shape="box", pos=[-2, 0.03, -4], size=[11, 0.06, 7], color="#2f5a7a"), dict(shape="box", pos=[-2, 0.045, -4], size=[9.6, 0.06, 5.6], color="#c8a46a"),
              dict(shape="box", pos=[-14.6, 8, -2.4], size=[0.25, 4.6, 1.3], color="#c0443a"), dict(shape="box", pos=[-14.6, 8, -8.6], size=[0.25, 4.6, 1.3], color="#c0443a"),
              dict(shape="box", pos=[8.5, 4.6, -10.6], size=[4.2, 0.2, 0.9], color="#6a4a30"), dict(shape="cyl", pos=[7.4, 5.1, -10.6], size=[0.4, 0.8], color="#4a7a9a")]
DRESS = {"dusk": STREET_DRESS, "night": STREET_DRESS, "storm": STREET_DRESS, "dawnSt": STREET_DRESS, "late": STREET_DRESS, "plaza": PLAZA_DRESS, "plazaS": PLAZA_DRESS, "room": ROOM_DRESS}

WHOOSHES = ["whoosh_quick", "whoosh_air", "whoosh_short"]; POPS = ["pop_soft", "pop_b", "pop_c", "pop_soft_in"]
def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sound=None, sfx=(), **over):
    dress = over.pop("dress", True)
    vfx = list(vfx) + ([props(*DRESS[scene])] if scene in DRESS and dress else [])
    for i, a in enumerate(actors):
        if a.get("talk") is False: del a["talk"]
        elif "talk" not in a and i == 0 and a["faces"][0]["v"] in TALKERS and a["character"] == "me": a["talk"] = True   # the narrator mouths the words
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    if vfx: s["vfx"] = vfx
    if crowds: s["crowds"] = list(crowds)
    if sound: s["sound"] = sound
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(s.get(k), dict): s[k] = {**s[k], **v}
        else: s[k] = v
    # sounds that follow from the picture, plus the edit's punctuation from the user's pack
    c0 = camera["keys"][0]; cp, ct = c0["pos"], camera["keys"][min(1, len(camera["keys"]) - 1)]["target"]
    dx, dz = ct[0] - cp[0], ct[2] - cp[2]; dl = math.hypot(dx, dz) or 1
    for v in list(vfx):
        if v["type"] == "rain":
            if cp[1] > 18: vfx.remove(v); continue
            depth = 22; off = 5 + depth / 2
            v.update(box=[30, 18, depth], centre=[cp[0] + dx / dl * off, ct[1] + 5, cp[2] + dz / dl * off], count=2400, length=1.7, width=0.022, opacity=0.5)
    s["vfx"] = vfx
    snd, layers = list(sfx), {}
    if scene in ("storm", "fieldS", "plazaS", "yardS") or any(v["type"] == "rain" for v in vfx): layers["rain_heavy" if scene != "room" else "rain_light"] = -2
    if scene in ("night",) and not s.get("setParams", {}).get("flames") is False: layers["fire"] = -8
    if any(v["type"] == "flame" and v.get("size", 1) >= 1 for v in vfx): layers["fire"] = -4
    if camera["keys"][0].get("f") == -1: snd.append({"type": WHOOSHES[len(shots) % 3], "at": 0})
    snd += [{"type": k, "at": 0, "dur": "shot", "gain": g} for k, g in layers.items()]
    snd = [x for x in snd if os.path.exists(os.path.join(HERE, "..", "..", "sfx", x["type"] + ".wav"))]
    if snd: s["sfx"] = snd
    shots.append(s)
pop = lambda w, k=0: {"type": POPS[k % 4], "at": lf(w)}

# ================================================================ A. the law (0-59)
S("sunset", at(0), "dusk", [A("dad", 2, -8, 10, "happyArcs"), A("mom", -2.5, -10, -10, "dotSmile")], wide(0, -12, side=8, dist=30, h=9, whip=-9, push=0.22),
  crowds=TOWN(1, walk=0.3) + GONE_SHADOWS(), sound="whoosh")
S("leaves", at(3), "dusk", [A("dad", 0, -4, 0, "blank", faces=[(5, "happyArcs")], look=[0, 0.02]), A("adultShadow", 0.6, -6, None, "bigHappy", clips=[WALK], to=[3, -16], talk=False)],
  cam([1, 3.6, -8], [4.5, 3.4, 4.5], push=0.15), crowds=GONE_SHADOWS(3), sfx=[pop(5)])
S("nightlife", at(8), "night", [A("adultShadow", -1.5, -8, 20, "laugh", clips=[("cheerLoop", 0)]), A("ivoShadow", 2.5, -10, -20, "bigHappy", clips=[("armsUp", 2)])],
  med(0.5, -9, whip=9, push=0.22, dist=13), crowds=[SHADOWS([-8, -70, 12, -14], 60, 4, "cheer", 0.5, 0, bothWays=True, walkDir=0)])
S("bowling", at(16), "night", [A("adultShadow", -0.8, -2.5, 180, "smug", clips=[("castForward", lf(19) - 6)], talk=False)],
  cam([0, 2.2, -8], [3.2, 4.2, 4], push=0.18), vfx=[props(*BOWLING)], crowds=[SHADOWS([-8, -60, 12, -20], 30, 5, "cheer", 0.3)], sfx=[{"type": "click", "at": lf(19) + 8}])
S("dancing", at(20), "night", [A("adultShadow", 0, -6, 0, "laugh", clips=[("cheerLoop", 0)]), A("meShadow", -3.4, -7, 30, "bigHappy", clips=[("cheerLoop", 4)], talk=False)],
  med(-1, -6.5, push=0.22, dist=12), crowds=[SHADOWS([-10, -24, 10, -10], 28, 6, "cheer", 0, cheer=0.9)])
S("stars", at(24), "field", [A("adultShadow", 0, -4, 180, "happyArcs", clips=[("pointUp", lf(31))], look=[0, -0.05])],
  cam([0, 6.5, -20], [2.6, 2.2, 7.5], push=0.12, rise=1.0), dress=False)
S("onerule", at(33), "plaza", [A("grandma", 0, 0, 0, "angryTalk", clips=[("handUpQuick", 36)], talk=[33, 37])], close(0, 0, push=0.08, whip=-8))
S("sunrise", at(38), "fieldDawn", [A("adultShadow", -1.5, -26, None, "worried", clips=[WALK], to=[-1.5, -12], talk=False)],
  cam([0, 4.2, -16], [4, 1.8, 6], push=0.18), crowds=[SHADOWS([-14, -60, 14, -24], 70, 7, "worried", 0.9, 0, walkDir=0)])
S("forever", at(45), "fieldDawn", [A("adultShadow", 0, -6, 10, "hollowShock", faces=[(49, "scream")])], close(0, -6, h=4.0, ty=5.0, push=0.08, shake=DREAD(lf(47))), sound="hit")
S("window", at(50), "night", [A("grandma", -12.5, -10, 90, "dotSmile", clips=[("presentPlate", 54)])], cam([-14, 4, -10], [-4, 5.0, -1], push=0.2), setParams={"bowls": None},
  vfx=JARFX(-14.4, -9.4, 3.0), crowds=[crowd([-6, -70, 10, -24], 14, "fire", 0, 0, 9, walk=0.5, bothWays=True)])
S("lights", at(55), "night", [], wide(0, -30, side=10, dist=24, h=12, ty=6, push=0.2), vfx=[props(*WINDOW_JARS)], crowds=[SHADOWS([-6, -90, 12, -30], 50, 8, "calm", 0.8, 180, walkDir=180)])

# ================================================================ B. the weird part (60-85)
S("weird", at(60), "plaza", [A("me", 0, 0, 10, "smug", clips=[("shrugOut", 61)])], med(0, 0, whip=9, push=0.22), sound="whoosh")
S("prints", at(65), "fieldDay", [A("dad", 3, -38, -30, "worried", look=[0, 0.05]), A("mom", 6, -40, -40, "blank", look=[0, 0.05])],
  cam([0, 0.3, -44], [-3, 3.0, -30], push=0.2), vfx=[props(*FOOTPRINTS())], crowds=[crowd([-14, -62, 14, -54], 10, "water", 0, 0, 10, mood="worried")])
S("ring", at(75), "fieldDay", [], cam([0, 0, -48], [6, 30, 12], push=0.12), vfx=[props(*FOOTPRINTS())],
  crowds=[crowd([-30, -10, 30, 4], 30, "water", 0, 0, 11, mood="worried"), crowd([-30, -10, 30, 4], 20, "fire", 0, 0, 12, mood="worried")], sound="hit")
S("nobody", at(83), "fieldDay", [A("grandma", -3, -6, 20, "worried", look=[0.03, 0.02]), A("dad", 0.5, -7, 0, "blank"), A("mom", 3.6, -6, -20, "worried", faces=[(85, "nervous")])],
  med(0.3, -6.5, side=0.5, dist=12.5, push=0.2), vfx=[props(*FOOTPRINTS())])

# ================================================================ C. the narrator (86-167)
S("andme", at(86), "dusk", [A("me", 0, -6, 10, "deadpan", faces=[(88, "neutralTalk")])], close(0, -6, whip=-9, push=0.08), crowds=GONE_SHADOWS(12), sound="whoosh")
S("never", at(88), "dusk", [A("me", 0, -6, 10, "neutralTalk"), A("meShadow", 1.3, -8, 10, "worried", look=[-0.04, 0], talk=False)],
  med(0.5, -7, push=0.22), crowds=GONE_SHADOWS(13))
S("scared", at(92), "dusk", [A("meShadow", 0, -6, 10, "nervous", faces=[(96, "hollowShock")], look=[0.04, -0.02])], close(0, -6, push=0.08, shake=DREAD(lf(96), 18)))
S("hides", at(97), "dusk", [A("me", 0, -5, 0, "deadpan", look=[0.04, 0.03]), A("meShadow", 0.4, -6.6, 0, "nervous", look=[0.04, 0], talk=False)],
  cam([0, 2.6, -5.5], [4.5, 2.2, 3.5], push=0.2), crowds=GONE_SHADOWS(14))
S("shoes", at(104), "dusk", [A("me", 0, -5, 20, "deadpan"), A("meShadow", 0.6, -6.4, 20, "worried", clips=[("reachForward", -995)], talk=False)],
  cam([0.3, 0.9, -5.6], [2.8, 1.2, 0.2], push=0.18))
S("nightlight", at(110), "room", [A("me", -4, -3, 10, "deadpan", faces=[(116, "blank")]), A("meShadow", -2.6, -4.4, 10, "dotSmile", talk=False)],
  cam([-3.6, 3.8, -3.5], [5, 4.6, 6], push=0.2), vfx=JARFX(-1.2, -9.4, 2.0), sound="hit")
S("jar", at(117), "room", [A("grandma", 0.5, -10.6, 0, "dotSmile", faces=[(124, "happyArcs")])], cam([-0.6, 3.6, -9.6], [1.4, 4.4, -1.8], push=0.12), vfx=JARFX(-1.2, -9.4, 2.0))
S("neverout", at(125), "room", [A("me", -3, -6, 30, "happyArcs", look=[0.04, 0.02]), A("meShadow", -4.3, -7.2, 30, "dotSmile", look=[0.04, 0.02], talk=False)],
  close(-3.2, -6, side=2.2, push=0.08), vfx=JARFX(-1.2, -9.4, 2.0))
S("ivo", at(130), "plaza", [A("ivo", 0, 0, -10, "smug"), A("ivoShadow", 2.8, -1.2, -20, "bigHappy", clips=[("armsUp", 133)])], med(1.2, -0.5, whip=8, push=0.22),
  crowds=[crowd([-12, -16, 12, -7], 22, "water", 0, 0.4, 15, mood="cheer")], sound="whoosh")
S("backflips", at(137), "plaza", [A("ivoShadow", 0, -1, 0, "laugh", clips=[("cheerLoop", 0)])], cam([0, 3.4, -1], [1.5, 1.4, 8], push=0.2, roll=-8),
  crowds=[crowd([-12, -14, 12, -6], 24, "water", 0, 0.7, 16, mood="cheer")], sfx=[pop(139), pop(140, 1)])
S("velcro", at(141), "plaza", [A("ivo", -2.5, -1, 35, "laugh", clips=[("pointUp", 142)]), A("me", 3, -2, -30, "deadpan", talk=False)],
  med(0.3, -1.5, side=0.6, dist=13, push=0.22), crowds=[crowd([-12, -16, 12, -8], 18, "water", 0, 0.5, 17, mood="cheer")])
S("everyone", at(145), "plaza", [A("me", 0, 0, 10, "deadpan", faces=[(149, "blank")])], cam([0, 4.0, 0], [-2, 4.4, 9], push=0.2),
  crowds=[crowd([-12, -14, 12, -4], 34, "water", 10, 0.8, 18, mood="cheer"), crowd([-12, -14, 12, -4], 20, "fire", 10, 0.6, 19, mood="cheer")], sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}])
S("knows", at(150), "plaza", [A("ivo", 0, 0, -10, "smug", faces=[(155, "laugh")], clips=[("handUpQuick", 154)])], close(0, 0, push=0.08, whip=-7))
S("grandma", at(156), "room", [A("grandma", -4, -4, 15, "dotSmile")], med(-4, -4, side=2.5, dist=11, push=0.22, whip=8), vfx=JARFX(-1.2, -9.4, 2.0), sound="whoosh")
S("smallest", at(161), "room", [A("grandma", -2.4, -8.6, 30, "eyesClosedTalk", faces=[(164, "dotSmile")])], cam([-1.8, 3.2, -9.2], [1.2, 3.8, -2.2], push=0.12), vfx=JARFX(-1.2, -9.4, 2.0))

# ================================================================ D. the storm (168-243)
S("storm", at(168), "storm", [A("me", 0, -4, 10, "worried", look=[0, -0.05])], wide(0, -10, side=6, dist=26, h=8, push=0.22, shake=RUMBLE(lf(171), 40)), vfx=[RAIN()],
  crowds=TOWN(20, "worried", 0.7), sound="hit", sfx=[{"type": "riser_fear", "at": 0, "lead": 7.15}, {"type": "thunder", "at": lf(171), "gain": 3}])
S("threedays", at(172), "plazaS", [A("dad", -2, -1, 20, "worried", look=[0, -0.05]), A("mom", 2, -1.5, -20, "blank", look=[0, -0.05])], med(0, -1, side=1, dist=12.5, push=0.2), vfx=[RAIN((0, 13, 0))])
S("beforedawn", at(177), "night", [], wide(-4, -20, side=12, dist=22, h=9, ty=6, push=0.2), vfx=[RAIN(), props(*WINDOW_JARS[:0])], crowds=[crowd([-6, -70, 10, -24], 10, "fire", 0, 0, 21, mood="worried")])
S("blewout", at(183), "storm", [], wide(-4, -20, side=12, dist=22, h=9, ty=6, push=0.2, shake=IMPACT(0)), vfx=[RAIN(), STEAM((-7.6, 3, -4), 10, 5, SMOKE, 0.5), STEAM((-7.6, 3, -20), 10, 5, SMOKE, 0.5)], sound="hit")
S("everywindow", at(187), "storm", [], cam([-16, 6, -34], [2, 5, -4], push=0.25), vfx=[RAIN()], crowds=[crowd([-6, -60, 8, -20], 12, "water", 0, 0, 23, mood="worried")])
S("everylamp", at(189), "yardS", [A("ivoDad", 2, -4, -20, "worried", look=[-0.04, -0.03])], med(1, -5, side=-3, push=0.22), vfx=[RAIN((0, 13, -2))])
S("firebowl", at(191), "storm", [], cam([-7.6, 2.4, -4], [-3, 3.6, 3.5], push=0.25), vfx=[RAIN(), STEAM((-7.6, 2.6, -4), 14, 4, SMOKE, 0.6)], sfx=[{"type": "hiss", "at": 4, "gain": -3}])
S("onehour", at(194), "fieldS", [A("me", -3.2, 2, 160, "worried", look=[0, -0.03])], cam([0, 6, -40], [2.5, 4.2, 12], push=0.15), vfx=[RAIN((0, 13, 4))],
  sfx=[{"type": "clock_tick", "at": 0, "dur": "shot", "gain": -4}])
S("mayor", at(202), "storm", [A("mayor", -5.5, -6, 260, "angryTalk", clips=[("castForward", 204)])], cam([-6.8, 3.6, -5.5], [-1.5, 4.4, 5], push=0.2, whip=8),
  vfx=[RAIN(), {"type": "flame", "pos": [-7.6, 2.4, -4], "size": 1.4, "light": 6}], sound="whoosh")
S("putout", at(209), "storm", [A("mayor", -5.5, -6, 260, "hollowShock", look=[-0.05, 0])], cam([-7.2, 3.2, -5], [-2.2, 4.2, 4.5], push=0.2), vfx=[RAIN(), STEAM((-7.6, 2.6, -4), 16, 4, "#e6e2de", 0.5)])
S("hiss", at(215), "storm", [], cam([-7.6, 2.6, -4], [-5.4, 3.4, -0.5], push=0.1), vfx=[RAIN(), STEAM((-7.6, 2.6, -4), 18, 3.5, "#e6e2de", 0.6)], sfx=[{"type": "hiss", "at": 0, "gain": 2}])
S("tower", at(216), "yardS", [A("ivoDad", 0, -11, 0, "grittedAngry", clips=[("armsUp", 222)])], cam([0, 6, -12], [3, 2.2, 1], push=0.18, whip=-8),
  vfx=[RAIN((0, 13, -6)), props(*BELL)], sound="whoosh", sfx=[{"type": "bell_pop", "at": lf(224), "gain": 3}])
S("bell", at(222), "yardS", [A("ivoDad", 0, -11, 0, "scream", clips=[HELD("armsUp")])], cam([0, 7.6, -12], [1.6, 6.2, -4.5], push=0.08, shake=IMPACT(lf(224))),
  vfx=[RAIN((0, 13, -6)), props(*BELL)], sfx=[{"type": "bell_pop", "at": lf(224), "gain": 4}])
S("noshadow", at(225), "fieldS", [], cam([0, 3, -40], [3, 3.6, 8], push=0.2, shake=DREAD(0)), vfx=[RAIN((0, 13, 2))])
S("ivoruns", at(228), "fieldS", [A("ivo", 0, 6, None, "scream", clips=[RUN], to=[0, -6], talk=False)], track([0, 3.8, 4], [4, 4.4, 16], [0, 0, -10]), vfx=[RAIN((0, 13, 6))])
S("shouted", at(234), "fieldS", [A("ivo", 0, -6, 180, "scream", clips=[("armsUp", 234)])], cam([0, 4.6, -6], [1.8, 4.6, -14], push=0.08), vfx=[RAIN((0, 13, -10))])
S("nothing", at(238), "fieldS", [A("ivo", 0, -6, 180, "worried")], cam([0, 3, -6], [6, 9, 22], push=-0.1), vfx=[RAIN((0, 13, 6))])
S("crying", at(240), "storm", [A("ivo", 1.5, -16, None, "worried", faces=[(242, "nervous")], look=[0, 0.05], clips=[WALK], to=[1.5, -9], talk=False)],
  track([1.5, 4.0, -16], [4, 4.2, -4], [0, 0, 7]), vfx=[RAIN()], crowds=[crowd([-8, -40, -3, -10], 10, "water", 60, 0, 22, mood="worried")])

# ================================================================ E. the reframe (244-288)
S("understood", at(244), "storm", [A("me", 0, -6, 10, "hollowShock", faces=[(247, "blank")])], close(0, -6, push=0.08, whip=8), vfx=[RAIN()], sound="hit")
S("notfun", at(250), "field", [], cam([0, 0, -48], [6, 26, 10], push=0.14), vfx=[props(*FOOTPRINTS())], crowds=RING(seed=30), sfx=[{"type": "transition", "at": 0}])
S("standguard", at(257), "field", [A("adultShadow", 0, -8, 0, "angryFrown", look=[0, -0.02]), A("ivoShadow", -3.2, -8.6, 0, "angryFrown")],
  cam([-1, 4.2, -9], [1.5, 4.6, 3], push=0.2), crowds=[SHADOWS([-30, -16, 30, -10], 70, 31, "worried", facing=0)])
S("darkhad", at(269), "fieldS", [A("adultShadow", 0, -10, 10, "scream", faces=[(274, "hollowShock")])], wide(0, -12, side=4, dist=16, h=5, ty=4.2, push=0.25, shake=RUMBLE(0, 40)),
  vfx=[RAIN((0, 13, -4))], crowds=[SHADOWS([-20, -50, 20, -16], 60, 32, "panic", 0.6, 0, bothWays=True, walkDir=90)])
S("wayhome", at(275), "fieldS", [A("ivoShadow", 0, -6, 30, "worried", faces=[(279, "nervous")], look=[0.05, 0])], close(0, -6, push=0.08), vfx=[RAIN((0, 13, -2))])
S("outthere", at(282), "storm", [A("me", 0, 4, 180, "worried", look=[0, -0.02])], cam([0, 4.2, 4], [1.8, 4.6, 13], push=0.12, pan=[0, 4, -30]), vfx=[RAIN((0, 13, 6))])
S("exceptmine", at(287), "storm", [A("me", -1, -6, 15, "blank", look=[0.05, 0.02]), A("meShadow", 0.6, -7.4, 15, "nervous", look=[-0.04, 0], talk=False)],
  close(-0.2, -6.5, side=1, push=0.08), vfx=[RAIN()], sound="hit")

# ================================================================ F. the act (289-401)
S("tookjar", at(289), "fieldS", [A("me", 0, 8, None, "grittedAngry", clips=[WALK], to=[0, -2], talk=False), A("meShadow", 0.8, 10, None, "nervous", clips=[WALK], to=[0.8, 0], talk=False)],
  track([0, 3.8, 6], [5, 4.4, 17], [0, 0, -10]), vfx=[RAIN((0, 13, 8))] + JARFX(0.9, 8.6, 2.2, follow=0), sfx=[{"type": "transition", "at": 0}])
S("findslight", at(298), "fieldS", [A("me", 0, -1, 10, "dotSmile", faces=[(303, "neutralTalk")], clips=[("presentPlate", -995)])], cam([0.8, 3.2, 0.2], [1.6, 3.4, 4.6], push=0.08),
  vfx=[RAIN((0, 13, 2))] + JARFX(0.9, 0.4, 2.6))
S("rainhit", at(305), "fieldS", [A("me", 0, -1.4, 10, "worried", look=[0.02, 0.05], talk=False)], cam([0, 1.2, 0], [1.2, 1.9, 4.6], push=0.06, shake=[{"f0": lf(312), "f1": lf(312) + 18, "ampDeg": [0.25, 0.25], "mode": "random"}]),
  vfx=[RAIN((0, 8, 0), 1800)] + JARFX(0, 0, 0), sfx=[{"type": "drip", "at": lf(307)}, {"type": "drip", "at": lf(309), "gain": -3}])
S("stayedon", at(314), "fieldS", [A("me", 0, -1, 0, "grittedAngry", faces=[(317, "bigHappy")])], close(0, -1, push=0.08), vfx=[RAIN((0, 13, 2))] + JARFX(0.6, 0.6, 0), sfx=[pop(317, 2)])
S("putdown", at(318), "fieldS", [A("me", 0, -1, 10, "neutralTalk", talk=False)], cam([0, 1.4, -1.0], [4.6, 2.6, 6.2], push=0.15), vfx=[RAIN((0, 13, 1))] + JARFX(0, 0.2, 0))
S("stretched", at(326), "fieldS", [A("me", 0, 0.6, 180, "blank", talk=False)], cam([0, 1.6, -3], [-4.5, 3.4, -13], push=0.2), vfx=[RAIN((0, 13, 2)), LONG_SHADOW(0, 0, 6)] + JARFX(0, 1.6, 0),
  sfx=[{"type": "riser", "at": lf(330), "lead": 1.84}])
S("tenfeet", at(330), "fieldS", [A("me", 0, 0.6, 180, "blank", talk=False)], cam([0, 0.8, -6], [-6, 6.5, -20], push=0.2), vfx=[RAIN((0, 13, 0)), LONG_SHADOW(0, 0, 10)] + JARFX(0, 1.6, 0), sound="hit")
S("fiftyfeet", at(332), "fieldS", [A("me", 0, 0.6, 180, "blank", talk=False)], cam([0, 0.5, -26], [4, 13, 10], push=0.2, whip=-6), vfx=[RAIN((0, 13, -6)), LONG_SHADOW(0, 0, 50)] + JARFX(0, 1.6, 0), sound="whoosh")
S("hundred", at(334), "fieldS", [A("me", 0, 0.6, 180, "blank", talk=False)], cam([0, 0, -45], [14, 34, 18], push=0.14), vfx=[LONG_SHADOW(0, 0, 100)] + JARFX(0, 1.6, 0),
  sound="hit", sfx=[{"type": "riser_burst", "at": lf(345), "lead": 2.31}])
S("shaking", at(348), "fieldS", [A("me", 0, 0.6, 180, "worried", faces=[(353, "dotSmile")], talk=False)], cam([0, 0.8, -3], [5.2, 2.4, 6.5], push=0.12, shake=DREAD(0, 30)),
  vfx=[RAIN((0, 13, 2)), LONG_SHADOW(0, -0.4, 30)] + JARFX(0, 1.6, 0))
S("saw", at(358), "fieldS", [A("adultShadow", 0, -40, 0, "blank", faces=[(361, "bigHappy")], look=[0, 0.04])], cam([0, 4.4, -40], [1.6, 4.6, -32], push=0.08),
  vfx=[RAIN((0, 13, -36)), LONG_SHADOW(0, 0, 100)], crowds=[SHADOWS([-20, -70, 20, -46], 50, 40, "worried", facing=0)])
S("one", at(363), "fieldS", [A("adultShadow", 0, -44, None, "bigHappy", clips=[WALK], to=[0, -38], talk=False)], cam([0, 3.6, -42], [4, 4, -31], push=0.15),
  vfx=[RAIN((0, 13, -36)), LONG_SHADOW(0, 0, 100)], sfx=[pop(363)])
S("ten", at(365), "fieldS", [], cam([0, 3, -40], [6, 5, -26], push=0.18), vfx=[RAIN((0, 13, -34)), LONG_SHADOW(0, 0, 100)],
  crowds=[SHADOWS([-1.5, -50, 1.5, -36], 10, 41, "bigHappy" and "cheer", 1.0, 0, speed=0.2)], sfx=[pop(365, 1)])
S("thousands", at(366), "fieldS", [], cam([0, 0, -50], [14, 46, 12], push=0.12), vfx=[RAIN((0, 20, -30), 3200), LONG_SHADOW(0, 0, 100)],
  crowds=[SHADOWS([-2, -100, 2, -6], 220, 42, "cheer", 1.0, 0, speed=0.22), SHADOWS([-30, -110, 30, -70], 260, 43, "calm", 0.7, 90, walkDir=90, bothWays=True)], sound="hit")
S("walkeddown", at(368), "fieldDawn", [], track([0, 3, -30], [4.5, 4.6, -18], [0, 0, 14]), vfx=[LONG_SHADOW(0, 0, 100)],
  crowds=[SHADOWS([-1.6, -60, 1.6, -4], 120, 44, "cheer", 1.0, 0, speed=0.24)])
S("click", at(378), "dawnSt", [A("dad", -3, -6, 10, "blank", faces=[(379, "bigHappy")]), A("adultShadow", -3.2, -7.8, 10, "laugh", talk=False), A("mom", 3, -6, -10, "blank", faces=[(380, "bigHappy")])],
  med(0, -6.5, side=0.5, dist=13, push=0.22), crowds=TOWN(45, "cheer", 0.2), sfx=[{"type": "click", "at": lf(378)}, {"type": "click", "at": lf(379)}, {"type": "click", "at": lf(380)}])
S("ivolast", at(381), "fieldDawn", [A("ivoShadow", 0, -30, None, "worried", faces=[(384, "bigHappy")], clips=[WALK], to=[0, -20], talk=False)],
  track([0, 3.8, -30], [3.5, 4.2, -19], [0, 0, 10]), vfx=[LONG_SHADOW(0, 0, 100)])
S("backflip", at(386), "dawnSt", [A("ivoShadow", 1.6, -6, -10, "laugh", clips=[("cheerLoop", lf(389))]), A("ivo", -1.6, -5.4, 20, "blank", faces=[(390, "bigHappy")], look=[0.05, 0])],
  med(0, -6, side=1, dist=12, push=0.22, roll=6), crowds=TOWN(46, "cheer", 0.1), sfx=[pop(390, 3)])
S("looked", at(391), "dawnSt", [A("ivo", 0, -6, 20, "blank", faces=[(394, "worried")], look=[0.05, 0])], close(0, -6, push=0.08))
S("hand", at(396), "dawnSt", [A("ivo", -2.2, -6, 70, "dotSmile", clips=[("reachForward", 398)]), A("me", 2.2, -6, -70, "blank", faces=[(400, "bigHappy")], talk=False)],
  med(0, -6, side=0, dist=12, push=0.22), crowds=TOWN(47, "calm", 0.1))

# ================================================================ G. coda (402-433)
S("jars", at(402), "late", [A("grandma", -10, -8, 60, "dotSmile")], cam([-14, 3.6, -16], [-4, 5, 4], push=0.2), vfx=[props(*WINDOW_JARS)] + JARFX(-15.6, -2, 3.2), crowds=TOWN(48), sfx=[{"type": "transition", "at": 0}])
S("stillnever", at(412), "late", [A("me", 0, -6, 10, "happyArcs"), A("meShadow", 1.2, -7.8, 10, "dotSmile", look=[-0.04, 0], talk=False)], med(0.4, -7, push=0.22), crowds=TOWN(49))
S("stayhome", at(417), "late", [A("me", 0, -6, 10, "smug")], close(0, -6, push=0.08))
S("novelcro", at(422), "plaza", [A("me", 0, 0, 10, "bigHappy"), A("ivo", -3, -1.5, 35, "happyArcs", talk=False)], med(-1, -0.5, push=0.22, whip=8),
  crowds=[crowd([-12, -14, 12, -6], 26, "water", 0, 0.2, 50, mood="calm")], sound="whoosh")
S("ivonight", at(427), "room", [A("ivo", -3.5, -4, 15, "deadpan", faces=[(432, "nervous")]), A("ivoShadow", -2.2, -5.6, 15, "worried", look=[0.04, 0], talk=False)],
  cam([-3, 3.9, -4.5], [1.6, 4.4, 5.5], push=0.2), vfx=JARFX(-1.2, -9.4, 2.0), sfx=[pop(432, 1)])

# every face stays alive: an actor left on one expression gets its pair half-way through the shot
for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W)
    for a in s["actors"]:
        if len(a["faces"]) == 1 and nxt - s["cue"] >= 3:
            a["faces"].append({"word": s["cue"] + (nxt - s["cue"]) // 2, "v": PAIR.get(a["faces"][0]["v"], "blank")})

story = {"audio": "audio/shadows.wav", "names": ["Ivo", "Velcro", "Grandma", "I"], "sfx": ["hiss", "click"], "endHoldFrames": 32, "cast": json.load(open(os.path.join(HERE, "cast.json"))), "shots": shots}
story.pop("cast")   # cast.json is read by build-video itself
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"wrote {len(shots)} shots")
