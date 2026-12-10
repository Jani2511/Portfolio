import os
from PIL import Image

folder = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\certificates'
files = [
    'cert_data_literacy.jpg',
    'cert_ai_ab_testing.jpg',
    'cert_sql_intro.jpg',
    '1789919368350.jpg',
    '1789919368707.jpg',
    'certificate.jpg',
    'certificate (1).jpg',
    'certificate (2).jpg',
    'IMG-20260923-WA0007.jpg',
    'IMG20240531124807.jpg',
    'pic_20260925173113_0.jpg',
    'Screenshot_2025-06-17-23-49-55-73_6431dcd7adc47d9b8b1ef172f656a796.jpg',
    'Screenshot_2026-08-21-01-12-18-73_254de13a4bc8758c9908fff1f73e3725.jpg'
]

for f in files:
    p = os.path.join(folder, f)
    if os.path.exists(p):
        try:
            im = Image.open(p)
            print(f"{f}: size={im.size}, mode={im.mode}")
        except Exception as e:
            print(f"{f}: Error opening: {e}")
    else:
        print(f"{f}: DOES NOT EXIST")
