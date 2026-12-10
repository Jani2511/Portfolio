import cv2
import numpy as np
from PIL import Image

src_path = r'C:\Users\Administrator\Desktop\brutalist_3d_portfolio\public\manthan-executive.jpg'
img = cv2.imread(src_path)
h, w = img.shape[:2]

# Build a clean, precise alpha mask:
# 1. Hair and Head:
# The head is centered at x = 448, y = 350.
# The boundary of hair:
# top of hair: y = 100
# left ear: x = 295, y = 350
# right ear: x = 605, y = 350
# chin / collar: y = 520

# Let's define the exact polygon of Manthan's silhouette:
silhouette_pts = np.array([
    # Top of hair curve
    [448, 95],
    [410, 102],
    [370, 120],
    [340, 150],
    [320, 190],
    [315, 230],
    [325, 260],
    [305, 290], # left ear top
    [295, 330], # left ear
    [310, 370], # left ear bottom
    [330, 410], # left jaw
    [355, 450], # left neck / collar
    [330, 465], # left shoulder junction
    [240, 485],
    [160, 510],
    [90, 545],  # outer left shoulder
    [40, 600],
    [15, 680],
    [5, 780],
    [0, 900],
    [0, 1200],  # bottom left
    [896, 1200], # bottom right
    [896, 900],
    [890, 780],
    [880, 680],
    [850, 600],
    [800, 545], # outer right shoulder
    [730, 510],
    [650, 485],
    [565, 465], # right shoulder junction
    [540, 450], # right neck / collar
    [565, 410], # right jaw
    [585, 370], # right ear bottom
    [600, 330], # right ear
    [590, 290], # right ear top
    [570, 260],
    [575, 230],
    [570, 190],
    [550, 150],
    [520, 120],
    [485, 102],
], np.int32)

mask = np.zeros((h, w), dtype=np.uint8)
cv2.fillPoly(mask, [silhouette_pts], 255)

# Soft Gaussian blur on the mask edge for photographic softness (no jagged edges)
mask_soft = cv2.GaussianBlur(mask, (9, 9), 0)

# Smooth bottom Hermite fade in last 20%
fade_h = int(h * 0.20)
for y in range(h - fade_h, h):
    factor = 1.0 - ((y - (h - fade_h)) / fade_h)
    factor = factor * factor * (3.0 - 2.0 * factor)
    mask_soft[y, :] = (mask_soft[y, :].astype(float) * factor).astype(np.uint8)

b, g, r = cv2.split(img)
rgba = cv2.merge([b, g, r, mask_soft])

# Save high-res master cutout
master_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\manthan_real_cutout.png'
cv2.imwrite(master_path, rgba)
print(f"Saved master cutout to {master_path}")

# Now generate public/fin/man.png (target size: 450x730 RGBA)
fin_w, fin_h = 450, 730
im_pil = Image.fromarray(cv2.cvtColor(rgba, cv2.COLOR_BGRA2RGBA))
scale_fin = fin_w / w * 1.05
new_w = int(w * scale_fin)
new_h = int(h * scale_fin)
resized = im_pil.resize((new_w, new_h), Image.Resampling.LANCZOS)

canvas_fin = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
offset_x = (fin_w - new_w) // 2
offset_y = 15
canvas_fin.paste(resized, (offset_x, offset_y), resized)

fin_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\fin\man.png'
canvas_fin.save(fin_path, 'PNG')
print(f"Saved pristine man.png to {fin_path}")

# Also update public/tools/figure.png (Scene 02)
tools_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\tools\figure.png'
canvas_fin.resize((700, 937), Image.Resampling.LANCZOS).save(tools_path, 'PNG')
print(f"Saved pristine figure.png to {tools_path}")
