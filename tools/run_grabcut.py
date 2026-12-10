import cv2
import numpy as np
from PIL import Image

src_path = r'C:\Users\Administrator\Desktop\brutalist_3d_portfolio\public\manthan-executive.jpg'
img = cv2.imread(src_path)
h, w = img.shape[:2]

# Initialize mask
mask = np.zeros((h, w), np.uint8)

# Bounding box for GrabCut
rect = (20, 100, w - 40, h - 110)

bgdModel = np.zeros((1, 65), np.float64)
fgdModel = np.zeros((1, 65), np.float64)

# Run initial grabcut with rectangle
cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

# Sure foreground: face, glasses, beard, shirt, tie, inner suit
# Face center: (w//2, 350)
cv2.circle(mask, (w // 2, 380), 120, cv2.GC_FGD, -1)
# Chest / tie
cv2.rectangle(mask, (w // 2 - 140, 500), (w // 2 + 140, 950), cv2.GC_FGD, -1)
# Forehead & hair center
cv2.circle(mask, (w // 2, 230), 80, cv2.GC_FGD, -1)

# Sure background: outer borders (corners and top)
mask[:80, :] = cv2.GC_BGD
mask[:, :30] = cv2.GC_BGD
mask[:, w - 30:] = cv2.GC_BGD
# Top-left and top-right corners
mask[:300, :120] = cv2.GC_BGD
mask[:300, w - 120:] = cv2.GC_BGD

# Refine with mask
cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_MASK)

# Create alpha mask: where foreground or probable foreground
alpha = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)

# Feather alpha slightly (smooth edges)
alpha_smooth = cv2.GaussianBlur(alpha, (5, 5), 0)

# Bottom fade in lower 15%
fade_h = int(h * 0.15)
for y in range(h - fade_h, h):
    factor = 1.0 - ((y - (h - fade_h)) / fade_h)
    alpha_smooth[y, :] = (alpha_smooth[y, :].astype(float) * factor).astype(np.uint8)

# Merge
b, g, r = cv2.split(img)
rgba = cv2.merge([b, g, r, alpha_smooth])

out_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\tools\test_grabcut.png'
cv2.imwrite(out_path, rgba)
print("Saved test grabcut to", out_path)
