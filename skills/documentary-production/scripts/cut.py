"""Inspect a local edit list and make a narrated SDR review cut. Never overwrite media."""
import argparse
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile


def number(value):
    if type(value) not in (float, int) or not math.isfinite(value):
        raise ValueError("Expected finite numeric seconds")
    return float(value)


def stamp(seconds):
    minutes, rest = divmod(round(seconds*1000), 60000)
    h, m = divmod(minutes, 60)
    return f"{h:02}:{m:02}:{rest//1000:02}.{rest%1000:03}"


def captions(cues, total):
    lines = ["WEBVTT", ""]
    previous = 0
    for cue in cues:
        start, end = number(cue["start"]), number(cue["end"])
        text = cue["text"]
        if not previous <= start < end <= total or stamp(start) == stamp(end):
            raise ValueError("Caption overlap, empty cue or outside edit")
        if not isinstance(text, str) or not text.strip() or "-->" in text:
            raise ValueError("Expected plain caption text")
        text = " ".join(text.split()).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        lines.extend([stamp(start)+" --> "+stamp(end), text, ""])
        previous = end
    return "\n".join(lines)+"\n"


def media(root, filename, kind):
    """Only open local project assets in explicitly supported demuxers."""
    import av
    rel = Path(filename)
    if rel.is_absolute() or rel.drive or ":" in filename or ".." in rel.parts:
        raise ValueError("Use a project-relative media path")
    path = (root/rel).resolve(strict=True)
    allowed = {".mp4": "mov", ".mov": "mov"} if kind == "video" else {".wav": "wav"}
    if not path.is_relative_to(root) or not path.is_file() or path.suffix.lower() not in allowed:
        raise ValueError("Unsupported or external asset")
    with av.open(str(path), format=allowed[path.suffix.lower()],
                 options={"protocol_whitelist": "file"}) as container:
        streams = getattr(container.streams, kind)
        if not streams or not streams[0].duration:
            raise ValueError("Missing stream or duration. Conform media first.")
        track = streams[0]
        info = dict(file=rel.as_posix(), duration=float(track.duration*track.time_base),
                    audio=bool(container.streams.audio))
        if kind == "video":
            info.update(width=track.codec_context.width, height=track.codec_context.height, fps=str(track.average_rate))
        return info


def inspect(path):
    root = path.resolve().parent
    doc = json.loads(path.read_text(encoding="utf-8-sig"))
    clips = doc["clips"]
    if not 1 <= len(clips) <= 30:
        raise ValueError("Use 1 to 30 clips per preview")
    cuts, frames = [], 0
    for shot in clips:
        meta = media(root, shot["file"], "video")
        a, b = number(shot["start"]), number(shot["end"])
        n = round((b-a)*25)
        if not 0 <= a < b <= meta["duration"]+1e-6 or n < 1:
            raise ValueError("Invalid clip interval")
        sound = shot.get("sound", False)
        if type(sound) is not bool or (sound and not meta["audio"]):
            raise ValueError("Invalid sound selection or missing stream")
        cuts.append(dict(**meta, start=a, end=b, frames=n, sound=sound, timeline=frames/25))
        frames += n
    total = frames/25
    voice = media(root, doc["narration"], "audio") if doc.get("narration") else None
    if voice and voice["duration"] > total+0.001:
        raise ValueError("Narration too long for the edit")
    if not voice and not any(c["sound"] for c in cuts) and doc.get("silent") is not True:
        raise ValueError("Provide sound, narration or explicit silent=true")
    vtt = captions(doc.get("captions", []), total)
    return dict(clips=cuts, duration=total, narration=voice), vtt


def render(path, destination):
    report, vtt = inspect(path)
    if destination.exists():
        raise FileExistsError(destination)
    exe = shutil.which("ffmpeg")
    if not exe:
        from imageio_ffmpeg import get_ffmpeg_exe
        exe = get_ffmpeg_exe()
    root = path.resolve().parent
    args = [exe, "-nostdin", "-hide_banner", "-loglevel", "error", "-n"]
    graphs, pairs = [], []
    fmt = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    for i, c in enumerate(report["clips"]):
        args += ["-protocol_whitelist", "file", "-f", "mov", "-ss", str(c["start"]),
                 "-t", str(c["end"]-c["start"]), "-i", str(root/c["file"])]
        length = c["frames"]/25
        graphs.append(f"[{i}:v:0]setpts=PTS-STARTPTS,fps=25,scale=1280:720:force_original_aspect_ratio=decrease:"
                      f"force_divisible_by=2,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p,"
                      f"tpad=stop_mode=clone:stop_duration=0.08,trim=end_frame={c['frames']}[v{i}]")
        audio = f"[{i}:a:0]asetpts=PTS-STARTPTS,{fmt},apad" if c["sound"] else "anullsrc=r=48000:cl=stereo"
        graphs.append(f"{audio},atrim=duration={length}[a{i}]")
        pairs.append(f"[v{i}][a{i}]")
    n = len(pairs)
    graphs.append("".join(pairs)+f"concat=n={n}:v=1:a=1[v][bed]")
    if report["narration"]:
        args += ["-protocol_whitelist", "file", "-f", "wav", "-i", str(root/report["narration"]["file"])]
        graphs += [f"[{n}:a:0]{fmt},apad,atrim=duration={report['duration']}[vo]",
                   "[bed]volume=0.22[quiet]", "[quiet][vo]amix=inputs=2:normalize=0,"
                   "alimiter=limit=0.94:level=0:latency=1[out]"]
    else:
        graphs.append("[bed]anull[out]")
    args += ["-filter_complex", ";".join(graphs), "-map", "[v]", "-map", "[out]",
             "-map_metadata", "-1", "-map_chapters", "-1", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart"]
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        stage = Path(temp)/"review"
        stage.mkdir()
        movie = stage/"preview.mp4"
        subprocess.run(args+[str(movie)], check=True, timeout=1800)
        meta = media(stage, movie.name, "video")
        if abs(meta["duration"]-report["duration"]) > 0.041 or not meta["audio"]:
            raise ValueError("Export failed duration or audio validation")
        (stage/"timeline.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        if vtt.strip() != "WEBVTT":
            (stage/"captions.vtt").write_text(vtt, encoding="utf-8")
        stage.rename(destination)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest", type=Path)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--inspect", action="store_true")
    a = p.parse_args()
    if a.inspect:
        print(json.dumps(inspect(a.manifest)[0], indent=2))
    else:
        render(a.manifest, a.output)
