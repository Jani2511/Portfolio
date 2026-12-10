import os
from PIL import Image

for f in ['Footer image.jpg', 'footer 2nd image.jpg', 'public/fin/plate.jpg', 'public/fin/man.png']:
    p = os.path.join(r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio', f)
    if os.path.exists(p):
        im = Image.open(p)
        print(f"{f}: size={im.size}, mode={im.mode}")
    else:
        print(f"{f}: NOT FOUND")
