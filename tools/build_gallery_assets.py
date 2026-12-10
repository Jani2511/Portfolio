"""
Generates 12 Real Forensic & AI Project Cards and the 3D Digital Twin Avatar for Scene 4 (Gallery).
Accurately reflects project statuses:
- Evidentrix AI: Pre-Deployment Testing (Pre-deploy tests in progress)
- DoodlePing: Under Development (Flutter engine active development)
- AFIS Fingerprint Division: Directorate of Forensic Science (DFS) Gandhinagar, Gujarat
"""

import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

BASE_DIR = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio"
BRAIN_DIR = r"C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5"
OUT_DIR = os.path.join(BASE_DIR, "public", "projects")

AVATAR_3D_PATH = os.path.join(BRAIN_DIR, "manthan_jani_3d_avatar_png_1793210657013.jpg")
EVIDENTRIX_IMG = os.path.join(BRAIN_DIR, "evidentrix_web_launch_1790774724692.jpg")
FINGERPRINT_CERT = os.path.join(BASE_DIR, "public", "certificates", "cert_dfs_gandhinagar_fingerprint.jpg")
BALLISTICS_CERT = os.path.join(BASE_DIR, "public", "certificates", "cert_fsl_ahmedabad_ballistics.jpg")
RFSL_CERT = os.path.join(BASE_DIR, "public", "certificates", "cert_rfsl_surat_biology_dna.jpg")
AWARD_CERT = os.path.join(BASE_DIR, "public", "certificates", "cert_crime_scene_excellence.jpg")

FONT_TITLE = r"C:\Windows\Fonts\impact.ttf"
FONT_TEXT = r"C:\Windows\Fonts\consola.ttf"

def make_3d_person():
    print("Building 3D avatar person.png...")
    img = Image.open(AVATAR_3D_PATH).convert("RGB")
    W, H = img.size
    
    target_w, target_h = 160, 335
    target_aspect = target_w / target_h
    
    crop_h = int(H * 0.90)
    crop_w = int(crop_h * target_aspect)
    crop_x = (W - crop_w) // 2
    crop_y = int(H * 0.03)
    
    cropped = img.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
    resized = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    arr = np.array(resized).astype(np.float32)
    lum = (arr[:, :, 0] * 0.299 + arr[:, :, 1] * 0.587 + arr[:, :, 2] * 0.114)
    alpha = np.clip((lum - 8.0) / 14.0, 0.0, 1.0)
    alpha[:12, :] = 0.0
    
    fade_start = int(target_h * 0.76)
    for y in range(fade_start, target_h):
        f = 1.0 - ((y - fade_start) / (target_h - fade_start))
        f = f * f * (3 - 2 * f)
        alpha[y, :] *= f
        
    rgba = np.zeros((target_h, target_w, 4), dtype=np.float32)
    for c in range(3):
        rgba[:, :, c] = arr[:, :, c] * alpha
    rgba[:, :, 3] = alpha * 255.0
    
    out_img = Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8))
    out_path = os.path.join(OUT_DIR, "person.png")
    out_img.save(out_path, "PNG")
    print("Saved pristine 3D person.png to", out_path)

def render_cyber_card(size, tag, title, subtitle, bg_image=None, accent_color=(225, 29, 72)):
    w, h = size
    card = Image.new("RGBA", (w, h), (10, 10, 14, 255))
    
    if bg_image and os.path.exists(bg_image):
        bg = Image.open(bg_image).convert("RGB")
        bg_w, bg_h = bg.size
        scale = max(w / bg_w, h / bg_h)
        nw, nh = int(bg_w * scale), int(bg_h * scale)
        bg_resized = bg.resize((nw, nh), Image.Resampling.LANCZOS)
        ox = (nw - w) // 2
        oy = (nh - h) // 2
        bg_cropped = bg_resized.crop((ox, oy, ox + w, oy + h))
        
        bg_arr = np.array(bg_cropped).astype(np.float32) * 0.42
        card = Image.fromarray(bg_arr.astype(np.uint8)).convert("RGBA")
    
    # Ambient corner gradient
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.rectangle([0, h - int(h*0.4), w, h], fill=(0, 0, 0, 210))
    gdraw.ellipse([-50, -50, int(w*0.8), int(h*0.8)], fill=(accent_color[0], accent_color[1], accent_color[2], 50))
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    card.paste(glow, (0, 0), glow)
    
    draw = ImageDraw.Draw(card)
    
    # Outer border
    draw.rounded_rectangle([1, 1, w - 2, h - 2], radius=6, outline=(255, 255, 255, 35), width=1)
    # Accent top border
    draw.line([6, 2, min(w - 6, 85), 2], fill=accent_color, width=2)
    
    # Fonts
    f_tag = ImageFont.truetype(FONT_TEXT, max(10, int(h * 0.055)))
    f_title = ImageFont.truetype(FONT_TITLE, max(14, int(h * 0.125)))
    f_sub = ImageFont.truetype(FONT_TEXT, max(9, int(h * 0.048)))
    
    pad_x = max(12, int(w * 0.06))
    
    # Tag with glowing dot
    y_pos = max(10, int(h * 0.08))
    draw.ellipse([pad_x, y_pos + 3, pad_x + 5, y_pos + 8], fill=accent_color)
    draw.text((pad_x + 10, y_pos), tag, font=f_tag, fill=accent_color)
    
    # Title
    y_pos += int(h * 0.10)
    draw.text((pad_x, y_pos), title.upper(), font=f_title, fill=(245, 245, 250, 255))
    
    # Subtitle
    y_pos += int(h * 0.14)
    draw.text((pad_x, y_pos), subtitle, font=f_sub, fill=(185, 185, 195, 240))
    
    # Subtle corner data telemetry
    f_tele = ImageFont.truetype(FONT_TEXT, 9)
    draw.text((w - 55, h - 18), "SYS//OK", font=f_tele, fill=(100, 100, 120, 180))
    
    return card

def build_all_cards():
    cards_meta = [
        # id, size, tag, title, sub, bg, color
        ("p01_timeless", (384, 273), "PRE-DEPLOY TESTING", "EVIDENTRIX AI", "3D Scene Sim · Pre-Deploy Validation", EVIDENTRIX_IMG, (245, 158, 11)),
        ("p02_game", (428, 269), "UNDER DEVELOPMENT", "DOODLEPING", "Flutter Mobile Engine in Active Dev", None, (59, 130, 246)),
        ("p03_build", (471, 288), "FASTMCP SERVER", "HEXSTRIKE AI", "Autonomous Cyber Recon & Attack Surface", None, (239, 68, 68)),
        ("p04_driven", (460, 377), "AI VISION", "EVIDENCE OCR", "Toxicology & Scanned Document Intelligence", None, (168, 85, 247)),
        ("p05_ideas", (232, 198), "SECURITY SHIELD", "API SENTINEL", "Zero-Dep Schema Regression Guard", None, (34, 197, 94)),
        ("p06_sound", (173, 203), "DFS GANDHINAGAR", "AFIS FINGERPRINT", "D.F.S. Fingerprint Bureau (17 Days)", FINGERPRINT_CERT, (249, 115, 22)),
        ("p07_food", (211, 204), "GOVT FSL LAB", "FSL BALLISTICS", "Cartridge Evaluation & Striation Lab", BALLISTICS_CERT, (249, 115, 22)),
        ("p08_travel", (195, 206), "GOVT OF GUJARAT", "RFSL SURAT DNA", "Serology & Biological Evidence Lab", RFSL_CERT, (236, 72, 153)),
        ("p09_space", (231, 208), "DFIR SENTINEL", "CHAIN OF CUSTODY", "Tamper-Evident SHA-256 Custody Hash", None, (6, 182, 212)),
        ("p10_play", (355, 242), "PRODUCTION ACTIVE", "3 AI AUTOMATIONS", "Evidentrix, HexStrike & Sentinel Bridge", None, (244, 63, 94)),
        ("p11_cleaner", (345, 243), "GITHUB PUBLISHED", "10+ WEB PLATFORMS", "High-Performance Modern Web Architectures", None, (16, 185, 129)),
        ("p12_steps", (325, 234), "NATIONAL WINNER", "FORENSIGHT 2026", "Crime Scene Excellence Award Winner", AWARD_CERT, (250, 204, 21)),
    ]
    
    for cid, size, tag, title, sub, bg, col in cards_meta:
        card = render_cyber_card(size, tag, title, sub, bg, col)
        out_p = os.path.join(OUT_DIR, f"{cid}.png")
        card.save(out_p, "PNG")
        print(f"Generated {cid}.png ({size[0]}x{size[1]})")

if __name__ == "__main__":
    make_3d_person()
    build_all_cards()
    print("All gallery assets updated with Manthan's real projects & 3D model!")
