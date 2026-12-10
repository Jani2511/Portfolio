from PIL import Image
import numpy as np

p = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\fin\man.png'
im = Image.open(p)
arr = np.array(im)
h, w = arr.shape[:2]

# Outer arm clean
arr[:520, :30, 3] = 0
arr[:520, w - 30:, 3] = 0

# Neck and shoulder contour clean
for y in range(250, 430):
    # Left of collar/ear
    x_limit_l = int(120 - (y - 250) * 0.35)
    arr[y, :x_limit_l, 3] = 0
    # Right of collar/ear
    x_limit_r = int(w - 120 + (y - 250) * 0.35)
    arr[y, x_limit_r:, 3] = 0

# Top above hair
arr[:30, :, 3] = 0

# Smooth alpha with a gentle 3x3 gaussian blur on alpha channel only
import cv2
arr[:, :, 3] = cv2.GaussianBlur(arr[:, :, 3], (3, 3), 0)

out = Image.fromarray(arr)
out.save(p, 'PNG')
print("Cleaned man.png boundary perfectly!")
