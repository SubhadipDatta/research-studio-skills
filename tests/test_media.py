"""Local synthetic tests only. No model, cloud or user footage."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from test_release import ROOT, module

cut = module("cut", "documentary-production")
MEDIA = all(importlib.util.find_spec(name) for name in ("av", "PIL", "numpy", "imageio_ffmpeg"))
ANIM = ROOT/"skills"/"animation-motion"


class Captions(unittest.TestCase):
    def test_cues_and_escaping(self):
        cue = dict(start=0, end=1.25, text="A < B & C")
        data = cut.captions([cue], 2)
        self.assertIn("00:00:01.250", data)
        self.assertIn("A &lt; B &amp; C", data)
        for invalid in ([cue, cue], [dict(cue, end=3)], [dict(cue, start=-1)],
                        [dict(cue, end=0.00001)], [dict(cue, end=float("nan"))]):
            with self.assertRaises(ValueError):
                cut.captions(invalid, 2)


@unittest.skipUnless(MEDIA, "Install requirements-media.txt")
class Video(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import imageio_ffmpeg
        cls.temp = TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.base = Path(cls.temp.name)
        for mode in ("chart", "surface"):
            subprocess.run([sys.executable, "-B", str(ANIM/"scripts"/"render.py"),
                            str(ANIM/"assets"/"scene.json"), "--mode", mode, "--seconds", "1",
                            "--output", str(cls.base/(mode+".mp4"))], check=True)
        exe = imageio_ffmpeg.get_ffmpeg_exe()
        subprocess.run([exe, "-nostdin", "-v", "error", "-f", "lavfi", "-i",
                        "sine=frequency=440:duration=1.2:sample_rate=48000", str(cls.base/"audio.wav")], check=True)
        subprocess.run([exe, "-nostdin", "-v", "error", "-i", str(cls.base/"chart.mp4"),
                        "-i", str(cls.base/"audio.wav"), "-c:v", "copy", "-c:a", "aac",
                        "-shortest", str(cls.base/"field.mp4")], check=True)

    def manifest(self, **overrides):
        data = dict(clips=[dict(file="field.mp4", start=0.2, end=1.0, sound=True),
                           dict(file="surface.mp4", start=0.12, end=0.92)],
                    captions=[dict(start=0, end=1.2, text="Synthetic audio")], narration="audio.wav")
        data.update(overrides)
        file = self.base/"edit.json"
        file.write_text(json.dumps(data), encoding="utf-8")
        return file

    def test_render_and_assembly(self):
        import av
        import numpy as np
        out = self.base/"result"
        path = self.manifest()
        cut.render(path, out)
        with av.open(str(out/"preview.mp4")) as v:
            self.assertEqual(v.streams.video[0].average_rate, 25)
            self.assertEqual(v.streams.audio[0].codec_context.sample_rate, 48000)
            self.assertEqual(sum(1 for _ in v.decode(video=0)), 40)
        with av.open(str(out/"preview.mp4")) as v:
            self.assertGreater(max(np.max(abs(f.to_ndarray())) for f in v.decode(audio=0)), .01)
        self.assertTrue((out/"captions.vtt").exists())
        timeline = json.loads((out/"timeline.json").read_text())
        self.assertEqual(timeline["clips"][1]["timeline"], 0.8)
        with self.assertRaises(FileExistsError):
            cut.render(path, out)

    def test_both_modes_have_motion(self):
        import av
        for mode in ("chart", "surface"):
            self.assertTrue((self.base/(mode+".png")).is_file())
            with av.open(str(self.base/(mode+".mp4"))) as v:
                frames = [f.to_image().resize((80,45)).tobytes() for f in v.decode(video=0)]
                self.assertEqual(len(frames), 25)
                self.assertNotEqual(frames[0], frames[10])

    def test_invalid_edits(self):
        c = dict(file="chart.mp4", start=0, end=1)
        for case in (dict(c, file="../other.mp4"), dict(c, end=2), dict(c, start=1),
                     dict(c, sound=True), dict(c, start=float("inf"))):
            with self.assertRaises(ValueError):
                cut.inspect(self.manifest(clips=[case], silent=True, narration=None, captions=[]))
        with self.assertRaisesRegex(ValueError, "Narration too long"):
            cut.inspect(self.manifest(clips=[c], captions=[]))
        with self.assertRaisesRegex(ValueError, "Provide sound"):
            cut.inspect(self.manifest(clips=[c], narration=None, captions=[]))
        self.assertEqual(cut.inspect(self.manifest(clips=[c], narration=None,
                                                   captions=[], silent=True))[0]["duration"], 1)
