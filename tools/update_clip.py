p = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\lib\clip.js"
with open(p, "r", encoding="utf-8") as f:
    c = f.read()

target = "    v.disablePictureInPicture = true;\n"
replacement = "    v.disablePictureInPicture = true;\n    v.playbackRate = 1.15;\n"

if target in c:
    c = c.replace(target, replacement)
    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print("Added playbackRate in clip.js")
else:
    print("Target not found")
