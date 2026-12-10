import os
import numpy as np
from PIL import Image

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
studio_src = os.path.join(base_dir, 'public', 'manthan_real_cutout.png')

studio_im = Image.open(studio_src).convert('RGBA')

p_w, p_h = 160, 335
scale_p = p_w / studio_im.width * 1.15
new_pw = int(studio_im.width * scale_p)
new_ph = int(studio_im.height * scale_p)
resized_p = studio_im.resize((new_pw, new_ph), Image.Resampling.LANCZOS)

canvas_p = Image.new('RGBA', (p_w, p_h), (0, 0, 0, 0))
offset_px = (p_w - new_pw) // 2
offset_py = 5
canvas_p.paste(resized_p, (offset_px, offset_py), resized_p)

# Smooth bottom fade
arr_p = np.array(canvas_p)
fade_start_p = int(p_h * 0.72)
for y in range(fade_start_p, p_h):
    factor = 1.0 - ((y - fade_start_p) / (p_h - fade_start_p)) ** 1.4
    arr_p[y, :, 3] = (arr_p[y, :, 3].astype(float) * factor).astype(np.uint8)

p_out = Image.fromarray(arr_p)
p_path = os.path.join(base_dir, 'public', 'projects', 'person.png')
p_out.save(p_path, 'PNG')
print(f"Saved pristine {p_path} (size={p_out.size})")
