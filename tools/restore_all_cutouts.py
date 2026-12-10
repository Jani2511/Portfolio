import os
import numpy as np
from PIL import Image, ImageFilter

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
studio_src = os.path.join(base_dir, 'public', 'manthan_real_cutout.png')
fullbody_src = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5\manthan_cinematic_fullbody_1793198853005.jpg'

print(f"Loading studio portrait: {studio_src}")
studio_im = Image.open(studio_src).convert('RGBA')
print(f"Studio size: {studio_im.size}")

# =========================================================================
# 1. Regenerate public/fin/man.png (target size: 450x730 RGBA)
# =========================================================================
# The box in fin.json is [580, 170, 450, 730] inside a 1600x900 canvas.
# It sits in front of the glowing red "MANTHAN" wordmark.
# We want Manthan's pristine studio portrait, centered horizontally,
# positioned nicely in the upper 85%, with a soft graceful fade to 0 alpha
# at the bottom.
fin_w, fin_h = 450, 730
# Studio aspect ratio: 896 x 1200 (~0.746)
# Target aspect ratio: 450 / 730 (~0.616)
# Scale studio_im so it fits nicely
scale_fin = fin_w / studio_im.width * 1.05
new_w = int(studio_im.width * scale_fin)
new_h = int(studio_im.height * scale_fin)
resized_studio = studio_im.resize((new_w, new_h), Image.Resampling.LANCZOS)

# Create canvas 450x730 with transparent background
canvas_fin = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
# Center horizontally, place near top
offset_x = (fin_w - new_w) // 2
offset_y = 10
canvas_fin.paste(resized_studio, (offset_x, offset_y), resized_studio)

# Apply a smooth bottom vertical fade so there is no hard bottom edge
arr_fin = np.array(canvas_fin)
h_fin = fin_h
fade_start = int(h_fin * 0.70)
for y in range(fade_start, h_fin):
    factor = 1.0 - ((y - fade_start) / (h_fin - fade_start)) ** 1.5
    arr_fin[y, :, 3] = (arr_fin[y, :, 3].astype(float) * factor).astype(np.uint8)

fin_out = Image.fromarray(arr_fin)
fin_path = os.path.join(base_dir, 'public', 'fin', 'man.png')
fin_out.save(fin_path, 'PNG')
print(f"Saved pristine {fin_path} (size={fin_out.size})")

# =========================================================================
# 2. Regenerate public/years/figure.png (target size: 123x317 RGBA)
# =========================================================================
# Used in Scene 03 Chrono timeline.
yr_w, yr_h = 123, 317
scale_yr = yr_w / studio_im.width * 1.15
new_yw = int(studio_im.width * scale_yr)
new_yh = int(studio_im.height * scale_yr)
resized_yr = studio_im.resize((new_yw, new_yh), Image.Resampling.LANCZOS)

canvas_yr = Image.new('RGBA', (yr_w, yr_h), (0, 0, 0, 0))
offset_yx = (yr_w - new_yw) // 2
offset_yy = 0
canvas_yr.paste(resized_yr, (offset_yx, offset_yy), resized_yr)

# Smooth bottom fade
arr_yr = np.array(canvas_yr)
fade_start_yr = int(yr_h * 0.72)
for y in range(fade_start_yr, yr_h):
    factor = 1.0 - ((y - fade_start_yr) / (yr_h - fade_start_yr)) ** 1.4
    arr_yr[y, :, 3] = (arr_yr[y, :, 3].astype(float) * factor).astype(np.uint8)

yr_out = Image.fromarray(arr_yr)
yr_path = os.path.join(base_dir, 'public', 'years', 'figure.png')
yr_out.save(yr_path, 'PNG')
print(f"Saved pristine {yr_path} (size={yr_out.size})")

# =========================================================================
# 3. Regenerate public/projects/person.png (target size: 160x335 RGBA)
# =========================================================================
# Fullbody cutout of Manthan from manthan_cinematic_fullbody_1793198853005.jpg
if os.path.exists(fullbody_src):
    fb_im = Image.open(fullbody_src).convert('RGB')
    fb_arr = np.array(fb_im)
    # Background in fullbody_src is pure black (#000000)
    # Compute brightness / luminance to create clean alpha mask
    lum = np.max(fb_arr, axis=2)
    # Soft alpha ramp
    alpha = np.clip((lum.astype(float) - 10) / 35.0, 0.0, 1.0)
    # Feather edges with a slight smoothstep
    alpha = alpha * alpha * (3.0 - 2.0 * alpha)
    alpha = (alpha * 255).astype(np.uint8)
    
    # Bottom fade
    h_fb = fb_arr.shape[0]
    fade_start_fb = int(h_fb * 0.90)
    for y in range(fade_start_fb, h_fb):
        factor = 1.0 - ((y - fade_start_fb) / (h_fb - fade_start_fb))
        alpha[y, :] = (alpha[y, :].astype(float) * factor).astype(np.uint8)
    
    fb_rgba = Image.fromarray(np.dstack([fb_arr, alpha]))
    
    # Now resize and crop to 160x335
    p_w, p_h = 160, 335
    scale_p = p_h / fb_rgba.height * 1.02
    new_pw = int(fb_rgba.width * scale_p)
    new_ph = int(fb_rgba.height * scale_p)
    resized_p = fb_rgba.resize((new_pw, new_ph), Image.Resampling.LANCZOS)
    
    canvas_p = Image.new('RGBA', (p_w, p_h), (0, 0, 0, 0))
    offset_px = (p_w - new_pw) // 2
    offset_py = p_h - new_ph
    canvas_p.paste(resized_p, (offset_px, offset_py), resized_p)
    
    p_path = os.path.join(base_dir, 'public', 'projects', 'person.png')
    canvas_p.save(p_path, 'PNG')
    print(f"Saved pristine fullbody {p_path} (size={canvas_p.size})")
else:
    print(f"Warning: fullbody_src not found, using studio portrait for person.png")
