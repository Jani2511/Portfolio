"""
Generates pixel-perfect cinematic assets for Manthan Jani:
1. public/fin/plate.jpg - "MANTHAN" in giant distressed crimson/white typography with red atmospheric smoke.
2. public/fin/man.png - High-res premultiplied cutout (450x730) with zero gray halo and soft bottom fade.
3. public/projects/person.png - Clean gallery cutout (160x335) with soft bottom fade.
4. public/years/figure.png - Clean timeline cutout (123x317) with soft bottom fade.
"""

import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

BASE_DIR = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio"
CUTOUT_PATH = os.path.join(BASE_DIR, "public", "manthan_real_cutout.png")

def make_plate():
    W, H = 1600, 900
    # Create dark atmospheric background with radial red glow
    plate = Image.new("RGB", (W, H), (6, 2, 3))
    
    # Generate foggy radial glow
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    
    # Multi-layered elliptical glows
    gdraw.ellipse([200, 50, 1400, 850], fill=(160, 20, 20, 180))
    gdraw.ellipse([400, 150, 1200, 750], fill=(220, 30, 30, 140))
    gdraw.ellipse([500, 200, 1100, 700], fill=(255, 60, 40, 100))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    
    plate.paste(glow, (0, 0), glow)
    
    # Draw huge "MANTHAN" text
    font_path = r"C:\Windows\Fonts\impact.ttf"
    font_size = 530
    font = ImageFont.truetype(font_path, font_size)
    
    text = "MANTHAN"
    txt_img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tdraw = ImageDraw.Draw(txt_img)
    
    # Calculate text bounding box
    bbox = tdraw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    tx = (W - tw) // 2
    ty = (H - th) // 2 - 20
    
    # Outer crimson neon glow for text
    glow_text = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gtdraw = ImageDraw.Draw(glow_text)
    gtdraw.text((tx, ty), text, font=font, fill=(225, 29, 72, 230))
    glow_text = glow_text.filter(ImageFilter.GaussianBlur(28))
    plate.paste(glow_text, (0, 0), glow_text)
    
    # Inner white/light-grey text with subtle vertical gradient
    tdraw.text((tx, ty), text, font=font, fill=(245, 240, 240, 255))
    
    # Convert text to numpy to apply texture and vertical shading
    t_arr = np.array(txt_img).astype(np.float32)
    # Gradient: pure bright white at top, subtle crimson tint at bottom
    for y in range(H):
        factor = y / H
        t_arr[y, :, 0] *= (1.0 - factor * 0.15)
        t_arr[y, :, 1] *= (1.0 - factor * 0.40)
        t_arr[y, :, 2] *= (1.0 - factor * 0.40)
    
    shaded_text = Image.fromarray(np.clip(t_arr, 0, 255).astype(np.uint8))
    plate.paste(shaded_text, (0, 0), shaded_text)
    
    # Add subtle film grain / distress texture
    noise = np.random.normal(0, 8, (H, W, 3))
    p_arr = np.array(plate).astype(np.float32) + noise
    plate = Image.fromarray(np.clip(p_arr, 0, 255).astype(np.uint8))
    
    out_path = os.path.join(BASE_DIR, "public", "fin", "plate.jpg")
    plate.save(out_path, quality=95)
    print("Saved plate.jpg with MANTHAN wordmark to", out_path)

def make_man_cutout():
    # 450x730 for finale
    target_w, target_h = 450, 730
    src = Image.open(CUTOUT_PATH).convert("RGBA")
    
    # Crop to subject and resize
    # The subject in manthan_real_cutout.png is roughly top 85%
    w, h = src.size
    aspect = target_w / target_h
    crop_w = int(h * aspect)
    crop_x = (w - crop_w) // 2
    
    cropped = src.crop((max(0, crop_x), 0, min(w, crop_x + crop_w), h))
    resized = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    arr = np.array(resized).astype(np.float32)
    
    # Ensure zero grey halo: premultiply RGB with Alpha
    alpha = arr[:, :, 3] / 255.0
    for c in range(3):
        arr[:, :, c] = arr[:, :, c] * alpha
        
    # Soft fade bottom 25%
    fade_start = int(target_h * 0.72)
    for y in range(fade_start, target_h):
        f = 1.0 - ((y - fade_start) / (target_h - fade_start))
        f = f * f * (3 - 2 * f) # Hermite
        arr[y, :, 3] *= f
        for c in range(3):
            arr[y, :, c] *= f
            
    out_img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    out_path = os.path.join(BASE_DIR, "public", "fin", "man.png")
    out_img.save(out_path, "PNG")
    print("Saved clean premultiplied man.png to", out_path)

def make_gallery_person():
    # 160x335 for scene 4 gallery
    target_w, target_h = 160, 335
    src = Image.open(CUTOUT_PATH).convert("RGBA")
    w, h = src.size
    aspect = target_w / target_h
    crop_w = int(h * aspect)
    crop_x = (w - crop_w) // 2
    
    cropped = src.crop((max(0, crop_x), 0, min(w, crop_x + crop_w), h))
    resized = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    arr = np.array(resized).astype(np.float32)
    alpha = arr[:, :, 3] / 255.0
    for c in range(3):
        arr[:, :, c] = arr[:, :, c] * alpha
        
    fade_start = int(target_h * 0.70)
    for y in range(fade_start, target_h):
        f = 1.0 - ((y - fade_start) / (target_h - fade_start))
        f = f * f * (3 - 2 * f)
        arr[y, :, 3] *= f
        for c in range(3):
            arr[y, :, c] *= f
            
    out_img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    out_path = os.path.join(BASE_DIR, "public", "projects", "person.png")
    out_img.save(out_path, "PNG")
    print("Saved clean person.png to", out_path)

def make_years_figure():
    # 123x317 for scene 3 timeline
    target_w, target_h = 123, 317
    src = Image.open(CUTOUT_PATH).convert("RGBA")
    w, h = src.size
    aspect = target_w / target_h
    crop_w = int(h * aspect)
    crop_x = (w - crop_w) // 2
    
    cropped = src.crop((max(0, crop_x), 0, min(w, crop_x + crop_w), h))
    resized = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    arr = np.array(resized).astype(np.float32)
    alpha = arr[:, :, 3] / 255.0
    for c in range(3):
        arr[:, :, c] = arr[:, :, c] * alpha
        
    fade_start = int(target_h * 0.70)
    for y in range(fade_start, target_h):
        f = 1.0 - ((y - fade_start) / (target_h - fade_start))
        f = f * f * (3 - 2 * f)
        arr[y, :, 3] *= f
        for c in range(3):
            arr[y, :, c] *= f
            
    out_img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    out_path = os.path.join(BASE_DIR, "public", "years", "figure.png")
    out_img.save(out_path, "PNG")
    print("Saved clean figure.png to", out_path)

if __name__ == "__main__":
    make_plate()
    make_man_cutout()
    make_gallery_person()
    make_years_figure()
    print("All cinematic assets regenerated successfully!")
