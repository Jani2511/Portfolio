import os
from PIL import Image, ImageFilter
import numpy as np

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
brain_dir = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5'

src_path = os.path.join(brain_dir, 'manthan_3d_avatar_crossed_arms_v3_1793227338290.jpg')
img = Image.open(src_path)
arr = np.array(img)
h, w, c = arr.shape
print(f"Loaded 3D avatar image: {w}x{h}")

mask = np.zeros((h, w), dtype=np.uint8)

# Find top of head
top_y = None
for y in range(h):
    row_max = arr[y].max(axis=1)
    brights = np.where(row_max > 12)[0]
    if len(brights) > 10:
        top_y = y
        break

print(f"Top of head at y={top_y}")

# Row-by-row solid silhouette tracing
for y in range(top_y, h):
    row_max = arr[y].max(axis=1)
    brights = np.where(row_max > 8)[0]
    if len(brights) > 0:
        x0 = brights[0]
        x1 = brights[-1]
        mask[y, x0:x1+1] = 255

# Anti-aliased soft edge
mask_img = Image.fromarray(mask, mode='L')
mask_soft = mask_img.filter(ImageFilter.GaussianBlur(radius=1.2))
mask_arr = np.array(mask_soft, dtype=np.float32)

# Gentle bottom fade in lowest 6%
fade_start = int(h * 0.94)
for y in range(fade_start, h):
    factor = 1.0 - ((y - fade_start) / (h - fade_start)) ** 1.3
    mask_arr[y, :] *= factor

final_alpha = np.clip(mask_arr, 0, 255).astype(np.uint8)

# Check elbows and hands (y ~ 700-1100)
elbow_patch = final_alpha[750:1100, :]
elbow_nz = np.where(elbow_patch.max(axis=0) > 10)[0]
if len(elbow_nz) > 0:
    print(f"Elbows/hands region: non-zero width = {elbow_nz[-1] - elbow_nz[0]}")
print(f"Center chest alpha = {final_alpha[int(h*0.5), w//2]} (MUST BE 255)")
print(f"Watch/wrist alpha = {final_alpha[int(h*0.75), int(w*0.35)]} (MUST BE 255)")

rgba = np.dstack([arr, final_alpha])
rgba_img = Image.fromarray(rgba, mode='RGBA')

# Target: public/tools/figure.png (700 x 937)
target_w, target_h = 700, 937
scale = min((target_w * 0.96) / w, (target_h * 0.98) / h)
new_w = int(w * scale)
new_h = int(h * scale)
resized = rgba_img.resize((new_w, new_h), Image.Resampling.LANCZOS)

canvas = Image.new('RGBA', (target_w, target_h), (0, 0, 0, 0))
offset_x = (target_w - new_w) // 2
offset_y = (target_h - new_h) // 2
canvas.paste(resized, (offset_x, offset_y), resized)

target_path = os.path.join(base_dir, 'public', 'tools', 'figure.png')
canvas.save(target_path, 'PNG')
print(f"Successfully deployed crossed-arms 3D avatar to {target_path} ({target_w}x{target_h})!")
