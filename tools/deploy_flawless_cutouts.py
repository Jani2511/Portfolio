import os
from PIL import Image

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
src_cutout = os.path.join(base_dir, 'tools', 'floodfill_cutout_test.png')

rgba_pil = Image.open(src_cutout)
w, h = rgba_pil.size
print(f"Loaded master cutout: {w}x{h}")

# 1. Master Cutout (for Dossier / Resume Modal)
master_path = os.path.join(base_dir, 'public', 'manthan_real_cutout.png')
rgba_pil.save(master_path, 'PNG')
print("Saved master cutout to", master_path)

# 2. Scene 06 Finale man.png (450 x 730)
fin_w, fin_h = 450, 730
scale_fin = fin_w / w * 1.05
new_w = int(w * scale_fin)
new_h = int(h * scale_fin)
resized_fin = rgba_pil.resize((new_w, new_h), Image.Resampling.LANCZOS)

canvas_fin = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
offset_x = (fin_w - new_w) // 2
offset_y = 15
canvas_fin.paste(resized_fin, (offset_x, offset_y), resized_fin)

fin_path = os.path.join(base_dir, 'public', 'fin', 'man.png')
canvas_fin.save(fin_path, 'PNG')
print("Saved pristine man.png to", fin_path)

# 3. Scene 02 Universe figure.png (700 x 937)
tools_fig = rgba_pil.resize((700, 937), Image.Resampling.LANCZOS)
tools_path = os.path.join(base_dir, 'public', 'tools', 'figure.png')
tools_fig.save(tools_path, 'PNG')
print("Saved pristine figure.png to", tools_path)

# 4. Scene 03 Chrono years figure.png (123 x 317)
yr_w, yr_h = 123, 317
scale_yr = yr_w / w * 1.15
new_yw = int(w * scale_yr)
new_yh = int(h * scale_yr)
resized_yr = rgba_pil.resize((new_yw, new_yh), Image.Resampling.LANCZOS)
canvas_yr = Image.new('RGBA', (yr_w, yr_h), (0, 0, 0, 0))
canvas_yr.paste(resized_yr, ((yr_w - new_yw) // 2, 0), resized_yr)
yr_path = os.path.join(base_dir, 'public', 'years', 'figure.png')
canvas_yr.save(yr_path, 'PNG')
print("Saved pristine years figure.png to", yr_path)

# 5. Scene 04 Gallery projects person.png (160 x 335)
p_w, p_h = 160, 335
scale_p = p_w / w * 1.15
new_pw = int(w * scale_p)
new_ph = int(h * scale_p)
resized_p = rgba_pil.resize((new_pw, new_ph), Image.Resampling.LANCZOS)
canvas_p = Image.new('RGBA', (p_w, p_h), (0, 0, 0, 0))
canvas_p.paste(resized_p, ((p_w - new_pw) // 2, 5), resized_p)
p_path = os.path.join(base_dir, 'public', 'projects', 'person.png')
canvas_p.save(p_path, 'PNG')
print("Saved pristine projects person.png to", p_path)
print("ALL FLAWLESS CUTOUTS DEPLOYED SUCCESSFULLY!")
