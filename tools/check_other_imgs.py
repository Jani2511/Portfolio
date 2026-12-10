import os
from PIL import Image

folder = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\certificates'
names = [
    'IMG-20260923-WA0007.jpg',
    'IMG20240531124807.jpg',
    'pic_20260925173113_0.jpg',
    'Screenshot_2025-06-17-23-49-55-73_6431dcd7adc47d9b8b1ef172f656a796.jpg',
    'Screenshot_2026-08-21-01-12-18-73_254de13a4bc8758c9908fff1f73e3725.jpg'
]

# Let's see if we can check where cert_dfs_gandhinagar_fingerprint etc came from:
# IMG20240531124807 is May 31 2024 (DFS Gandhinagar internship letter was May 2024!)
for n in names:
    p = os.path.join(folder, n)
    if os.path.exists(p):
        im = Image.open(p)
        print(f"{n}: size={im.size}")
