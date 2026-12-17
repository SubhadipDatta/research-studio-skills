# From fieldwork to a review cut

## Before filming

Write a one-sentence premise, a provisional conclusion that evidence might overturn and the intended audience response. Make a call sheet with access, consent, participants, locations, weather alternatives, crew roles, safety constraints and backup plan. Record interview consent for the intended use and check any restrictions on reuse or translation.

For each sequence plan an establishing view, medium action, close detail, reaction, transition and room tone. Maintain screen direction and eyelines. Use manual exposure and white balance where practical, check flicker under local lighting, and test wind protection and headphone monitoring. Slate separate sound and check drift on long takes. Keep redundant verified copies before clearing media. Do not stage research outcomes.

## Paper edit and voice-over

Use a table like this. Times below are illustrative.

| Timeline | Source interval | Picture | Audio | Evidence and review |
|---|---|---|---|---|
| 0–4 s | A 12–16 s | Context view of water | Natural ambience | Site release and location checked |
| 4–9 s | B 3–8 s | Instrument close-up | Narrator defines surface temperature | Confirm instrument and unit |
| 9–14 s | Graphic G | Measured quantity and uncertainty | State one limitation | Link source row and label as illustration |

Check cuts against source timecodes. Keep observational footage and reconstruction visually distinguishable. Do not combine nonconsecutive quotes into a new claim. Keep speaker, recorded text, edited transcript, translated text, timing and changes together. Obtain pronunciation for names and place names. Read aloud, time the actual recording and revise. Prefer silence over rushed explanation. Log conflicts between what the narrator says and what the picture demonstrates.

Keep dialogue, narration, location sound and music on separate tracks. Remove distracting noise conservatively. Preserve natural pauses and meaningful background events. Duck accompanying audio under dialogue. Check phase, clipping, headphone and phone intelligibility, loudness and true peak against the target platform. Review complete captions for speaker changes, meaningful sounds, timing and readable line breaks. Provide a transcript and describe essential visual evidence for listeners who cannot see it.

## Local helper

Use Python 3.11+, PyAV and FFmpeg with libx264 and AAC. A local FFmpeg binary on PATH or imageio-ffmpeg is supported. Copy the JSON example beside your authorized source files. Use forward-slash relative paths inside the project. In Build run:

```sh
python scripts/cut.py project/edit.json --inspect
python scripts/cut.py project/edit.json --output project/review
```

Inspection checks headers and timing. Review the source content separately. Times are seconds from the start of each source. Each clip uses start inclusive and end exclusive. The narration is a continuous track starting at timeline zero. Clips default to muted location sound. Set sound to true to retain it at reduced gain alongside narration. Without narration selected sound plays at normal gain. The helper refuses a wholly silent edit unless silent is explicitly true. Supply captions in timeline seconds. It writes a sidecar WebVTT file when cues exist. It neither generates speech nor transcribes it.

The preview uses straight cuts, the first picture and optional first audio stream of each input, padded 1280×720 at 25 fps, H.264 video and 48 kHz stereo AAC. Use ordinary local SDR MP4 or MOV footage with synchronized streams. Conform unusual timestamps, HDR, rotation and variable-rate inputs and check sync in a dedicated editor first. The preview uses fixed gains and a limiter. Listen before approval. Keep music, noise reduction, final grading, complex transitions and platform mastering in the editorial project.

## Delivery checks

Inspect early, middle and final frames and both sides of every cut. Play the full output with and without sound. Compare timeline duration, frame count, aspect ratio, color, dialogue sync, audio channels, captions, sources, permissions and on-screen spellings. For different aspect ratios recompose safe areas rather than blindly cropping the master. Retain the source project, edit list, versions, checksum, transcript, captions and cue sheet. Document what still needs review.
