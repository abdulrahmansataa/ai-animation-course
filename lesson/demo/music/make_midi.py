from midiutil import MIDIFile
BPM = 100
# (MIDI note, start beat, length in beats) - 60 is middle C
MELODY = [(72,0,1),(76,1,1),(79,2,1),(76,3,1),(77,4,1),(81,5,1),(79,6,2)]
BASS   = [(48,0,2),(53,4,2),(55,6,2)]
mid = MIDIFile(3)                       # 3 tracks: melody, bass, drums
for tr, name in enumerate(["Melody", "Bass", "Drums"]):
    mid.addTrackName(tr, 0, name); mid.addTempo(tr, 0, BPM)
for bar in range(4):                    # 4 bars of 8 beats = 32 beats
    o = bar * 8
    for n, s, l in MELODY: mid.addNote(0, 0, n, o+s, l, 90)
    for n, s, l in BASS:   mid.addNote(1, 1, n, o+s, l, 100)
    for b in range(8):
        mid.addNote(2, 9, 36, o+b, 0.5, 110)      # kick (drum channel 10)
        mid.addNote(2, 9, 42, o+b+0.5, 0.25, 70)  # closed hi-hat
with open("song.mid", "wb") as f: mid.writeFile(f)
print("song.mid written")
