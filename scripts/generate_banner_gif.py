from pathlib import Path
import math
import io

import cairosvg
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "docs/assets/kubeops-banner.svg"
OUT = ROOT / "docs/assets/kubeops-banner.gif"
WIDTH, HEIGHT = 1600, 520
FRAME_COUNT = 36
FRAME_MS = 90

png = cairosvg.svg2png(url=str(SVG), output_width=WIDTH, output_height=HEIGHT)
base = Image.open(io.BytesIO(png)).convert("RGBA")

# Coordinates follow the topology paths in the existing SVG banner.
routes = [
    ([(1210, 223), (1210, 249), (1210, 326), (1065, 326), (1065, 348)], 0.00, (90, 235, 255)),
    ([(1210, 223), (1210, 249), (1210, 326), (1355, 326), (1355, 348)], 0.50, (173, 151, 255)),
    ([(1065, 407), (1065, 416), (1355, 416), (1355, 407)], 0.25, (105, 245, 210)),
]

def point_on_path(points, progress):
    lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
    total = sum(lengths)
    distance = (progress % 1.0) * total
    for a, b, length in zip(points, points[1:], lengths):
        if distance <= length:
            t = distance / max(length, 1e-9)
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        distance -= length
    return points[-1]

frames = []
for frame_no in range(FRAME_COUNT):
    phase = frame_no / FRAME_COUNT
    canvas = base.copy()

    # Soft cluster halo pulses independently of the moving traffic packets.
    pulse = (math.sin(phase * math.tau) + 1) / 2
    glow = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    alpha = int(24 + 48 * pulse)
    gd.rounded_rectangle((1086, 247, 1334, 305), radius=15,
                         outline=(83, 218, 255, alpha), width=3)
    glow = glow.filter(ImageFilter.GaussianBlur(9))
    canvas = Image.alpha_composite(canvas, glow)

    # Multiple packets travel along the ingress, workload and observability links.
    for points, offset, rgb in routes:
        for trail in range(3):
            p = (phase * 0.85 + offset + trail * 0.13) % 1.0
            x, y = point_on_path(points, p)
            radius = 7 if trail == 0 else 4
            opacity = 255 if trail == 0 else 125
            packet = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
            pd = ImageDraw.Draw(packet)
            pd.ellipse((x-radius*2, y-radius*2, x+radius*2, y+radius*2),
                       fill=(*rgb, 45 if trail == 0 else 20))
            packet = packet.filter(ImageFilter.GaussianBlur(7))
            canvas = Image.alpha_composite(canvas, packet)
            d = ImageDraw.Draw(canvas)
            d.ellipse((x-radius, y-radius, x+radius, y+radius),
                      fill=(*rgb, opacity), outline=(235, 250, 255, 220), width=1)

    frames.append(canvas.convert("RGB"))

OUT.parent.mkdir(parents=True, exist_ok=True)
frames[0].save(
    OUT,
    save_all=True,
    append_images=frames[1:],
    duration=FRAME_MS,
    loop=0,
    optimize=True,
    disposal=2,
)
print(f"Created {OUT} ({OUT.stat().st_size:,} bytes, {FRAME_COUNT} frames)")
