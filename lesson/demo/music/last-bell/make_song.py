"""Last Bell - an original stadium-soul hip-hop beat, written as an LMMS 1.2 project.
Style: lonely piano intro, violin + cello, big detuned synth chords, pitched-up choir chops, piano stabs, hard drums.
No samples or melodies from existing songs: only LMMS's own factory sounds.
Run:  python make_song.py   ->  last_bell.mmp
Render: lmms -r last_bell.mmp -o last_bell.wav -f wav
"""
BPM = 92
T = 48                     # LMMS ticks per beat; 192 per 4/4 bar
# Song map in bars: (name, first bar, number of bars)
SECTIONS = [("solo", 0, 4), ("intro", 4, 4), ("verse", 8, 8), ("hook", 16, 8),
            ("verse", 24, 8), ("hook", 32, 8), ("outro", 40, 8)]
# "solo" = piano alone, the way a sad piano ballad opens; the outro is long strings + piano

# LMMS note numbers: 48 = middle C. Progression in F minor: Fm - Db - Ab - Eb
CHORDS = [[53, 56, 60], [49, 53, 56], [48, 51, 56], [51, 55, 58]]
ROOTS = [29, 25, 32, 27]   # bass roots, octave 2

# Hook melody over the 4-chord loop: (note, start beat, length in beats)
LEAD_A = [[(60,0,1),(60,1,.5),(63,1.5,.5),(65,2,1.5),(63,3.5,.5)],
          [(61,0,1),(60,1,.5),(56,1.5,1.5),(53,3,1)],
          [(60,0,1),(63,1,1),(68,2,1.5),(67,3.5,.5)],
          [(63,0,1.5),(65,1.5,.5),(63,2,1),(58,3,1)]]
LEAD_B_END = [(67,0,2),(63,2,2)]          # last bar of the second pass

# Lonely piano motif (2 bars, repeats): a high note that keeps coming back, then falls
MOTIF = [[(72,0,1),(72,1.5,.5),(72,2,1),(75,3,.5),(72,3.5,.5)],
         [(72,0,1),(70,1,1),(68,2,1),(65,3,1)]]
# Violin counter-melody over the 4-chord loop, and cello roots under it
VIOLIN = [[(68,0,1.5),(67,1.5,.5),(65,2,2)],
          [(65,0,1),(68,1,1),(70,2,1.5),(68,3.5,.5)],
          [(72,0,2),(70,2,1),(68,3,1)],
          [(67,0,1.5),(65,1.5,.5),(63,2,2)]]
CELLO = [41, 37, 32, 39]   # F3, Db3, Ab2, Eb3

# ---------- note builders: each returns notes for one bar (chord index c) ----------
def piano(c):     # stabs: chord + root an octave below
    ch = CHORDS[c]; low = ROOTS[c] + 24
    return [(k, s, l) for s, l in ((0,.75),(1.5,.5),(2.5,.5),(3,.75)) for k in ch + [low]]

def chop(c):      # choir sample pitched up an octave and chopped into a rhythm
    a, b, top = [k + 12 for k in CHORDS[c]]
    return [(top,0,.5),(top,.75,.25),(b,1,.5),(top,2,.5),(a,2.5,.5),(b,3,.75)]

def pad(c):       return [(k, 0, 4) for k in CHORDS[c]]
def strings(c):   return [(k - 12, 0, 4) for k in CHORDS[c]] + [(CHORDS[c][2], 0, 4)]

def bass(c, sec):
    r = ROOTS[c]
    if sec == "hook":
        return [(r,0,.75),(r,.75,.75),(r+12,1.5,.5),(r,2,1),(r,3,.75),(r+12,3.75,.25)]
    return [(r,0,1.5),(r,2.5,1),(r,3.5,.5)]

def kick(sec):    return [(57,b,.5) for b in ((0,1,2,3,2.75) if sec == "hook" else (0,.75,2.5))]
def snare(sec):   return [(57,b,.5) for b in (1,3)]
def clap(sec):    return [(57,b,.5) for b in (1,3)] if sec == "hook" else []
def hat(sec):
    step = .25 if sec == "hook" else .5
    return [(57, i*step, .2) for i in range(int(4/step))] + ([(57,3.75,.2)] if sec == "verse" else [])
def ohat(sec):    return [(57,b,.5) for b in (.5,1.5,2.5,3.5)] if sec == "hook" else []

# ---------- arrange: which instrument plays in which section ----------
def arrange():
    parts = {k: [] for k in SOUNDS}
    hooks = 0
    for sec, first, n in SECTIONS:
        hooks += sec == "hook"
        for i in range(n):
            bar, c = first + i, i % 4
            def put(name, notes):
                parts[name] += [(k, bar*4 + s, l) for k, s, l in notes]
            if sec in ("solo", "intro", "verse", "outro"): put("Solo piano", MOTIF[i % 2])
            if sec in ("verse", "hook"): put("Piano", piano(c))
            if sec in ("intro", "outro") or (sec == "verse" and hooks): put("Cello", [(CELLO[c], 0, 2), (CELLO[c], 2, 2)])
            if (sec == "hook" and hooks == 2) or sec == "outro": put("Violin", VIOLIN[c])
            if sec in ("intro", "hook", "outro"): put("Choir chop", chop(c))
            if sec in ("intro", "hook", "outro"): put("Strings", strings(c))
            if sec == "hook":
                put("Supersaw", pad(c))
                put("Lead", LEAD_B_END if i == 7 else LEAD_A[c])
            if sec in ("verse", "hook"):
                put("Sub bass", bass(c, sec))
                for name, fn in (("Kick",kick),("Snare",snare),("Clap",clap),("Hi-hat",hat),("Open hat",ohat)):
                    put(name, fn(sec))
            if sec == "verse" and i == 7: put("Riser", [(57,0,4)])        # build into the hook
        if sec in ("hook", "outro"): parts["Crash"].append((57, first*4, 2))
    parts["Riser"].append((57, 7*4, 4))                                   # intro into verse 1
    parts["Kick"].append((57, 40*4, 1))                                    # last hit on the outro
    return parts

# ---------- LMMS XML ----------
def env(att, dec, sus, rel, on=1):
    return ('<eldata fres="0.5" ftype="0" fcut="14000" fwet="0">'
            f'<elvol amt="{on}" pdel="0" att="{att}" hold="0" dec="{dec}" sustain="{sus}" rel="{rel}" '
            'lpdel="0" latt="0" lspd="0.1" lamt="0" lshp="0" x100="0" ctlenvamt="0" '
            'lspd_numerator="4" lspd_denominator="4" lspd_syncmode="0" userwavefile=""/></eldata>')

def osc(waves, vols, coarse, fine):        # TripleOscillator: 0 sine 1 tri 2 saw 3 square
    a = "".join(f'wavetype{i}="{waves[i]}" vol{i}="{vols[i]}" coarse{i}="{coarse[i]}" '
                f'finel{i}="{-fine[i]}" finer{i}="{fine[i]}" pan{i}="0" ' for i in range(3))
    return (f'<instrument name="tripleoscillator"><tripleoscillator {a}modalgo1="2" modalgo2="2" modalgo3="2" '
            'phoffset0="0" phoffset1="0" phoffset2="0" stphdetun0="0" stphdetun1="0" stphdetun2="0" '
            'userwavefile0="" userwavefile1="" userwavefile2=""/></instrument>')

def smp(path):
    return (f'<instrument name="audiofileprocessor"><audiofileprocessor src="{path}" amp="100" interp="1" '
            'reversed="0" looped="0" sframe="0" lframe="0" eframe="1" stutter="0"/></instrument>')

def fx(*effects):
    return f'<fxchain numofeffects="{len(effects)}" enabled="{1 if effects else 0}">{"".join(effects)}</fxchain>'

def reverb(wet):
    return (f'<effect name="reverbsc" on="1" wet="{wet}" gate="0" autoquit="8000" autoquit_numerator="4" '
            'autoquit_denominator="4" syncmode="0"><ReverbSC input_gain="0" size="0.85" color="10000" output_gain="0"/><key/></effect>')

def delay(wet, beats=.75):
    return (f'<effect name="delay" on="1" wet="{wet}" gate="0" autoquit="8000" autoquit_numerator="4" '
            f'autoquit_denominator="4" syncmode="0"><Delay DelayTimeSamples="{beats*60/BPM:.3f}" FeebackAmount="0.35" '
            'LfoFrequency="2" LfoAmount="0" OutGain="0" syncmode="0" DelayTimeSamples_numerator="4" '
            'DelayTimeSamples_denominator="4" LfoAmount_numerator="4" LfoAmount_denominator="4" '
            'LfoFrequency_numerator="4" LfoFrequency_denominator="4"/><key/></effect>')

NO_ENV = env(0, .5, .5, .1, on=0)
SOUNDS = {   # name: (instrument, envelope, root note of sample, track volume, pan, effects)
    "Solo piano": (smp("instruments/piano02.ogg"), env(0, .5, 1, .8), 36, 130, -10, fx(reverb(.4), delay(.12, 1.5))),
    "Piano":      (smp("instruments/piano01.ogg"), NO_ENV, 48, 55, 0, fx(reverb(.25))),
    "Violin":     (smp("instruments/violin_fingered01.ogg"), env(.12, .5, .9, .35), 67, 170, 20, fx(reverb(.4))),
    "Cello":      (smp("instruments/cello01.ogg"), env(.1, .5, .9, .4), 38, 160, -20, fx(reverb(.35))),
    "Choir chop": (smp("stringsnpads/chorus01.ogg"), NO_ENV, 60, 60, -15, fx(reverb(.3), delay(.2))),
    "Strings":    (smp("stringsnpads/strings01.ogg"), env(.15, .5, .9, .4), 48, 40, 15, fx(reverb(.35))),
    "Supersaw":   (osc((2,2,2),(30,30,25),(0,0,-12),(12,8,0)), env(.04, .5, .85, .3), 57, 38, 0, fx(reverb(.3))),
    "Lead":       (osc((2,3,0),(35,20,15),(0,12,0),(5,0,0)), env(.01, .3, .7, .15), 57, 45, 0, fx(delay(.3), reverb(.2))),
    "Sub bass":   (osc((0,1,0),(60,25,0),(0,0,0),(0,0,0)), env(.005, .3, .8, .08), 57, 80, 0, fx()),
    "Kick":       (smp("drums/kick_hiphop01.ogg"), NO_ENV, 57, 95, 0, fx()),
    "Snare":      (smp("drums/snare_hiphop01.ogg"), NO_ENV, 57, 70, 0, fx(reverb(.15))),
    "Clap":       (smp("drums/clap01.ogg"), NO_ENV, 57, 60, 0, fx(reverb(.2))),
    "Hi-hat":     (smp("drums/hihat_closed02.ogg"), NO_ENV, 57, 35, 20, fx()),
    "Open hat":   (smp("drums/hihat_opened01.ogg"), NO_ENV, 57, 30, -20, fx()),
    "Crash":      (smp("drums/crash01.ogg"), NO_ENV, 57, 45, 0, fx()),
    "Riser":      (smp("effects/filter_sweep01.ogg"), NO_ENV, 57, 40, 0, fx(reverb(.3))),
}

TUNE = {"Cello": 20, "Violin": 10}   # cents: these two samples are recorded a little flat

def track(name, notes):
    inst, en, root, vol, pan, chain = SOUNDS[name]
    body = "".join(f'<note pan="0" key="{k}" vol="100" pos="{round(s*T)}" len="{max(1, round(l*T))}"/>'
                   for k, s, l in sorted(notes, key=lambda n: n[1]))
    cents = TUNE.get(name, 0)
    return (f'<track muted="0" type="0" name="{name}" solo="0">'
            f'<instrumenttrack pan="{pan}" fxch="0" usemasterpitch="1" pitchrange="1" pitch="{cents}" basenote="{root}" vol="{vol}">'
            f'{inst}{en}{chain}</instrumenttrack>'
            f'<pattern type="1" muted="0" steps="16" name="{name}" pos="0">{body}</pattern></track>')

if __name__ == "__main__":
    parts = arrange()
    tracks = "".join(track(n, parts[n]) for n in SOUNDS)
    with open("last_bell.mmp", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0"?>\n<!DOCTYPE lmms-project>\n'
                '<lmms-project version="1.0" creator="LMMS" creatorversion="1.2.2" type="song">'
                f'<head timesig_numerator="4" timesig_denominator="4" bpm="{BPM}" mastervol="38" masterpitch="0"/>'
                f'<song><trackcontainer type="song">{tracks}</trackcontainer>'
                '<fxmixer><fxchannel num="0" muted="0" volume="1" name="Master" soloed="0">'
                '<fxchain numofeffects="0" enabled="0"/></fxchannel></fxmixer>'
                '<projectnotes>Last Bell - original beat made with Python for LMMS.</projectnotes></song></lmms-project>\n')
    bars = max(f + n for _, f, n in SECTIONS)
    print(f"last_bell.mmp: {len(SOUNDS)} tracks, {sum(map(len, parts.values()))} notes, "
          f"{bars} bars at {BPM} BPM = {bars*4*60/BPM:.0f} s")
