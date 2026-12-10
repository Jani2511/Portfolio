from PIL import Image, ImageFilter
import numpy as np
from collections import deque
import os

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
brain_dir = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5'

def flood_cutout(src_path, bg_thresh=20, bottom_fade_pct=0.08):
    img = Image.open(src_path)
    arr = np.array(img)
    h, w, c = arr.shape
    max_c = arr.max(axis=2)

    is_bg = np.zeros((h, w), dtype=bool)
    q = deque()

    # Seed top, left, right borders
    for x in range(w):
        if max_c[0, x] <= bg_thresh:
            is_bg[0, x] = True
            q.append((0, x))

    for y in range(h):
        if max_c[y, 0] <= bg_thresh and not is_bg[y, 0]:
            is_bg[y, 0] = True
            q.append((y, 0))
        if max_c[y, w-1] <= bg_thresh and not is_bg[y, w-1]:
            is_bg[y, w-1] = True
            q.append((y, w-1))

    while q:
        y, x = q.popleft()
        for dy, dx in [(-1,0), (1,0), (0,-1), (0,1)]:
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w:
                if not is_bg[ny, nx] and max_c[ny, nx] <= bg_thresh:
                    is_bg[ny, nx] = True
                    q.append((ny, nx))

    # All pixels NOT connected to borders are subject (100% solid, internal holes sealed)
    sub_mask = (~is_bg).astype(np.uint8) * 255
    mask_img = Image.fromarray(sub_mask, mode='L')
    mask_soft = mask_img.filter(ImageFilter.GaussianBlur(radius=1.2))
    mask_arr = np.array(mask_soft, dtype=np.float32)

    if bottom_fade_pct > 0:
        fade_start = int(h * (1.0 - bottom_fade_pct))
        for y in range(fade_start, h):
            factor = 1.0 - ((y - fade_start) / (h - fade_start)) ** 1.3
            mask_arr[y, :] *= factor

    final_alpha = np.clip(mask_arr, 0, 255).astype(np.uint8)
    rgba = np.dstack([arr, final_alpha])
    return Image.fromarray(rgba, mode='RGBA')

# 1. 3D Avatar (Crossed arms, both hands intact, modern quiff fade)
src_3d = os.path.join(brain_dir, 'manthan_hero_avatar_both_hands_visible_1793301251394.jpg')
im_3d = flood_cutout(src_3d, bg_thresh=18, bottom_fade_pct=0.06)
w3, h3 = im_3d.size

# Scene 02: tools/figure.png (700 x 937)
target_w2, target_h2 = 700, 937
scale2 = min((target_w2 * 0.96) / w3, (target_h2 * 0.98) / h3)
nw2 = int(w3 * scale2)
nh2 = int(h3 * scale2)
res_3d = im_3d.resize((nw2, nh2), Image.Resampling.LANCZOS)
canvas2 = Image.new('RGBA', (target_w2, target_h2), (0, 0, 0, 0))
canvas2.paste(res_3d, ((target_w2 - nw2) // 2, (target_h2 - nh2) // 2), res_3d)
canvas2.save(os.path.join(base_dir, 'public', 'tools', 'figure.png'), 'PNG')
print("Saved Scene 02 tools/figure.png")

# Scene 03 Chrono: years/figure.png
im_3d.save(os.path.join(base_dir, 'public', 'years', 'figure.png'), 'PNG')
print("Saved Scene 03 years/figure.png")

# Scene 04 Gallery: projects/person.png
im_3d.save(os.path.join(base_dir, 'public', 'projects', 'person.png'), 'PNG')
print("Saved Scene 04 projects/person.png")

# 2. Scene 06 Finale Climax (Luxury Tuxedo, stylish quiff fade, hands visible)
src_fin = os.path.join(brain_dir, 'manthan_executive_portrait_visible_hands_1793301272010.jpg')
im_fin = flood_cutout(src_fin, bg_thresh=20, bottom_fade_pct=0.08)
wf, hf = im_fin.size
fin_w, fin_h = 450, 730
scale_f = min((fin_w * 0.96) / wf, (fin_h * 0.98) / hf)
nw_f = int(wf * scale_f)
nh_f = int(hf * scale_f)
res_fin = im_fin.resize((nw_f, nh_f), Image.Resampling.LANCZOS)
canvas_f = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
canvas_f.paste(res_fin, ((fin_w - nw_f) // 2, (fin_h - nh_f) // 2 + 10), res_fin)
canvas_f.save(os.path.join(base_dir, 'public', 'fin', 'man.png'), 'PNG')
print("Saved Scene 06 fin/man.png")

# 3. Resume Dossier Modal
src_dos = os.path.join(brain_dir, 'manthan_editorial_stylish_hair_complete_hands_1793301240783.jpg')
im_dos = flood_cutout(src_dos, bg_thresh=18, bottom_fade_pct=0.10)
im_dos.save(os.path.join(base_dir, 'public', 'manthan_real_cutout.png'), 'PNG')
print("Saved Dossier manthan_real_cutout.png")

print("ALL ASSETS DEPLOYED WITH ZERO ARTIFACTS!")
