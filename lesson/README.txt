AI AGENTS FOR VIDEO & ANIMATION - teaching folder
==================================================

Copy this whole folder to the laptop. Keep the folder structure.

TO TEACH
  LESSON.md         The whole lesson in Arabic: skills, tools and links, rules, and each part
                    with its idea, prompts, commands, checks and exercises. GitHub shows it as a page.
                    Videos and music for each part are in the media folder.
  lesson.pdf        Printable version of the lesson.

SET UP THE LAPTOP (once)
  1. Copy ..\skills\animation-course-setup (repo root) into  C:\Users\<you>\.claude\skills\
     Get blocky-3d-story-video (Bots & All) from Google Drive: https://drive.google.com/file/d/1bcdeCoJg6jEf2WQVgZQWqNUSmL-8uYmR/view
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
