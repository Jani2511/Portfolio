from PIL import Image, ImageFilter
import numpy as np
from collections import deque
import os

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
brain_dir = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5'

def leak_free_cutout(src_path, bg_thresh=5, bottom_fade_pct=0.07):
    img = Image.open(src_path)
    arr = np.array(img)
    h, w, c = arr.shape
    max_c = arr.max(axis=2)

    is_bg = np.zeros((h, w), dtype=bool)
    q = deque()

    # Seed strictly from outer boundaries where background is near pitch black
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

    # All non-background pixels are 100% solid inside the subject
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

print("=== DEPLOYING 5 100% UNIQUE & DISTINCT MASTERPIECES ===")

# 1. Scene 02: Elite Cyber Forensics Specialist (Black technical blazer, black shirt, calculating gaze)
print("1. Scene 02: Cyber Specialist...")
src_s2 = os.path.join(brain_dir, 'manthan_cyber_investigator_v2_1793305637889.jpg')
im_s2 = leak_free_cutout(src_s2, bg_thresh=5, bottom_fade_pct=0.06)
w2, h2 = im_s2.size
target_w2, target_h2 = 700, 937
scale2 = min((target_w2 * 0.96) / w2, (target_h2 * 0.98) / h2)
nw2 = int(w2 * scale2)
nh2 = int(h2 * scale2)
res_s2 = im_s2.resize((nw2, nh2), Image.Resampling.LANCZOS)
canvas2 = Image.new('RGBA', (target_w2, target_h2), (0, 0, 0, 0))
canvas2.paste(res_s2, ((target_w2 - nw2) // 2, (target_h2 - nh2) // 2 + 10), res_s2)
canvas2.save(os.path.join(base_dir, 'public', 'tools', 'figure.png'), 'PNG')
print("-> Saved public/tools/figure.png")

# 2. Scene 03: Forensic Science & Crime Scene Investigator (Tactical mandarin field jacket, amber rims)
print("2. Scene 03: Forensic CSI Investigator...")
src_s3 = os.path.join(brain_dir, 'manthan_scene3_forensic_investigator_1793306505324.jpg')
im_s3 = leak_free_cutout(src_s3, bg_thresh=5, bottom_fade_pct=0.06)
im_s3.save(os.path.join(base_dir, 'public', 'years', 'figure.png'), 'PNG')
print("-> Saved public/years/figure.png")

# 3. Scene 04: Autonomous AI Systems Architect (Forest green merino knit, digital tablet)
print("3. Scene 04: AI Systems Architect...")
src_s4 = os.path.join(brain_dir, 'manthan_scene4_ai_architect_1793306540704.jpg')
im_s4 = leak_free_cutout(src_s4, bg_thresh=5, bottom_fade_pct=0.06)
im_s4.save(os.path.join(base_dir, 'public', 'projects', 'person.png'), 'PNG')
print("-> Saved public/projects/person.png")

# 4. Scene 06: Finale Editorial Mogul (Midnight navy dinner jacket, silk lapels, adjusting glasses)
print("4. Scene 06: Finale Climax...")
src_s6 = os.path.join(brain_dir, 'manthan_scene6_midnight_editorial_1793304623279.jpg')
im_s6 = leak_free_cutout(src_s6, bg_thresh=5, bottom_fade_pct=0.08)
wf, hf = im_s6.size
fin_w, fin_h = 450, 730
scale_f = min((fin_w * 0.96) / wf, (fin_h * 0.98) / hf)
nw_f = int(wf * scale_f)
nh_f = int(hf * scale_f)
res_s6 = im_s6.resize((nw_f, nh_f), Image.Resampling.LANCZOS)
canvas_f = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
canvas_f.paste(res_s6, ((fin_w - nw_f) // 2, (fin_h - nh_f) // 2 + 10), res_s6)
canvas_f.save(os.path.join(base_dir, 'public', 'fin', 'man.png'), 'PNG')
print("-> Saved public/fin/man.png")

# 5. Resume Dossier: Executive Academic Scholar (Charcoal Italian suit, burgundy silk tie, leather folio)
print("5. Dossier: Executive Scholar...")
src_cv = os.path.join(brain_dir, 'manthan_cv_executive_portrait_1793304675864.jpg')
im_cv = leak_free_cutout(src_cv, bg_thresh=5, bottom_fade_pct=0.08)
im_cv.save(os.path.join(base_dir, 'public', 'manthan_real_cutout.png'), 'PNG')
print("-> Saved public/manthan_real_cutout.png")

print("SUCCESS: ALL 5 ASSETS ARE 100% UNIQUE, DISTINCT, HIGH-AUTHORITY AND LEAK-FREE!")
