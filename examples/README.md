# Examples — two shipped NYXON projects

Real projects, kept as study material for bigger pieces. They are NYXON-branded and their build scripts contain
the absolute paths of the machine they were made on — read them for structure, don't run them as-is.

| Folder | What | Learn from it |
|---|---|---|
| `nyxon-expo-story/` | 15 s 9:16 Instagram story for an expo visit: logo, date/time/place cards, live footage, CTA | `story.template.html` (scene clock, glass cards, Persian layout), `build_story.py` (fill a template from data), `synth_bgm.py` (music with hits on scene changes) |
| `nyxon-booth-loop/` | 90 s 16:9 seamless loop for a booth TV: logo, products with live website/WebGL captures, a 10-cover carousel, contact HUD | `booth.template.html` (8 scenes, persistent HUD, loop seam), `build_booth.py` (scenes from a data list), `synth_booth.py` (loopable music) |

To make something similar for any brand: `bash scripts/new-project.sh <dir> landscape <brand>` and grow the template
scene by scene, or copy an example into a new folder and replace the paths, texts and media.
