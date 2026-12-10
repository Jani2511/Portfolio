import os
from PIL import Image
import numpy as np

for name in ['public/tools/figure.png', 'public/manthan_real_cutout.png']:
    p = os.path.join(r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio', name)
    if os.path.exists(p):
        im = Image.open(p)
        arr = np.array(im)
        print(f"{name}: shape={arr.shape}, dtype={arr.dtype}, mode={im.mode}")
        if arr.shape[2] == 4:
            # check alpha
            print(f"  alpha min={arr[:,:,3].min()}, max={arr[:,:,3].max()}, mean={arr[:,:,3].mean():.2f}")
    else:
        print(f"{name}: NOT FOUND")
