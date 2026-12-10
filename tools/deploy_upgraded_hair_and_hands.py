import os
from PIL import Image, ImageFilter
import numpy as np

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
brain_dir = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5'

def make_solid_cutout(src_jpg_path, bottom_fade_pct=0.06):
    img = Image.open(src_jpg_path)
    arr = np.array(img)
    h, w, c = arr.shape
    mask = np.zeros((h, w), dtype=np.uint8)

    # Find top of head
    top_y = None
    for y in range(h):
        row_max = arr[y].max(axis=1)
        brights = np.where(row_max > 12)[0]
        if len(brights) > 10:
            top_y = y
            break

    # Row-by-row solid silhouette tracing
    for y in range(top_y, h):
        row_max = arr[y].max(axis=1)
        brights = np.where(row_max > 8)[0]
        if len(brights) > 0:
            x0 = brights[0]
            x1 = brights[-1]
            mask[y, x0:x1+1] = 255

    # Smooth anti-aliased edge
    mask_img = Image.fromarray(mask, mode='L')
    mask_soft = mask_img.filter(ImageFilter.GaussianBlur(radius=1.2))
    mask_arr = np.array(mask_soft, dtype=np.float32)

    # Bottom fade
    if bottom_fade_pct > 0:
        fade_start = int(h * (1.0 - bottom_fade_pct))
        for y in range(fade_start, h):
            factor = 1.0 - ((y - fade_start) / (h - fade_start)) ** 1.3
            mask_arr[y, :] *= factor

    final_alpha = np.clip(mask_arr, 0, 255).astype(np.uint8)
    rgba = np.dstack([arr, final_alpha])
    return Image.fromarray(rgba, mode='RGBA')

print("1. Processing Scene 02 & Scene 03 3D Avatar (Crossed arms, full hands & watch, stylish quiff)...")
src_3d = os.path.join(brain_dir, 'manthan_hero_avatar_both_hands_visible_1793301251394.jpg')
rgba_3d = make_solid_cutout(src_3d, bottom_fade_pct=0.06)
w_3d, h_3d = rgba_3d.size

# Deploy to Scene 02: public/tools/figure.png (700 x 937)
target_w2, target_h2 = 700, 937
scale2 = min((target_w2 * 0.96) / w_3d, (target_h2 * 0.98) / h_3d)
new_w2 = int(w_3d * scale2)
new_h2 = int(h_3d * scale2)
resized_3d = rgba_3d.resize((new_w2, new_h2), Image.Resampling.LANCZOS)
canvas2 = Image.new('RGBA', (target_w2, target_h2), (0, 0, 0, 0))
offset_x2 = (target_w2 - new_w2) // 2
offset_y2 = (target_h2 - new_h2) // 2
canvas2.paste(resized_3d, (offset_x2, offset_y2), resized_3d)
s2_path = os.path.join(base_dir, 'public', 'tools', 'figure.png')
canvas2.save(s2_path, 'PNG')
print(f"   -> Saved to {s2_path}")

# Deploy to Scene 03 Chrono: public/years/figure.png
# Save naturally proportioned cutout so both hands and arms are 100% visible
s3_path = os.path.join(base_dir, 'public', 'years', 'figure.png')
# High-res clean ratio
rgba_3d.save(s3_path, 'PNG')
print(f"   -> Saved to {s3_path} ({w_3d}x{h_3d})")

print("2. Processing Scene 06 Finale Climax (Luxury Tuxedo, stylish quiff, visible hands)...")
src_fin = os.path.join(brain_dir, 'manthan_executive_portrait_visible_hands_1793301272010.jpg')
rgba_fin = make_solid_cutout(src_fin, bottom_fade_pct=0.08)
w_fin, h_fin = rgba_fin.size
fin_w, fin_h = 450, 730
scale_fin = min((fin_w * 0.96) / w_fin, (fin_h * 0.98) / h_fin)
new_w_fin = int(w_fin * scale_fin)
new_h_fin = int(h_fin * scale_fin)
resized_fin = rgba_fin.resize((new_w_fin, new_h_fin), Image.Resampling.LANCZOS)
canvas_fin = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
offset_x_fin = (fin_w - new_w_fin) // 2
offset_y_fin = (fin_h - new_h_fin) // 2 + 10
canvas_fin.paste(resized_fin, (offset_x_fin, offset_y_fin), resized_fin)
fin_path = os.path.join(base_dir, 'public', 'fin', 'man.png')
canvas_fin.save(fin_path, 'PNG')
print(f"   -> Saved to {fin_path}")

print("3. Processing Resume Dossier Modal (Executive Headshot with updated hairstyle)...")
src_dossier = os.path.join(brain_dir, 'manthan_editorial_stylish_hair_complete_hands_1793301240783.jpg')
rgba_dossier = make_solid_cutout(src_dossier, bottom_fade_pct=0.10)
dossier_path = os.path.join(base_dir, 'public', 'manthan_real_cutout.png')
rgba_dossier.save(dossier_path, 'PNG')
print(f"   -> Saved to {dossier_path}")

print("\nSUCCESS: All images upgraded with stylish haircuts and complete hands!")
