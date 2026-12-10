import json
import os

reg_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\certificates\registry.json'
if os.path.exists(reg_path):
    with open(reg_path, 'r', encoding='utf-8') as f:
        certs = json.load(f)
    print(f"Total certs in registry: {len(certs)}")
    for i, c in enumerate(certs):
        print(f"{i+1}. [{c.get('id')}] {c.get('title')} - {c.get('issuer')} (file: {c.get('file')})")
else:
    print("registry.json not found!")

# Also check O+ Connect files
o_plus = r'C:\Users\Administrator\Documents\O+ Connect'
if os.path.exists(o_plus):
    print("\nFiles in O+ Connect:")
    for f in os.listdir(o_plus):
        print(" -", f)

# Check public/certificates files
pub_certs = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\certificates'
if os.path.exists(pub_certs):
    print("\nFiles in public/certificates:")
    for f in os.listdir(pub_certs):
        print(" -", f)
