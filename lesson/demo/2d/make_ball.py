"""2D example: a red ball falls, squashes when it hits the floor, bounces twice and stops.
5 seconds, 1080x1080, 30 fps. Frames go to frames/, then ffmpeg joins them into ball.mp4.
Run: python make_ball.py
"""
import os, subprocess
from PIL import Image, ImageDraw

W = H = 1080
FPS, SECONDS = 30, 5
FLOOR = 900          # y of the floor line
R = 70               # ball radius
# Flights: (start time, end time, peak height above the floor in px). The first one is the drop.
FLIGHTS = [(0.0, 1.0, 680, "drop"), (1.0, 2.1, 380, "arc"), (2.1, 2.9, 150, "arc"), (2.9, 3.3, 40, "arc")]
SQUASH = 0.12        # seconds of squash after each landing

def height(t):
    """Height of the bottom of the ball above the floor at time t."""
    for t0, t1, peak, kind in FLIGHTS:
        if t0 <= t < t1:
            u = (t - t0) / (t1 - t0)
            if kind == "drop":
                return peak * (1 - u * u)          # falls faster and faster
            return peak * 4 * u * (1 - u)          # up, slow at the top, down
    return 0

def squash(t):
    """How flat the ball is (0 = round, 1 = flattest) just after a landing."""
    for t0, t1, peak, _ in FLIGHTS:
        d = t - t1
        if 0 <= d < SQUASH:
            strength = min(1, peak / 680)
            return strength * (1 - d / SQUASH)
    return 0

os.makedirs("frames", exist_ok=True)
for f in range(FPS * SECONDS):
    t = f / FPS
    img = Image.new("RGB", (W, H), (236, 240, 252))
    d = ImageDraw.Draw(img)
    d.rectangle([0, FLOOR, W, H], fill=(120, 126, 145))                 # floor
    h, s = height(t), squash(t)
    rx, ry = R * (1 + 0.35 * s), R * (1 - 0.35 * s)                     # squash and stretch
    if h > 0 and s == 0:                                                 # stretch a little while moving fast
        rx, ry = R * 0.94, R * 1.06
    cx, cy = W / 2, FLOOR - h - ry
    sh = max(0.25, 1 - h / 800)                                          # shadow shrinks as the ball rises
    d.ellipse([cx - R * 1.2 * sh, FLOOR - 10 * sh, cx + R * 1.2 * sh, FLOOR + 10 * sh], fill=(92, 97, 114))
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(232, 52, 42))  # ball
    d.ellipse([cx - rx * 0.45, cy - ry * 0.6, cx - rx * 0.05, cy - ry * 0.2], fill=(250, 140, 130))  # shine
    img.save(f"frames/frame_{f + 1:04d}.png")

subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", "frames/frame_%04d.png",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "ball.mp4"], check=True)
print(f"ball.mp4: {FPS * SECONDS} frames, {SECONDS} s")
