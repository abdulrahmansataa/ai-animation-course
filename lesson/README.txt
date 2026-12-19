AI AGENTS FOR VIDEO & ANIMATION - teaching folder
==================================================

Copy this whole folder to the laptop. Keep the folder structure.

TO TEACH
  present.html      Blog-style lesson to show on the projector (no quiz). Open in Chrome or Edge.
                    Scroll down as you teach. A+ / A- change the text size, F11 = full screen,
                    the theme button switches light / dark. Videos play from the media folder.
  index.html        The full lesson page (plan, timer, links, quiz).
  lesson.pdf        Printable version of the lesson page (with quiz answers).

SET UP THE LAPTOP (once)
  1. Copy ..\skills\animation-course-setup (repo root) into  C:\Users\<you>\.claude\skills\
     Get blocky-3d-story-video from Bots & All: https://www.youtube.com/watch?v=RdjbXyLUr1k
  2. In PowerShell:
     powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\animation-course-setup\install.ps1" -CheckOnly
     then the same command without -CheckOnly to install what is missing.
  3. Manual: Roblox Studio (create.roblox.com), Studio MCP toggle,
     Blender add-on (addon.py), sign in to Claude Code.

DEMO FILES
  demo\video, demo\2d, demo\3d, demo\music   examples for parts 2-5
  demo\roblox-story   script, cast, storyboard and character sheets of "Shadows Leave At Sunset"
                      (the film itself: media\shadows.mp4, 720p)

The story-video studio itself (I:\blocky-studio, 1.7 GB) is not copied:
the blocky-3d-story-video skill builds a new one on the laptop the first time.

Rebuilding: after editing index.html, run  python build_present.py
to update present.html, which reads the lesson data from index.html.
