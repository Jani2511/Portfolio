import cv2
import numpy as np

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
cv2.rectangle(mask, (int(sw * 0.12), int(sh * 0.50)), (int(sw * 0.88), sh), cv2.GC_FGD, -1)
cv2.rectangle(mask, (int(sw * 0.18), int(sh * 0.44)), (int(sw * 0.82), sh), cv2.GC_PR_FGD, -1)

# Definite Background:
# All outer borders
mask[:int(sh * 0.05), :] = cv2.GC_BGD
mask[:, :int(sw * 0.04)] = cv2.GC_BGD
mask[:, int(sw * 0.96):] = cv2.GC_BGD

# Dark purple/black background mask (excluding head and torso)
# Dark background condition: max(B,G,R) < 55
bg_candidate = (small[:, :, 0] < 55) & (small[:, :, 1] < 45) & (small[:, :, 2] < 50)

# Protect head
head_protect = np.zeros((sh, sw), dtype=np.uint8)
cv2.ellipse(head_protect, (sw // 2, int(sh * 0.28)), (int(sw * 0.19), int(sh * 0.19)), 0, 0, 360, 255, -1)

# Protect torso
torso_protect = np.zeros((sh, sw), dtype=np.uint8)
# Trapezius / shoulders slope down from neck to outer shoulder
pts = np.array([
    [int(sw * 0.36), int(sh * 0.42)],
    [int(sw * 0.64), int(sh * 0.42)],
    [int(sw * 0.92), int(sh * 0.54)],
    [int(sw * 0.92), sh],
    [int(sw * 0.08), sh],
    [int(sw * 0.08), int(sh * 0.54)]
], np.int32)
cv2.fillPoly(torso_protect, [pts], 255)

bg_mask = bg_candidate & (head_protect == 0) & (torso_protect == 0)
mask[bg_mask] = cv2.GC_BGD

# Also clear the corners
mask[:int(sh * 0.44), :int(sw * 0.28)] = cv2.GC_BGD
mask[:int(sh * 0.44), int(sw * 0.72):] = cv2.GC_BGD

# Run GrabCut
bgdModel = np.zeros((1, 65), np.float64)
fgdModel = np.zeros((1, 65), np.float64)
cv2.grabCut(small, mask, None, bgdModel, fgdModel, 4, cv2.GC_INIT_WITH_MASK)

alpha_small = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)

# Smooth morphological clean up
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
alpha_small = cv2.morphologyEx(alpha_small, cv2.MORPH_CLOSE, kernel)

# Upscale to full resolution
alpha_full = cv2.resize(alpha_small, (w, h), interpolation=cv2.INTER_LINEAR)
alpha_full = cv2.GaussianBlur(alpha_full, (5, 5), 0)

# Bottom fade
fade_h = int(h * 0.16)
for y in range(h - fade_h, h):
    factor = 1.0 - ((y - (h - fade_h)) / fade_h) ** 1.3
    alpha_full[y, :] = (alpha_full[y, :].astype(float) * factor).astype(np.uint8)

b, g, r = cv2.split(img)
rgba = cv2.merge([b, g, r, alpha_full])

cv2.imwrite(r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\tools\fast_grabcut4.png', rgba)
print("Saved fast_grabcut4.png")
