# AI Agents for Video & Animation: a course for secondary students

By **Abdulrahman Sataa**

A bilingual lesson (Arabic explanations, English prompts). Students learn to direct an AI coding agent to make real media, using free tools only: video editing, 2D animation, music, 3D in Blender, and a Roblox story film. The repo also holds a health-awareness Reel made the same way for the Gifted Students School, Basra.

Everything here was made by giving an agent plain-language instructions, checking what it produced and asking for changes. The agent wrote the scripts; I reviewed every result before keeping it.

## What's inside

| Folder | What it is |
| --- | --- |
| `lesson/LESSON.md` | The full lesson in Arabic: skills, tools and links, rules, and each part with its idea, prompts, commands, checks and exercises. |
| `lesson/lesson.pdf` | Printable version of the lesson page, with the quiz answer key. |
| `lesson/media/` | The example videos and the song played in class. |
| `lesson/demo/` | The source files behind each example (see below). |
| `lesson/setup/` | The setup skill as a zip, for students to download. |
| `skills/animation-course-setup/` | My skill that installs and checks every tool the course needs. |
| `meningitis-reel/` | The meningitis awareness Reel project (2D and 3D versions). |

## Setting up a PC

The `animation-course-setup` skill installs everything on Windows: Git, Python, Node.js, FFmpeg, uv, Blender, LMMS, the Python packages (Pillow, NumPy, MIDIUtil, edge-tts) and the Blender MCP add-on.

```powershell
# copy skills\animation-course-setup into %USERPROFILE%\.claude\skills\ first
powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\animation-course-setup\install.ps1" -CheckOnly
powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\animation-course-setup\install.ps1"
```

`-CheckOnly` only reports what is missing. Roblox Studio is not in winget: download it from create.roblox.com, then turn on its MCP server (Assistant → Manage MCP Servers).

## How each part was made

**1. Video editing** (`demo/video`). The agent wrote `make_reel.py`, which uses only FFmpeg. It builds a vertical reel from a title card, the 2D and 3D examples and an end card. It adds crossfades, a label on each clip, and the course song underneath with fades. Students change the prompt (the order, the text, the timing) and run it again.

**2. 2D animation** (`demo/2d`). `make_ball.py` draws a red ball frame by frame with Pillow. It falls, squashes when it hits the floor and bounces twice. FFmpeg joins the 150 frames into `ball.mp4`. The frames themselves aren't in the repo; running the script makes them again.

**3. Music** (`demo/music`). The agent writes the notes as code:

- `make_music.py` makes a WAV with NumPy.
- `make_midi.py` writes a MIDI file.
- `make_lmms.py` writes an LMMS project (`song.mmp`) with melody, bass and drums. It opens in the free LMMS app.

`last-bell/` is an original graduation-style hip-hop track: piano intro, violin and cello, synth chords and drums. It uses only LMMS's built-in sounds, with no samples taken from existing songs.

**4. 3D in Blender** (`demo/3d`). `make_cube.py` builds an orange cube that jumps, spins and lands with a squash, saves `scene.blend` and renders it (`blender -b -P make_cube.py`). With the Blender MCP add-on, the agent can also drive a Blender window that is already open, live. The rendered frames aren't in the repo; `cube.mp4` is the result.

**5. Roblox** (`demo/roblox`). Through Roblox Studio's MCP server, the agent built a small place (`WaveExample.rbxlx`) with an NPC that waves three times when a player presses its prompt (`WaveNPC.server.luau`). The animation is written as keyframes in code, so nothing has to be uploaded.

**6. A Roblox-style story film** (`demo/roblox-story`). "Shadows Leave At Sunset" was made with the free **blocky-3d-story-video** skill by Bots & All ([download the skill](https://drive.google.com/file/d/1bcdeCoJg6jEf2WQVgZQWqNUSmL-8uYmR/view)). It isn't copied here because it's their work; get it from their video. The pipeline has these stages:
- titles
- script (`script.txt`)
- voice (edge-tts)
- characters (`cast.json`, the cast and face sheets)
- storyboard (`beats.md`, `shadows_storyboard.jpg`)
- sound effects
- render (Three.js + Remotion)
- a QA pass that checks every cut and caption

There is a ✋ approval stop after each stage, and nothing moves on until the human says yes. The narrator is a blocky copy of my own Roblox avatar. Roblox doesn't allow exporting Avatar Marketplace items, so the real avatar can't be used. The 720p film is in `lesson/media/shadows.mp4`.

## The meningitis Reel

An English awareness Reel about meningitis (مرض السحايا) with the school's logo, built in [HyperFrames](https://github.com/heygen-com/hyperframes), which renders HTML to video frame by frame.

- **v1** (`out/meningitis-reel-final.mp4`, 51 s): flat 2D motion graphics.
- **v2** (`out/meningitis-reel-3d-final.mp4`, 1 min 56 s): it adds Three.js 3D scenes:
  - the brain and spinal cord, wrapped in the three meninges (dura mater, arachnoid, pia mater), with a cutaway that shows the cerebrospinal fluid
  - bacteria flowing in while the layers swell
  - a virus beside a bacterium
  - a spine with a lumbar puncture needle

  It also covers who is at risk, signs in babies, treatment, survival numbers and vaccines.

How it works:

1. `tools/voice.py` holds the script. It makes one edge-tts voice line per scene and saves the time of every spoken word to `tools/vo.json`.
2. `tools/build.py` writes every scene, the captions and the 3D stage from those timings. Each label, chip and caption word appears exactly when it is said.
3. `tools/stage3d.js` is the 3D scene. Every frame is drawn from the timeline time alone, so each render comes out identical.
4. Render, then even out the loudness for Instagram (−14 LUFS):

```bash
cd meningitis-reel
python tools/voice.py          # only after changing the script
python tools/build.py
npx hyperframes render -o out/reel.mp4
ffmpeg -i out/reel.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k out/reel-final.mp4
```

The medical facts follow WHO and CDC guidance. Have a doctor or a biology teacher check it before sharing it widely.

## Skills used

| Skill | Author | Where |
| --- | --- | --- |
| animation-course-setup | Abdulrahman Sataa | `skills/` in this repo |
| blocky-3d-story-video | Bots & All | [Google Drive](https://drive.google.com/file/d/1bcdeCoJg6jEf2WQVgZQWqNUSmL-8uYmR/view) |
| HyperFrames skills (hyperframes, hyperframes-cli, media-use) | HeyGen | [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) |
| Blender MCP | ahujasid | [github.com/ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) |

## Free tools

FFmpeg · Python (Pillow, NumPy, MIDIUtil) · edge-tts · LMMS · Blender · Roblox Studio · Node.js · HyperFrames · Three.js
