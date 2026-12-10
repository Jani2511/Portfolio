import os
from PIL import Image

p1 = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\certificates\IMG-20260923-WA0007.jpg'
p2 = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\manthan_real_cutout.png'
p3 = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5\.user_uploaded\media_1793219384056_99bff72f.jpg'

for p in [p1, p2, p3]:
    if os.path.exists(p):
        im = Image.open(p)
        print(f"{p}: size={im.size}, mode={im.mode}")
