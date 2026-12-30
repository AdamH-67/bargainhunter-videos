# 3D animation source

Characters and engine: `world.js`. Story shots: `story.js`. Sound: `audio.py`.
Needs Node, Playwright with Chromium, Python with numpy, and ffmpeg.

    npm install
    node render.js g1        # makes g1.mp4 (several minutes)
    node render.js g1 sheet  # makes a quick preview image

If Playwright is installed globally, first run: export NODE_PATH=$(npm root -g)

Font: Poppins (OFL).
