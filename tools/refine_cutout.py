import cv2
import numpy as np

src_path = r'C:\Users\Administrator\Desktop\brutalist_3d_portfolio\public\manthan-executive.jpg'
img = cv2.imread(src_path)
h, w = img.shape[:2]

# Downscale to 224x300 for GrabCut
small = cv2.resize(img, (224, 300))
sh, sw = small.shape[:2]

mask = np.zeros((sh, sw), np.uint8)
rect = (5, 10, sw - 10, sh - 15)

bgdModel = np.zeros((1, 65), np.float64)
fgdModel = np.zeros((1, 65), np.float64)

cv2.grabCut(small, mask, rect, bgdModel, fgdModel, 4, cv2.GC_INIT_WITH_RECT)

# Sure foreground:
# 1. Head & hair
cv2.circle(mask, (sw // 2, int(sh * 0.30)), int(sw * 0.20), cv2.GC_FGD, -1)
# 2. Chest, collar, tie, and full shoulders
cv2.rectangle(mask, (int(sw * 0.15), int(sh * 0.45)), (int(sw * 0.85), sh), cv2.GC_FGD, -1)

# Sure background:
# Top
mask[:int(sh * 0.08), :] = cv2.GC_BGD
# Far left and far right
mask[:int(sh * 0.45), :int(sw * 0.25)] = cv2.GC_BGD
mask[:int(sh * 0.45), int(sw * 0.75):] = cv2.GC_BGD

# Purple glow patches next to neck
cv2.rectangle(mask, (int(sw * 0.23), int(sh * 0.30)), (int(sw * 0.32), int(sh * 0.44)), cv2.GC_BGD, -1)
cv2.rectangle(mask, (int(sw * 0.68), int(sh * 0.30)), (int(sw * 0.77), int(sh * 0.44)), cv2.GC_BGD, -1)

cv2.grabCut(small, mask, rect, bgdModel, fgdModel, 4, cv2.GC_INIT_WITH_MASK)

alpha_small = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)

# Smooth morphological cleanup: remove isolated noise, close small gaps
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
alpha_small = cv2.morphologyEx(alpha_small, cv2.MORPH_CLOSE, kernel)

# Upscale to full resolution
alpha_full = cv2.resize(alpha_small, (w, h), interpolation=cv2.INTER_LINEAR)
# Soft feathering
alpha_full = cv2.GaussianBlur(alpha_full, (7, 7), 0)

# Graceful bottom fade in the bottom 18% of the image
fade_h = int(h * 0.18)
for y in range(h - fade_h, h):
    factor = 1.0 - ((y - (h - fade_h)) / fade_h) ** 1.3
    alpha_full[y, :] = (alpha_full[y, :].astype(float) * factor).astype(np.uint8)

b, g, r = cv2.split(img)
rgba = cv2.merge([b, g, r, alpha_full])

cv2.imwrite(r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\tools\fast_grabcut2.png', rgba)
print("Saved refined fast_grabcut2.png")
