"""Write song.mmp: an LMMS project with melody, bass and drums. Standard library only."""
BPM = 100
BARS = 8                  # 4/4 time, so 8 bars = 32 beats
# (note, start beat, length in beats) - LMMS note numbers: 48 = middle C, 57 = A (440 Hz)
MELODY = [(60,0,1),(64,1,1),(67,2,1),(64,3,1),(65,4,1),(69,5,1),(67,6,2)]   # repeats every 8 beats
BASS   = [(36,0,2),(41,4,2),(43,6,2)]
KICK   = [(57,b,0.5) for b in range(8)]          # every beat
HIHAT  = [(57,b+0.5,0.25) for b in range(8)]     # every off-beat
SNARE  = [(57,b,0.5) for b in (1,3,5,7)]         # beats 2 and 4 of each bar

T = 48                    # LMMS ticks per beat
ENV = ('<eldata fres="0.5" ftype="0" fcut="14000" fwet="0">' +
       ''.join(f'<{e} sustain="0.5" pdel="0" dec="0.5" lamt="0" latt="0" rel="0.1" amt="0" x100="0" att="0" lpdel="0" hold="0.5" lshp="0" lspd="0.1" ctlenvamt="0" lspd_numerator="4" lspd_denominator="4" lspd_syncmode="0" userwavefile=""/>' for e in ("elvol","elcut","elres")) +
       '</eldata>')

def synth(wave, vol):     # TripleOscillator; wave 0 sine, 1 triangle, 2 saw, 3 square
    return (f'<instrument name="tripleoscillator"><tripleoscillator wavetype0="{wave}" wavetype1="{wave}" wavetype2="0" '
            f'vol0="{vol}" vol1="{vol//2}" vol2="0" coarse0="0" coarse1="12" coarse2="0" finel0="0" finer0="0" finel1="0" finer1="0" finel2="0" finer2="0" '
            'pan0="0" pan1="0" pan2="0" phoffset0="0" phoffset1="0" phoffset2="0" stphdetun0="0" stphdetun1="0" stphdetun2="0" '
            'modalgo1="2" modalgo2="2" modalgo3="2" userwavefile0="" userwavefile1="" userwavefile2=""/></instrument>')

def sample(path):         # AudioFileProcessor playing one of LMMS's own samples
    return (f'<instrument name="audiofileprocessor"><audiofileprocessor src="{path}" amp="100" interp="1" reversed="0" '
            'looped="0" sframe="0" lframe="0" eframe="1" stutter="0"/></instrument>')

def track(name, inst, phrase, vol):
    notes = ''.join(f'<note pan="0" key="{k}" vol="100" pos="{int((r*8+s)*T)}" len="{int(l*T)}"/>'
                    for r in range(BARS//2) for k, s, l in phrase)
    return (f'<track muted="0" type="0" name="{name}" solo="0">'
            f'<instrumenttrack pan="0" fxch="0" usemasterpitch="1" pitchrange="1" pitch="0" basenote="57" vol="{vol}">'
            f'{inst}{ENV}<fxchain numofeffects="0" enabled="0"/></instrumenttrack>'
            f'<pattern type="1" muted="0" steps="16" name="{name}" pos="0">{notes}</pattern></track>')

tracks = (track("Melody", synth(3, 30), MELODY, 70) +
          track("Bass",   synth(1, 60), BASS, 90) +
          track("Kick",   sample("drums/kick01.ogg"), KICK, 100) +
          track("Snare",  sample("drums/snare01.ogg"), SNARE, 70) +
          track("Hi-hat", sample("drums/hihat_closed01.ogg"), HIHAT, 50))

with open("song.mmp", "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0"?>\n<!DOCTYPE lmms-project>\n'
            '<lmms-project version="1.0" creator="LMMS" creatorversion="1.2.2" type="song">'
            f'<head timesig_numerator="4" timesig_denominator="4" bpm="{BPM}" mastervol="100" masterpitch="0"/>'
            f'<song><trackcontainer type="song">{tracks}</trackcontainer>'
            '<fxmixer><fxchannel num="0" muted="0" volume="1" name="Master" soloed="0"><fxchain numofeffects="0" enabled="0"/></fxchannel></fxmixer>'
            '</song></lmms-project>\n')
print(f"song.mmp written: {BARS} bars at {BPM} BPM = {BARS*4*60/BPM:.1f} s")
