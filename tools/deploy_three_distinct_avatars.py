import os
from collections import deque
import numpy as np
from PIL import Image, ImageFilter

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
brain_dir = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5'

def create_solid_cutout(src_jpg_path, bg_thresh=14, bottom_fade_pct=0.10):
    """Isolates subject on solid black background using flood-fill from borders."""
    img = Image.open(src_jpg_path)
    arr = np.array(img)
    h, w, c = arr.shape
    max_val = np.max(arr, axis=2)

    is_bg = np.zeros((h, w), dtype=bool)
    q = deque()

    # Seed top border
    for x in range(w):
        if max_val[0, x] <= bg_thresh:
            is_bg[0, x] = True
            q.append((0, x))

    # Seed left and right borders
    for y in range(h):
        if max_val[y, 0] <= bg_thresh and not is_bg[y, 0]:
            is_bg[y, 0] = True
            q.append((y, 0))
        if max_val[y, w - 1] <= bg_thresh and not is_bg[y, w - 1]:
            is_bg[y, w - 1] = True
            q.append((y, w - 1))

    # 4-connected flood-fill
    while q:
        y, x = q.popleft()
        for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w:
                if not is_bg[ny, nx] and max_val[ny, nx] <= bg_thresh:
                    is_bg[ny, nx] = True
                    q.append((ny, nx))

    # Subject mask
    subject_mask = (~is_bg).astype(np.uint8) * 255
    mask_img = Image.fromarray(subject_mask, mode='L')
    mask_blurred = mask_img.filter(ImageFilter.GaussianBlur(radius=1.2))
    mask_arr = np.array(mask_blurred, dtype=np.float32)

    # Bottom fade
    if bottom_fade_pct > 0:
        fade_start = int(h * (1.0 - bottom_fade_pct))
        for y in range(fade_start, h):
            factor = 1.0 - ((y - fade_start) / (h - fade_start)) ** 1.3
            mask_arr[y, :] *= factor

    final_alpha = np.clip(mask_arr, 0, 255).astype(np.uint8)
    rgba_arr = np.dstack([arr, final_alpha])
    return Image.fromarray(rgba_arr, mode='RGBA')

print("1. Processing Scene 02: 3D MetaHuman Cybernetic Avatar...")
src_s2 = os.path.join(brain_dir, 'manthan_3d_avatar_metahuman_cyber_1793226738802.jpg')
rgba_s2 = create_solid_cutout(src_s2, bg_thresh=15, bottom_fade_pct=0.08)
s2_target = os.path.join(base_dir, 'public', 'tools', 'figure.png')
# Resize smoothly to fit pedestal
w2, h2 = rgba_s2.size
scale2 = 700 / w2
resized_s2 = rgba_s2.resize((700, int(h2 * scale2)), Image.Resampling.LANCZOS)
# Pad / crop to 700 x 937
canvas_s2 = Image.new('RGBA', (700, 937), (0, 0, 0, 0))
canvas_s2.paste(resized_s2, (0, 0), resized_s2)
canvas_s2.save(s2_target, 'PNG')
print(f"   -> Saved 3D Avatar to {s2_target} (700x937)")

print("2. Processing Scene 06: Luxury Tuxedo Finale Climax Portrait...")
src_s6 = os.path.join(brain_dir, 'manthan_jani_finale_climax_1793226733973.jpg')
rgba_s6 = create_solid_cutout(src_s6, bg_thresh=15, bottom_fade_pct=0.10)
s6_target = os.path.join(base_dir, 'public', 'fin', 'man.png')
w6, h6 = rgba_s6.size
fin_w, fin_h = 450, 730
scale6 = min((fin_w * 0.96) / w6, (fin_h * 0.98) / h6)
new_w6 = int(w6 * scale6)
new_h6 = int(h6 * scale6)
resized_s6 = rgba_s6.resize((new_w6, new_h6), Image.Resampling.LANCZOS)
canvas_s6 = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
offset_x6 = (fin_w - new_w6) // 2
offset_y6 = (fin_h - new_h6) // 2 + 10
canvas_s6.paste(resized_s6, (offset_x6, offset_y6), resized_s6)
canvas_s6.save(s6_target, 'PNG')
print(f"   -> Saved Finale Climax Portrait to {s6_target} (450x730)")

print("3. Processing Resume Dossier: Corporate Executive Portrait...")
src_cv = os.path.join(brain_dir, 'manthan_executive_pure_black_1793224192461.jpg')
rgba_cv = create_solid_cutout(src_cv, bg_thresh=14, bottom_fade_pct=0.12)
cv_target = os.path.join(base_dir, 'public', 'manthan_real_cutout.png')
rgba_cv.save(cv_target, 'PNG')
print(f"   -> Saved Executive CV Portrait to {cv_target} ({rgba_cv.size[0]}x{rgba_cv.size[1]})")

print("\nSUCCESS: All 3 distinct visual assets deployed successfully!")
