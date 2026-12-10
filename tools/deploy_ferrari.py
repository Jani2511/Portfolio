import os
import shutil
from PIL import Image

src_img = r'C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5\ferrari_manthan_1793221342410.jpg'
dest_root = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'

im = Image.open(src_img)
print(f"Generated Ferrari image size: {im.size}, mode: {im.mode}")

# Target paths:
# 1. 'footer 2nd image.jpg' in root
# 2. 'public/fin/frame2.jpg'
dest_1 = os.path.join(dest_root, 'footer 2nd image.jpg')
dest_2 = os.path.join(dest_root, 'public', 'fin', 'frame2.jpg')

# Backup original footer 2nd image
orig_backup = os.path.join(dest_root, 'footer 2nd image.orig.jpg')
if not os.path.exists(orig_backup) and os.path.exists(dest_1):
    shutil.copy2(dest_1, orig_backup)
    print("Backed up original footer 2nd image.jpg")

# Copy the new generated image
shutil.copy2(src_img, dest_1)
print(f"Copied to {dest_1}")

shutil.copy2(src_img, dest_2)
print(f"Copied to {dest_2}")
