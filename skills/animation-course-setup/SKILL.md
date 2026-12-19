---
name: animation-course-setup
description: Install and check everything the AI animation course needs on a Windows PC - FFmpeg (video), Python + Pillow (2D), Blender + Blender MCP (3D), LMMS + MIDIUtil (music), Roblox Studio + Studio MCP (Roblox animation), edge-tts (free voice), Node.js, Git and Claude Code. Use when a student or teacher asks to set up, install, prepare or check a PC for the course, or when a lesson step fails because a tool is missing.
---

# AI animation course setup (Windows)

This sets up a Windows 10/11 PC for the course parts: video (FFmpeg), 2D frames (Pillow), music (LMMS), 3D (Blender) and Roblox animation (Roblox Studio). Everything is free.

## 1. Check first, then install only what is missing

Run the check. It changes nothing:

```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\animation-course-setup\install.ps1" -CheckOnly
```

Show the student the table it prints. Then ask before installing, because installing changes their PC and some installers show a Windows admin prompt. After they say yes:

```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\animation-course-setup\install.ps1"
```

Useful switches:
- `-Skip Blender,LMMS` - leave out tools (names as in the table).
- `-InstallDir I:\Tools` - only used for the Blender MCP add-on download folder; winget picks program folders itself.

The script uses `winget` with official package ids only (Git.Git, Python.Python.3.12, OpenJS.NodeJS.LTS, Gyan.FFmpeg, BlenderFoundation.Blender, LMMS.LMMS, astral-sh.uv, Anthropic.ClaudeCode). It installs Python packages with `pip --user`: pillow, numpy, midiutil, edge-tts. It adds the two MCP servers to Claude Code at user scope if `claude` works.

After installing, **open a new terminal** (PATH changes only reach new windows) and run `-CheckOnly` again. Every line should say OK, except the manual steps below.

## 2. Manual steps (the script cannot do these)

Tell the student these, one at a time, and wait for them:

1. **Roblox Studio** - not in winget. Go to https://create.roblox.com, click **Start Creating**, then **Download Studio**; run `RobloxStudio.exe` and sign in with their Roblox account (steps: https://create.roblox.com/docs/studio/setup). Needs Windows 10+ and 3 GB RAM (8 GB recommended). Do not use third-party "Roblox" packages from winget.
2. **Studio MCP** - in Studio: open **Assistant** > **...** > **Manage MCP Servers** > turn on **Enable Studio as MCP server**. Then either turn on **Claude Code** under **Quick connect**, or let the script's `claude mcp add Roblox_Studio ...` line do it. Restart Claude Code. Source: https://create.roblox.com/docs/studio/mcp
3. **Blender MCP add-on** - the script downloads `addon.py` (from github.com/ahujasid/blender-mcp) into the folder it prints. In Blender: **Edit > Preferences > Add-ons > Install from Disk**, pick `addon.py`, tick **Blender MCP**. Then in the 3D view press **N** > **BlenderMCP** tab > **Connect to Claude**.
4. **LMMS first start** - LMMS asks for a "Working directory" on the first launch; the default is fine.
5. **Claude Code sign-in** - run `claude` once and sign in. Each student needs their own account; never type someone else's password or key for them.

## 3. Verify each course part works

Run these small tests after setup (in the scratchpad or a test folder, not inside the course folder):

| Part | Test | Pass when |
|---|---|---|
| Video | `ffmpeg -f lavfi -i testsrc=d=2 -y test.mp4` | test.mp4 plays |
| 2D | `python -c "from PIL import Image; Image.new('RGB',(64,64),'red').save('t.png')"` | t.png is red |
| Music | `python -c "import midiutil; print('ok')"` | prints ok |
| Voice | `python -m edge_tts --text "Hello class" --write-media hi.mp3` | hi.mp3 speaks |
| 3D | `blender -b --python-expr "import bpy; print(bpy.app.version_string)"` | prints a version |
| Roblox | in Claude Code ask: "list my Roblox Studio instances" | Studio is listed |

If `blender` is not found, the check prints its install folder; use the full path to `blender.exe`.

## Traps

- **New terminal after install.** winget updates PATH, but the open window keeps the old one. `python`, `ffmpeg`, `node` look "missing" until a new window.
- **The Microsoft Store "python" stub.** On a fresh Windows, `python` can open the Store instead of running. The check flags this. Fix: Settings > Apps > Advanced app settings > App execution aliases > turn off the two "python" aliases.
- **School PCs without admin.** Some winget packages need admin. If installs fail with an access error, ask the IT person, or install the user-scope tools only (`-Skip Blender,LMMS`) and use a portable Blender zip from blender.org.
- **Disk space.** Blender (~1 GB) and Roblox Studio (~1 GB) are the big ones. The check prints free space on C:.
- **Roblox exports.** Studio cannot export Marketplace avatar items (clothes, hats) to 3D files, so a student's own avatar can't be moved into Blender. Use the avatar inside Studio instead.
