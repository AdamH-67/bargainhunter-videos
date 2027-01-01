# Song stories

Source for `song-story-yesterday.mp4`. Edit `lines.txt` (id | spoken line | pause after) and the shots in `story.js`.

1. `python vo.py say` makes the narration (Kokoro v1.0 through sherpa-onnx, preset voice "af_heart"; the model path is at the top of `vo.py`).
2. `python vo.py align` times each word for the captions (faster-whisper).
3. `npm i`, then `node render.js sheet` makes a preview image of every shot.
4. `python mix.py` makes the music, effects and final sound.
5. `node render.js full` renders the video.

The voice is AI-generated and the background music is original. No Beatles recording, melody or lyrics are used.
Fonts: Archivo Black (OFL) and Permanent Marker (Apache 2.0).

Facts checked against:
- https://en.wikipedia.org/wiki/Yesterday_(song)
- https://www.biography.com/musicians/paul-mccartney-the-beatles-yesterday-dream
- https://www.nbcwashington.com/entertainment/entertainment-news/paul-mccartney-yesterday-lyrics/3552910/
