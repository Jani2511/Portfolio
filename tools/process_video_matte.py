# -*- coding: utf-8 -*-
"""
Automated Video Alpha Matte Processor for Manthan Cinematic Portfolio.
Converts any raw walking video (e.g. from Kling AI, Runway, Luma) on black background
into a side-by-side [RGB (left) | Alpha Mask (right)] 1440x1280 MP4 and WebM video
compatible with the Three.js / WebGL transparent video shader.
"""
import os
import sys
import cv2
import numpy as np

def process_video(input_path, output_mp4, output_webm=None, target_w=720, target_h=1280):
    if not os.path.exists(input_path):
        print(f"Error: Input video not found at {input_path}")
        return False

    cap = cv2.VideoCapture(input_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"Processing {input_path} ({total_frames} frames @ {fps} fps)...")

    out_w = target_w * 2  # 1440
    out_h = target_h      # 1280

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_mp4, fourcc, fps, (out_w, out_h))

    frame_idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Resize to target half-width
        rgb_half = cv2.resize(frame, (target_w, target_h), interpolation=cv2.INTER_AREA)

        # Convert to grayscale for alpha matte extraction
        gray = cv2.cvtColor(rgb_half, cv2.COLOR_BGR2GRAY)
        
        # Smooth slight noise
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # Soft threshold alpha matte: pixels above black are opaque
        # Values 0-10 -> 0 (transparent), values 40+ -> 255 (solid)
        alpha = np.clip((blurred.astype(np.float32) - 8.0) * (255.0 / 35.0), 0, 255).astype(np.uint8)
        
        # Morphological closing to ensure body/suit interior is 100% solid
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
        alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, kernel)

        # Make 3-channel matte for video output
        matte_half = cv2.merge([alpha, alpha, alpha])

        # Side by side [RGB | Alpha]
        composite = np.hstack([rgb_half, matte_half])
        out.write(composite)

        frame_idx += 1
        if frame_idx % 20 == 0:
            print(f"Rendered frame {frame_idx}/{total_frames}...")

    cap.release()
    out.release()
    print(f"Successfully generated side-by-side transparent video at: {output_mp4}")
    return True

if __name__ == "__main__":
    raw_file = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\media\hero_raw.mp4"
    out_file = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\media\hero.mp4"
    if len(sys.argv) > 1:
        raw_file = sys.argv[1]
    if len(sys.argv) > 2:
        out_file = sys.argv[2]
    process_video(raw_file, out_file)
