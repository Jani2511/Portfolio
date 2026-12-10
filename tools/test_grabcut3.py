import cv2
import numpy as np

src_path = r'C:\Users\Administrator\Desktop\brutalist_3d_portfolio\public\manthan-executive.jpg'
img = cv2.imread(src_path)
h, w = img.shape[:2]

# Downscale to 448x600 for high-precision, fast processing
small = cv2.resize(img, (448, 600))
sh, sw = small.shape[:2]

# Compute gradient / edges
gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)

# Initialize mask
mask = np.full((sh, sw), cv2.GC_PR_BGD, dtype=np.uint8)

# Foreground:
# Face, glasses, neck, tie, shirt, core suit
cv2.ellipse(mask, (sw // 2, int(sh * 0.32)), (int(sw * 0.20), int(sh * 0.24)), 0, 0, 360, cv2.GC_FGD, -1)
cv2.rectangle(mask, (int(sw * 0.12), int(sh * 0.52)), (int(sw * 0.88), sh), cv2.GC_FGD, -1)
# Probable foreground for full upper torso
cv2.rectangle(mask, (int(sw * 0.18), int(sh * 0.44)), (int(sw * 0.82), sh), cv2.GC_PR_FGD, -1)

# Definite Background:
# All outer borders
mask[:int(sh * 0.05), :] = cv2.GC_BGD
mask[:, :int(sw * 0.04)] = cv2.GC_BGD
mask[:, int(sw * 0.96):] = cv2.GC_BGD

# Flood fill background from (0,0) and (0, sw-1) where pixels are dark purple/black
# Background threshold: in LAB or BGR, background has max channel < 45 or (B < 50 and R < 45 and G < 35)
bg_candidate = (small[:, :, 0] < 55) & (small[:, :, 1] < 42) & (small[:, :, 2] < 48)
# Exclude the lower chest area (suit)
bg_candidate[int(sh * 0.52):, :] = False
# Exclude center face & hair area
head_box = np.zeros((sh, sw), dtype=bool)
head_box[int(sh * 0.10):int(sh * 0.50), int(sw * 0.26):int(sw * 0.74)] = True
bg_candidate = bg_candidate & (~head_box)

# Set these background candidates as definite background
mask[bg_candidate] = cv2.GC_BGD

# Also mark the top corners clearly
mask[:int(sh * 0.48), :int(sw * 0.25)] = cv2.GC_BGD
mask[:int(sh * 0.48), int(sw * 0.75):] = cv2.GC_BGD

# Now run GrabCut with mask
bgdModel = np.zeros((1, 65), np.float64)
fgdModel = np.zeros((1, 65), np.float64)
cv2.grabCut(small, mask, None, bgdModel, fgdModel, 4, cv2.GC_INIT_WITH_MASK)

alpha_small = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)

# Morphological clean up
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
alpha_small = cv2.morphologyEx(alpha_small, cv2.MORPH_CLOSE, kernel)

# Upscale to full resolution
alpha_full = cv2.resize(alpha_small, (w, h), interpolation=cv2.INTER_LINEAR)
alpha_full = cv2.GaussianBlur(alpha_full, (5, 5), 0)

# Bottom fade
fade_h = int(h * 0.18)
for y in range(h - fade_h, h):
    factor = 1.0 - ((y - (h - fade_h)) / fade_h) ** 1.3
    alpha_full[y, :] = (alpha_full[y, :].astype(float) * factor).astype(np.uint8)

b, g, r = cv2.split(img)
rgba = cv2.merge([b, g, r, alpha_full])

cv2.imwrite(r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\tools\fast_grabcut3.png', rgba)
print("Saved fast_grabcut3.png")
