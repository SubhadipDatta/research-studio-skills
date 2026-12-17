"""Render a chart reveal or an orthographically projected rotating triangular mesh."""
import argparse
import json
import math
from pathlib import Path
import tempfile

import imageio_ffmpeg as ff
import numpy as np
from PIL import Image, ImageDraw, ImageFont

INK, PAPER, TEAL, RUST = "#143748", "#f7f5ed", "#087672", "#b94b26"


def font(size):
    return ImageFont.load_default(size=size)


def title(draw, x, y, value, size, fill=INK, width=1150):
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError("Use a short, printable text label")
    face = font(size)
    if draw.textlength(value, font=face) > width:
        raise ValueError("Shorten the label to fit")
    draw.text((x, y), value, font=face, fill=fill)


def canvas(data, mode):
    image = Image.new("RGB", (1280, 720), PAPER)
    d = ImageDraw.Draw(image)
    d.rectangle((55, 42, 63, 120), fill=TEAL)
    title(d, 85, 40, data["title"], 43, width=1100)
    title(d, 86, 97, data["unit"], 22, TEAL, 820)
    title(d, 64, 652, data["source"], 18, INK, 610)
    label = "EQUAL INTERVALS   /   GAPS LEFT OPEN" if mode == "chart" else "RELATIVE HEIGHT   /   ORTHOGRAPHIC VIEW"
    title(d, 695, 652, label, 18, RUST, 550)
    d.line((60, 630, 1220, 630), fill="#91aba9", width=2)
    return image


def chart(data, t):
    image = canvas(data, "chart")
    d = ImageDraw.Draw(image)
    series = data["samples"]
    if not isinstance(series, list) or not 2 <= len(series) <= 120:
        raise ValueError("Supply 2 to 120 equally spaced samples")
    valid = [v for v in series if v is not None]
    if not valid or any(type(v) not in (int, float) or not math.isfinite(v) for v in valid):
        raise ValueError("Expected finite observations or null gaps")
    low, high = min(valid), max(valid)
    margin = (high-low)*0.12 or max(1, abs(high)*0.1)
    low, high = low-margin, high+margin
    for i in range(5):
        y = 175+95*i
        d.line((180, y, 1190, y), fill="#c2d0c9", width=2)
        title(d, 62, y-10, f"{high-i*(high-low)/4:.3g}", 19, width=110)
    prev = None
    for i, v in enumerate(series):
        x = round(180+i*1010/(len(series)-1))
        if i % math.ceil(len(series)/12) == 0:
            title(d, x-4, 575, str(i+1), 18)
        if i > t*(len(series)-1):
            break
        if v is None:
            prev = None
            continue
        y = round(175+380*(high-v)/(high-low))
        if prev:
            d.line((*prev, x, y), fill=TEAL, width=5)
        d.ellipse((x-6, y-6, x+6, y+6), fill=RUST)
        prev = (x, y)
    title(d, 64, 575, "Sample", 17)
    return image


def surface(data, t):
    image = canvas(data, "surface")
    d = ImageDraw.Draw(image)
    z = np.asarray(data["grid"], dtype=float)
    if z.ndim != 2 or min(z.shape)<2 or max(z.shape)>48 or not np.isfinite(z).all():
        raise ValueError("Expected a finite rectangular grid with 2 to 48 rows and columns")
    h, w = z.shape
    y, x = np.indices(z.shape, dtype=float)
    x, y = (x-(w-1)/2)/max(w-1,h-1), (y-(h-1)/2)/max(w-1,h-1)
    lo, hi = z.min(), z.max()
    z = (z-lo)/(hi-lo if hi>lo else 1)
    height = (z-0.5)*0.34
    angle = 0.35+2*math.pi*t
    u = math.cos(angle)*x-math.sin(angle)*y
    depth = math.sin(angle)*x+math.cos(angle)*y
    px, py = 550+495*u, 390+495*(0.43*depth-0.903*height)
    xyz = np.stack((x,y,height),axis=-1)
    faces = []
    for i in range(h-1):
        for j in range(w-1):
            a,b,c,e = (i,j),(i,j+1),(i+1,j+1),(i+1,j)
            for tri in ((a,b,c),(a,c,e)):
                p,q,r = tri
                normal = np.cross(xyz[q]-xyz[p], xyz[r]-xyz[p])
                light = max(0, float(normal@[-0.35,-0.38,0.85])/np.linalg.norm(normal))
                k = sum(z[v] for v in tri)/3
                base = (1-k)*np.array([18,98,120])+k*np.array([246,196,101])
                color = tuple(int(v) for v in base*(0.66+0.34*light))
                faces.append((sum(depth[v] for v in tri),[(float(px[v]),float(py[v])) for v in tri],color))
    for _, points, color in sorted(faces, key=lambda f:f[0]):
        d.polygon(points, fill=color, outline="#305c65")
    title(d, 965, 275, "Grid maximum", 18, TEAL)
    title(d, 965, 304, f"{hi:.4g}", 34, width=245)
    title(d, 965, 388, "Grid minimum", 18, TEAL)
    title(d, 965, 417, f"{lo:.4g}", 34, width=245)
    return image


def render(scene, mode, out, seconds):
    if not 1 <= seconds <= 60 or out.suffix.lower() != ".mp4":
        raise ValueError("Use 1 to 60 seconds and an MP4 output")
    still = out.with_suffix(".png")
    if out.exists() or still.exists():
        raise FileExistsError("Choose fresh MP4 and PNG paths")
    data = json.loads(scene.read_text(encoding="utf-8-sig"))
    count = seconds*25
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        movie = Path(tmp)/"preview.mp4"
        image = Path(tmp)/"preview.png"
        writer = ff.write_frames(str(movie), (1280,720), fps=25, codec="libx264",
                                 output_params=["-preset","veryfast","-movflags","+faststart"])
        writer.send(None)
        try:
            for i in range(count):
                frame = chart(data, min(1, i/(count*.8))) if mode=="chart" else surface(data, i/count)
                if i == (count-1 if mode=="chart" else 0):
                    frame.save(image)
                writer.send(frame.tobytes())
        finally:
            writer.close()
        if ff.count_frames_and_secs(str(movie))[0] != count:
            raise ValueError("Incomplete render")
        with out.open("xb") as f:
            f.write(movie.read_bytes())
        with still.open("xb") as f:
            f.write(image.read_bytes())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("scene", type=Path)
    p.add_argument("--mode", choices=["chart","surface"], required=True)
    p.add_argument("--seconds", type=int, default=6)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    render(a.scene, a.mode, a.output, a.seconds)
