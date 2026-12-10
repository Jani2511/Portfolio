# -*- coding: utf-8 -*-
from google import genai
from google.genai import types
from PIL import Image
import os

client = genai.Client()
ref_path = r"C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5\.user_uploaded\media_1793219384056_99bff72f.jpg"
ref_img = Image.open(ref_path)

prompt = """A high-end editorial three-quarter body studio portrait of the exact same South Asian Indian man shown in the reference image.
Maintain exact facial features, warm skin tone, neatly trimmed dark beard and mustache, natural textured dark wavy hair with clean side taper, and his signature thin metallic double-bridge spectacles.
He has a warm, confident, charming subtle smile looking directly into the camera lens.
OUTFIT: He is wearing an iconic retro-luxury full-white bespoke Italian suit: an off-white cream / ivory tailored suit blazer with sharp peak lapels, matching crisp cream trousers, and an open-collar dark silk dress shirt underneath.
POSE: Centered three-quarter standing pose, one hand casually in trouser pocket, the other holding a sleek slim digital tablet.
BACKGROUND: Solid pitch-black studio background with subtle warm golden edge rim lighting tracing his shoulders and the crisp cream suit fabric.
Ultra-detailed photorealistic 4K studio portrait, 85mm portrait lens."""

models = ['gemini-3.1-flash-lite-image', 'gemini-2.5-flash-image', 'gemini-3-pro-image']
success = False

for model in models:
    try:
        print(f"Attempting {model} with response_modalities=['IMAGE']...", flush=True)
        response = client.models.generate_content(
            model=model,
            contents=[ref_img, prompt],
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE"],
                image_config=types.ImageConfig(
                    aspect_ratio="3:4"
                )
            )
        )
        print(f"Success with {model}!", flush=True)
        for i, part in enumerate(response.parts):
            if part.inline_data:
                img_data = part.inline_data.data
                out_path = r"C:\Users\Administrator\.gemini\antigravity\brain\795deaa4-4152-4c10-8517-5b8c370424f5\manthan_retro_white_suit.png"
                with open(out_path, "wb") as f_out:
                    f_out.write(img_data)
                print(f"Saved image to {out_path}!", flush=True)
                success = True
                break
        if success:
            break
    except Exception as e:
        print(f"{model} failed: {e}", flush=True)

if not success:
    print("All image generation attempts failed.")
