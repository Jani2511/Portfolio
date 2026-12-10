import os
import numpy as np
from PIL import Image

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
studio_src = os.path.join(base_dir, 'public', 'manthan_real_cutout.png')
studio_im = Image.open(studio_src).convert('RGBA')

fin_w, fin_h = 450, 730
scale_fin = fin_w / studio_im.width * 1.05
new_w = int(studio_im.width * scale_fin)
new_h = int(studio_im.height * scale_fin)
resized_studio = studio_im.resize((new_w, new_h), Image.Resampling.LANCZOS)

canvas_fin = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
offset_x = (fin_w - new_w) // 2
offset_y = 10
canvas_fin.paste(resized_studio, (offset_x, offset_y), resized_studio)

arr_fin = np.array(canvas_fin, dtype=float)

# Create a smooth elliptical vignette mask for alpha
# Center of head is around (fin_w // 2, 220)
cx = fin_w / 2.0
cy = 280.0
rx = fin_w * 0.48
ry = fin_h * 0.52

Y, X = np.ogrid[:fin_h, :fin_w]
dist = np.sqrt(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2)

# Vignette factor: 1.0 inside dist <= 0.75, smoothly fades to 0 at dist >= 1.0
vignette = np.clip((1.0 - dist) / 0.25, 0.0, 1.0)
vignette = vignette * vignette * (3.0 - 2.0 * vignette)

# Also ensure bottom fades gracefully below y = 480
bottom_fade = np.ones((fin_h, fin_w))
for y in range(460, fin_h):
    factor = 1.0 - ((y - 460) / (fin_h - 460)) ** 1.3
    bottom_fade[y, :] = max(0.0, factor)

# Also ensure top edge (y < 40) is completely soft
top_fade = np.ones((fin_h, fin_w))
for y in range(0, 40):
    factor = (y / 40.0) ** 1.2
    top_fade[y, :] = factor

combined_mask = vignette * bottom_fade * top_fade
arr_fin[:, :, 3] = np.clip(arr_fin[:, :, 3] * combined_mask, 0, 255)

fin_out = Image.fromarray(arr_fin.astype(np.uint8))
fin_path = os.path.join(base_dir, 'public', 'fin', 'man.png')
fin_out.save(fin_path, 'PNG')
print("Successfully generated seamless soft-feathered man.png")
