# Research films, graphic design and animation

## Start from a brief

> Turn the interviews and pond footage in this project into a two-minute documentary for municipal planners. Keep the participants anonymous. Use my recorded voice-over, animate the temperature series without filling missing months and make a matching A3 poster. Give me a plan and identify missing permissions before editing.

In **Plan**, expect a treatment, shot list, timing, proposed evidence, risks and missing inputs. In **Build**, authorize only the files and actions the project needs. Request a short review cut first. In OpenCode check completed skill calls. Explicitly name a missing workflow if needed. Other clients can follow the same Markdown, subject to their own tools and permissions.

| Stage | Guidance | Acceptance check |
|---|---|---|
| Research and filming | [Production](../skills/documentary-production/references/production.md) | Shot IDs connect interviews, claims, releases, restrictions and source timecodes. |
| Poster, artwork and title cards | [Graphic design](../skills/design-visualization/references/graphic-design.md) | Match the brief, compare different layouts, verify legibility and supply editable sources. |
| Storyboard, movement and VFX | [Animation](../skills/animation-motion/references/animation.md) | Label simulations, check scales, timing, frame continuity, gaps and uncertainty. |
| Edit and narration | [Documentary production](../skills/documentary-production/SKILL.md) | Verify wording against recordings, preserve speaker meaning, listen for clipping and confirm subtitle timing. |
| Delivery | [Scientific review](../skills/scientific-review/SKILL.md) | Trace factual statements to sources, check every shot for privacy, review the entire film and get release approval. |

Keep the original recordings untouched. For sensitive projects, local encoding alone does not keep a remote model from receiving text, filenames or tool output. Use anonymized copies and limit model access accordingly. No voice cloning, transcription service, video editor or cloud account comes with this package.

## Local example using synthetic data

From the checkout, create a Python 3.11+ virtual environment. Activate it using the command for your shell and install [media dependencies](../requirements-media.txt) in that environment. The installer copies the skills only. FFmpeg must support H.264 via libx264 and AAC. The Python package can supply a local executable on supported platforms.

```sh
python -m venv .venv
# PowerShell
.\.venv\Scripts\Activate.ps1
# macOS or Linux shells instead
# source .venv/bin/activate
python -m pip install -r requirements-media.txt
python -c "from pathlib import Path; Path('runs').mkdir(exist_ok=True)"
python skills/animation-motion/scripts/render.py skills/animation-motion/assets/scene.json --mode chart --output runs/chart.mp4
python skills/animation-motion/scripts/render.py skills/animation-motion/assets/scene.json --mode surface --output runs/surface.mp4
python -c "from pathlib import Path; Path('runs/edit.json').open('xb').write(Path('examples/media/edit.json').read_bytes())"
python skills/documentary-production/scripts/cut.py runs/edit.json --inspect
python skills/documentary-production/scripts/cut.py runs/edit.json --output runs/review
```

For a shared OpenCode installation you may instead create the environment at `~/.local/share/research-studio/media-venv` outside the skills folder. Use its `Scripts/python.exe` on Windows or `bin/python` on Unix in place of `python` for the install and example commands. The skills describe this fallback location. Recreate the environment if its base Python is removed after a host update.

Use fresh paths for the example, including the edit list. Each animation yields six seconds of silent video and a PNG. The [example edit](../examples/media/edit.json) assembles an eight-second silent cut, timeline and separate WebVTT captions. Select the VTT in your player. For voice-over, place an authorized recording called `voice.wav` next to the edit list, replace `"silent": true` with `"narration": "voice.wav"`, and update the captions against the recording. Inspect again and use a fresh output directory. The track starts at time zero and must fit the edit. Record lead-in silence if needed.

## Working with real sources

- [render.py](../skills/animation-motion/scripts/render.py) accepts a [scene](../skills/animation-motion/assets/scene.json) with short title, source and unit labels. Chart mode uses 2–120 equally spaced observations and JSON null for missing values. Surface mode projects and rotates a finite 2–48 by 2–48 grid of relative heights. Both modes accept integer `--seconds` from 1 to 60. Inspect glyphs and labels. This mesh has no geographic calibration or physical simulation. Use a dedicated renderer for more complex 2D, rigged 3D or compositing work.
- [cut.py](../skills/documentary-production/scripts/cut.py) reads a [manifest](../skills/documentary-production/assets/edit.json) with 1–30 MP4 or MOV clips below its folder. Give source in/out times in seconds and caption times relative to the final timeline. Retain camera sound with `"sound": true` per clip. With narration the selected location audio is attenuated throughout. Check the mix by ear. Use a separate editor for dynamic ducking or multiple dialogue tracks.
- The preview uses straight cuts, 1280 × 720 at 25 fps and 48 kHz stereo AAC. Clip lengths round to frames. Use square-pixel SDR sources with synchronized tracks. Conform variable-rate, HDR, anamorphic, rotated or unusual footage first. The helper checks duration and audio stream presence. It cannot assess consent, identify sensitive details, guarantee lip sync, verify captions against speech or certify broadcast compliance.
- Fix invalid paths, missing streams, invalid time ranges, overlapping captions or excess narration before retrying. Existing preview destinations are rejected. Preserve the manifest and source ledger. Review every frame transition, listen on headphones and speakers and provide a transcript and accessible alternative.

See [test results](BENCHMARKS.md) for the distinction between rendered examples, model routing and untested production tools.
