"""
Build high-fidelity, authentic 4:3 year card images for Scene 03 (Chrono Timeline).
Reflects Manthan's genuine timeline from 2023 to 2026:
  2023: NFSU-IFSCS Induction & CSI Foundation
  2024: AFIS - Fingerprint Division Internship (DFS Gandhinagar)
  2024+: DFIR & Cyber Forensics Triage
  2025: Ballistic Division Training (FSL Ahmedabad)
  2025+: Evidentrix (Pre-Deploy Tests) & DoodlePing (In Dev)
  2026: Biology & DNA Division Internship (RFSL Surat) + AI Swarms
"""

import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

ROOT = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio"
BRAIN = r"C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5"
OUT = os.path.join(ROOT, "public", "years")

# Authentic source images
FINGERPRINT_CERT = os.path.join(ROOT, "public", "certificates", "cert_dfs_gandhinagar_fingerprint.jpg")
BALLISTICS_CERT = os.path.join(ROOT, "public", "certificates", "cert_fsl_ahmedabad_ballistics.jpg")
RFSL_CERT = os.path.join(ROOT, "public", "certificates", "cert_rfsl_surat_biology_dna.jpg")
CRIME_SCENE_IMG = os.path.join(BRAIN, "college_entrance_crime_scene_1789539390972.jpg")
EVIDENTRIX_IMG = os.path.join(BRAIN, "evidentrix_web_launch_1790774724692.jpg")
RIDGE_IMG = os.path.join(BRAIN, "forensic_ridge_reconstitution_1789538804343.jpg")

CARD_W, CARD_H = 400, 300 # Crisp 4:3 ratio

FONT_PATH = r"C:\Windows\Fonts\consola.ttf"
FONT_BOLD = r"C:\Windows\Fonts\impact.ttf"

def make_chrono_card(filename, bg_path, year_label, title, subtitle, accent_rgb=(255, 140, 40)):
    canvas = Image.new("RGB", (CARD_W, CARD_H), (15, 12, 10))
    
    if bg_path and os.path.exists(bg_path):
        bg = Image.open(bg_path).convert("RGB")
        bw, bh = bg.size
        # Fill cover
        scale = max(CARD_W / bw, CARD_H / bh)
        nw, nh = int(bw * scale), int(bh * scale)
        bg_res = bg.resize((nw, nh), Image.Resampling.LANCZOS)
        ox = (nw - CARD_W) // 2
        oy = (nh - CARD_H) // 2
        bg_crop = bg_res.crop((ox, oy, ox + CARD_W, oy + CARD_H))
        
        # Color grade to warm dark cinematic tone
        arr = np.array(bg_crop).astype(np.float32)
        arr = arr * 0.42 # subtle darken
        arr[:, :, 0] = np.clip(arr[:, :, 0] * 1.15, 0, 255) # warm amber push
        arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.85, 0, 255) # pull blue
        canvas = Image.fromarray(arr.astype(np.uint8))
        
    draw = ImageDraw.Draw(canvas)
    
    # Bottom vignette & top gradient
    grad = Image.new("RGBA", (CARD_W, CARD_H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(grad)
    gdraw.rectangle([0, int(CARD_H * 0.45), CARD_W, CARD_H], fill=(10, 8, 6, 225))
    gdraw.rectangle([0, 0, CARD_W, int(CARD_H * 0.28)], fill=(10, 8, 6, 170))
    # Gaussian blur for soft shadow
    grad = grad.filter(ImageFilter.GaussianBlur(16))
    canvas.paste(grad, (0, 0), grad)
    
    draw = ImageDraw.Draw(canvas)
    
    # Outer micro border
    draw.rounded_rectangle([2, 2, CARD_W - 3, CARD_H - 3], radius=6, outline=(255, 180, 100, 50), width=1)
    
    f_year = ImageFont.truetype(FONT_BOLD, 22)
    f_title = ImageFont.truetype(FONT_BOLD, 19)
    f_sub = ImageFont.truetype(FONT_PATH, 11)
    
    # Top Year Badge
    draw.rectangle([14, 12, 14 + 75, 12 + 24], fill=(25, 18, 14), outline=accent_rgb, width=1)
    draw.text((22, 13), year_label, font=f_year, fill=accent_rgb)
    
    # Bottom text block
    y_text = CARD_H - 58
    draw.text((16, y_text), title.upper(), font=f_title, fill=(255, 245, 235))
    draw.text((16, y_text + 24), subtitle, font=f_sub, fill=(210, 180, 150))
    
    # Corner accent line
    draw.line([CARD_W - 30, CARD_H - 6, CARD_W - 6, CARD_H - 6], fill=accent_rgb, width=2)
    
    out_path = os.path.join(OUT, filename)
    canvas.save(out_path, "JPEG", quality=95)
    print(f"Generated Chrono card: {filename}")

def build_all():
    milestones = [
        ("2023.jpg", CRIME_SCENE_IMG, "2023", "NFSU CSI GENESIS", "NSIT-IFSCS · Physical Evidence & Scene Methods", (255, 160, 50)),
        ("2024.jpg", FINGERPRINT_CERT, "2024", "AFIS FINGERPRINT LAB", "DFS Gandhinagar · Dactyloscopy & ACE-V", (255, 120, 40)),
        ("2024_plus.jpg", RIDGE_IMG, "2024+", "DFIR & CYBER TRIAGE", "Disk Acquisition, RAM Carving & OSINT", (245, 180, 60)),
        ("2025.jpg", BALLISTICS_CERT, "2025", "FSL BALLISTICS LAB", "FSL Ahmedabad · Firearm Striation & Trajectory", (255, 110, 30)),
        ("2025_plus.jpg", EVIDENTRIX_IMG, "2025+", "PLATFORM INCEPTION", "Evidentrix Pre-Deploy & DoodlePing Dev", (255, 140, 50)),
        ("2026.jpg", RFSL_CERT, "2026", "RFSL SURAT DNA & AI", "Regional FSL Surat · Serology & FastMCP Swarms", (255, 180, 70)),
    ]
    for fn, bg, yr, title, sub, col in milestones:
        make_chrono_card(fn, bg, yr, title, sub, col)

if __name__ == "__main__":
    build_all()
    print("All Chrono 4:3 cards successfully created!")
