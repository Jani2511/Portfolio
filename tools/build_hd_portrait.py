"""
Generate pristine, ultra-HD, color-accurate portraits for Manthan Jani:
1. public/tools/figure.png (for Scene 02 Cybernetic Center Stage)
2. public/manthan_real_cutout.png (for Resume/Dossier Modal)
Zero red artifacts, zero thresholding, zero holes in beard/hair, natural executive studio lighting.
"""

from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import os

ROOT = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio"
SRC_PATH = r"C:\Users\Administrator\Desktop\brutalist_3d_portfolio\public\manthan-executive.jpg"

img = Image.open(SRC_PATH).convert("RGB")
w, h = img.size

# Outer smooth feathered vignette
mask = Image.new("L", (w, h), 0)
draw = ImageDraw.Draw(mask)

# Fill core area covering head, beard, shoulders, and chest 100% solid
pad_x = 12
pad_top = 10
pad_bottom = 25
draw.rounded_rectangle([pad_x, pad_top, w - pad_x, h - pad_bottom], radius=45, fill=255)

# Soft Gaussian feather on outer boundary
feathered = mask.filter(ImageFilter.GaussianBlur(16))

# Smooth Hermite bottom dissolve in last 20%
fade_h = int(h * 0.22)
arr = np.array(feathered, dtype=np.float32)
for y in range(h - fade_h, h):
    factor = 1.0 - ((y - (h - fade_h)) / fade_h)
    factor = factor * factor * (3 - 2 * factor)
    arr[y, :] *= factor

final_mask = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="L")

rgba = img.copy()
rgba.putalpha(final_mask)

# 1. Save to public/tools/figure.png (700x937 for crisp Retina display)
target_w = 700
target_h = int(target_w * (h / w))
tools_fig = rgba.resize((target_w, target_h), Image.Resampling.LANCZOS)
tools_path = os.path.join(ROOT, "public", "tools", "figure.png")
tools_fig.save(tools_path, "PNG", optimize=True)
print("Saved pristine figure.png to", tools_path)

# 2. Save to public/manthan_real_cutout.png
cutout_path = os.path.join(ROOT, "public", "manthan_real_cutout.png")
rgba.save(cutout_path, "PNG", optimize=True)
print("Saved pristine manthan_real_cutout.png to", cutout_path)
