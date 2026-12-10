import cv2
import numpy as np
from PIL import Image

src_path = r'C:\Users\Administrator\Desktop\brutalist_3d_portfolio\public\manthan-executive.jpg'
img = cv2.imread(src_path)
h, w = img.shape[:2]

small = cv2.resize(img, (448, 600))
sh, sw = small.shape[:2]

mask = np.full((sh, sw), cv2.GC_PR_BGD, dtype=np.uint8)

# Core face & head foreground
cv2.ellipse(mask, (sw // 2, int(sh * 0.28)), (int(sw * 0.19), int(sh * 0.18)), 0, 0, 360, cv2.GC_FGD, -1)
# Neck & shirt collar
cv2.rectangle(mask, (int(sw * 0.38), int(sh * 0.36)), (int(sw * 0.62), int(sh * 0.52)), cv2.GC_FGD, -1)
# Torso & shoulders
cv2.rectangle(mask, (int(sw * 0.12), int(sh * 0.52)), (int(sw * 0.88), sh), cv2.GC_FGD, -1)
cv2.rectangle(mask, (int(sw * 0.20), int(sh * 0.45)), (int(sw * 0.80), sh), cv2.GC_PR_FGD, -1)

# Definite Background:
mask[:int(sh * 0.05), :] = cv2.GC_BGD
mask[:, :int(sw * 0.04)] = cv2.GC_BGD
mask[:, int(sw * 0.96):] = cv2.GC_BGD

# Dark purple background candidate
bg_candidate = (small[:, :, 0] < 60) & (small[:, :, 1] < 50) & (small[:, :, 2] < 55)

# Protect head & hair
head_protect = np.zeros((sh, sw), dtype=np.uint8)
cv2.ellipse(head_protect, (sw // 2, int(sh * 0.28)), (int(sw * 0.20), int(sh * 0.20)), 0, 0, 360, 255, -1)

# Protect torso with tighter polygon matching actual suit shoulder contour
# Shoulder line: starts from neck at (0.36, 0.45), slopes to (0.10, 0.53)
pts = np.array([
    [int(sw * 0.36), int(sh * 0.45)],
    [int(sw * 0.64), int(sh * 0.45)],
    [int(sw * 0.90), int(sh * 0.53)],
    [int(sw * 0.90), sh],
    [int(sw * 0.10), sh],
    [int(sw * 0.10), int(sh * 0.53)]
], np.int32)
torso_protect = np.zeros((sh, sw), dtype=np.uint8)
cv2.fillPoly(torso_protect, [pts], 255)

bg_mask = bg_candidate & (head_protect == 0) & (torso_protect == 0)
mask[bg_mask] = cv2.GC_BGD

# Clear corners and triangular space above shoulders
mask[:int(sh * 0.46), :int(sw * 0.30)] = cv2.GC_BGD
mask[:int(sh * 0.46), int(sw * 0.70):] = cv2.GC_BGD

# Run GrabCut
bgdModel = np.zeros((1, 65), np.float64)
fgdModel = np.zeros((1, 65), np.float64)
cv2.grabCut(small, mask, None, bgdModel, fgdModel, 4, cv2.GC_INIT_WITH_MASK)

alpha_small = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)

# Clear any lingering background in the shoulder triangle
for y in range(int(sh * 0.30), int(sh * 0.51)):
    # Left side
    slope_x_l = int(sw * 0.35 - (int(sh * 0.51) - y) * 0.3)
    alpha_small[y, :max(0, slope_x_l)] = 0
    # Right side
    slope_x_r = int(sw * 0.65 + (int(sh * 0.51) - y) * 0.3)
    alpha_small[y, min(sw, slope_x_r):] = 0

kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
alpha_small = cv2.morphologyEx(alpha_small, cv2.MORPH_CLOSE, kernel)

# Upscale to full resolution
alpha_full = cv2.resize(alpha_small, (w, h), interpolation=cv2.INTER_LINEAR)
alpha_full = cv2.GaussianBlur(alpha_full, (5, 5), 0)

# Smooth bottom fade in lower 16%
fade_h = int(h * 0.16)
for y in range(h - fade_h, h):
    factor = 1.0 - ((y - (h - fade_h)) / fade_h) ** 1.3
    alpha_full[y, :] = (alpha_full[y, :].astype(float) * factor).astype(np.uint8)

b, g, r = cv2.split(img)
rgba = cv2.merge([b, g, r, alpha_full])

# Now fit into 450x730 canvas for public/fin/man.png
fin_w, fin_h = 450, 730
im_pil = Image.fromarray(cv2.cvtColor(rgba, cv2.COLOR_BGRA2RGBA))
scale_fin = fin_w / w * 1.05
new_w = int(w * scale_fin)
new_h = int(h * scale_fin)
resized = im_pil.resize((new_w, new_h), Image.Resampling.LANCZOS)

canvas_fin = Image.new('RGBA', (fin_w, fin_h), (0, 0, 0, 0))
offset_x = (fin_w - new_w) // 2
offset_y = 10
canvas_fin.paste(resized, (offset_x, offset_y), resized)

fin_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\fin\man.png'
canvas_fin.save(fin_path, 'PNG')
print(f"Saved pristine cutout to {fin_path}")
