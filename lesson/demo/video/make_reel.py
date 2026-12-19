"""Video-editing example: one vertical reel (1080x1920, 30 fps) built only with ffmpeg.
Title card -> 2D ball -> 3D cube -> end card, joined with crossfades,
a label on each clip, and the music from the LMMS song under it with fades.
Run: python make_reel.py   (needs ../2d/ball.mp4, ../3d/cube.mp4, ../music/last-bell/last_bell.mp3)
"""
import subprocess

FONT = "C\\:/Windows/Fonts/arialbd.ttf"       # the colon must be escaped inside an ffmpeg filter
BG = "0x1b2a8a"                                # deep blue background
MUSIC_START = 41.7                             # start of the first hook in Last Bell (bar 16 at 92 BPM)
TITLE, BALL, CUBE, END, X = 3, 5, 3, 2.5, 0.5  # clip lengths and crossfade length, seconds

def text(t, size, y, start=0, color="white"):
    """drawtext that fades in over 0.4 s from `start`."""
    return (f"drawtext=fontfile='{FONT}':text='{t}':fontsize={size}:fontcolor={color}:x=(w-text_w)/2:y={y}"
            f":alpha='if(lt(t,{start}),0,min(1,(t-{start})/0.4))'")

def card(seconds, line1, line2):
    """A plain colour card with two lines of text."""
    return (f"color=c={BG}:s=1080x1920:r=30:d={seconds},"
            + text(line1, 120, "(h/2)-150", 0.2, "0xffd23f") + "," + text(line2, 60, "(h/2)+30", 0.8))

def framed(index, label):
    """Put a square clip in the middle of the tall frame, with a label above it."""
    return (f"[{index}:v]fps=30,scale=1000:1000,setsar=1,"
            f"pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color={BG},"
            + text(label, 70, 300, 0.2))

f = ";".join([
    card(TITLE, "LAST BELL", "made with AI agents") + "[t]",
    framed(0, "2D  -  Python + Pillow") + f",trim=0:{BALL},setpts=PTS-STARTPTS[b]",
    framed(1, "3D  -  Blender") + f",trim=0:{CUBE},setpts=PTS-STARTPTS[c]",
    card(END, "YOUR TURN", "write the prompt, check the result") + "[e]",
    f"[t][b]xfade=transition=fade:duration={X}:offset={TITLE - X}[tb]",
    f"[tb][c]xfade=transition=slideleft:duration={X}:offset={TITLE + BALL - 2*X}[tbc]",
    f"[tbc][e]xfade=transition=fade:duration={X}:offset={TITLE + BALL + CUBE - 3*X},format=yuv420p[v]",
])
total = TITLE + BALL + CUBE + END - 3 * X
f += f";[2:a]atrim=0:{total},asetpts=PTS-STARTPTS,afade=t=in:d=0.5,afade=t=out:st={total - 1.5}:d=1.5[a]"

subprocess.run(["ffmpeg", "-v", "error", "-y",
                "-i", "../2d/ball.mp4", "-i", "../3d/cube.mp4",
                "-ss", str(MUSIC_START), "-i", "../music/last-bell/last_bell.mp3",
                "-filter_complex", f, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-shortest", "reel.mp4"], check=True)
print(f"reel.mp4: 1080x1920, {total:.1f} s")
