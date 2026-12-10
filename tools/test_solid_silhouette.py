import cv2
import numpy as np
from PIL import Image

src_path = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5\manthan_executive_pure_black_1793224192461.jpg'
img = cv2.imread(src_path)
h, w = img.shape[:2]
print(f"Image shape: {w}x{h}")

# In manthan_executive_pure_black, where does the background end and hair start?
# At each y, find leftmost and rightmost pixel with max_channel > 12
silhouette_left = np.zeros(h, dtype=int)
silhouette_right = np.zeros(h, dtype=int)

for y in range(h):
    row = np.max(img[y, :], axis=1)
    bright_indices = np.where(row > 12)[0]
    if len(bright_indices) > 0:
        silhouette_left[y] = bright_indices[0]
        silhouette_right[y] = bright_indices[-1]
    else:
        silhouette_left[y] = w // 2
        silhouette_right[y] = w // 2

# Create solid 255 alpha mask between left and right silhouette
mask = np.zeros((h, w), dtype=np.uint8)
for y in range(h):
    if silhouette_right[y] > silhouette_left[y]:
        mask[y, silhouette_left[y]:silhouette_right[y] + 1] = 255

# Morphological closing to seal any small outer hair crevices
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

# Gaussian blur for soft natural photographic edge
mask_soft = cv2.GaussianBlur(mask, (5, 5), 0)

# Smooth bottom fade in lower 15%
fade_h = int(h * 0.15)
for y in range(h - fade_h, h):
    factor = 1.0 - ((y - (h - fade_h)) / fade_h) ** 1.3
    mask_soft[y, :] = (mask_soft[y, :].astype(float) * factor).astype(np.uint8)

# Check beard alpha
beard_alpha = mask_soft[int(h * 0.40), w // 2]
suit_alpha = mask_soft[int(h * 0.70), w // 2]
print(f"Beard center alpha: {beard_alpha} (MUST BE 255!)")
print(f"Suit center alpha: {suit_alpha} (MUST BE 255!)")

b, g, r = cv2.split(img)
rgba = cv2.merge([b, g, r, mask_soft])
test_out = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\tools\solid_alpha_test.png'
cv2.imwrite(test_out, rgba)
print(f"Saved test to {test_out}")
