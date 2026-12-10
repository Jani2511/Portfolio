import os
from PIL import Image
import numpy as np

target_path = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5\.user_uploaded\media_1793222227026_a08ea14d.png'
target_im = Image.open(target_path).convert('RGB')
target_arr = np.array(target_im.resize((64, 64)))

search_dirs = [
    r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio',
    r'C:\Users\Administrator\Desktop',
    r'C:\Users\Administrator\Documents\O+ Connect',
    r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5'
]

matches = []

for sdir in search_dirs:
    for root, dirs, files in os.walk(sdir):
        for f in files:
            if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')) and not f.startswith('media_'):
                p = os.path.join(root, f)
                try:
                    im = Image.open(p).convert('RGB')
                    arr = np.array(im.resize((64, 64)))
                    diff = np.mean(np.abs(arr.astype(float) - target_arr.astype(float)))
                    if diff < 60:
                        matches.append((diff, p, im.size))
                except Exception:
                    pass

matches.sort()
print(f"Top matches (target size={target_im.size}):")
for diff, p, sz in matches[:15]:
    print(f"diff={diff:.2f}: {p} (size={sz})")
