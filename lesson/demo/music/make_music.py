import numpy as np, wave
SR, BPM, SEC = 44100, 100, 15
beat = 60 / BPM
# (note, start beat, length in beats)
MELODY = [("C5",0,1),("E5",1,1),("G5",2,1),("E5",3,1),("F5",4,1),("A5",5,1),("G5",6,2)]
BASS   = [("C3",0,2),("F3",4,2),("G3",6,2)]
def freq(n):
    names = {"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}
    return 440 * 2 ** ((names[n[0]] + 12*(int(n[1])+1) - 69) / 12)
N = int(SR*SEC); out = np.zeros(N)
def add(sig, t):
    i = int(t*SR); j = min(N, i+len(sig)); out[i:j] += sig[:j-i]
def tone(f, d, kind="square", vol=0.2):
    t = np.arange(int(d*SR))/SR
    w = np.sign(np.sin(2*np.pi*f*t)) if kind=="square" else np.sin(2*np.pi*f*t)
    return vol * w * np.exp(-3*t/d)
bar = 8*beat
for k in range(int(SEC/bar)+1):
    for n,s,l in MELODY: add(tone(freq(n), l*beat, "square", .12), k*bar + s*beat)
    for n,s,l in BASS: add(tone(freq(n), l*beat, "sine", .35), k*bar + s*beat)
    for b in range(8):
        t = np.arange(int(.15*SR))/SR
        add(.6*np.sin(2*np.pi*(60+90*np.exp(-30*t))*t)*np.exp(-20*t), k*bar + b*beat)   # kick
        add(.08*np.random.uniform(-1,1,int(.04*SR))*np.exp(-np.arange(int(.04*SR))/300), k*bar + (b+.5)*beat)  # hi-hat
out[-SR:] *= np.linspace(1,0,SR)
out /= max(1, np.abs(out).max()/0.9)
with wave.open("music.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out*32767).astype(np.int16).tobytes())
print("music.wav", SEC, "s")
