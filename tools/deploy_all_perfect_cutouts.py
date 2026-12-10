import os
import shutil
from PIL import Image

src_png = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\tools\solid_alpha_test.png'
base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'

im = Image.open(src_png)
w, h = im.size
print(f"Master image size: {w}x{h}")

# 1. Master Cutout
p1 = os.path.join(base_dir, 'public', 'manthan_real_cutout.png')
im.save(p1, 'PNG', optimize=True)
print("Saved", p1)

# 2. Scene 06 Finale man.png (450 x 730)
fin_w, fin_h = 450, 730
scale_fin = fin_w / w * 1.05
new_w = int(w * scale_fin)
new_h = int(h * scale_fin)
resized_fin = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
canvas_fin = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
canvas_fin.paste(resized_fin, ((fin_w - new_w) // 2, 15), resized_fin)
p2 = os.path.join(base_dir, 'public', 'fin', 'man.png')
canvas_fin.save(p2, 'PNG', optimize=True)
print("Saved", p2)

# 3. Scene 02 Universe figure.png (700 x 937)
p3 = os.path.join(base_dir, 'public', 'tools', 'figure.png')
canvas_fin.resize((700, 937), Image.Resampling.LANCZOS).save(p3, 'PNG', optimize=True)
print("Saved", p3)

# 4. Scene 03 Chrono years figure.png (123 x 317)
yr_w, yr_h = 123, 317
scale_yr = yr_w / w * 1.15
new_yw = int(w * scale_yr)
new_yh = int(h * scale_yr)
resized_yr = im.resize((new_yw, new_yh), Image.Resampling.LANCZOS)
canvas_yr = Image.new('RGBA', (yr_w, yr_h), (0, 0, 0, 0))
canvas_yr.paste(resized_yr, ((yr_w - new_yw) // 2, 0), resized_yr)
p4 = os.path.join(base_dir, 'public', 'years', 'figure.png')
canvas_yr.save(p4, 'PNG', optimize=True)
print("Saved", p4)

# 5. Scene 04 Gallery projects person.png (160 x 335)
p_w, p_h = 160, 335
scale_p = p_w / w * 1.15
new_pw = int(w * scale_p)
new_ph = int(h * scale_p)
resized_p = im.resize((new_pw, new_ph), Image.Resampling.LANCZOS)
canvas_p = Image.new('RGBA', (p_w, p_h), (0, 0, 0, 0))
canvas_p.paste(resized_p, ((p_w - new_pw) // 2, 5), resized_p)
p5 = os.path.join(base_dir, 'public', 'projects', 'person.png')
canvas_p.save(p5, 'PNG', optimize=True)
print("Saved", p5)
