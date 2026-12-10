import os

p = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\scene3\boot3.js"
with open(p, "r", encoding="utf-8") as f:
    c = f.read()

old_str = 'src="public/years/${y.year}.jpg"'
new_str = 'src="public/years/${y.img || (String(y.year).replace(\'+\', \'_plus\') + \'.jpg\')}"'

if old_str in c:
    c = c.replace(old_str, new_str)
    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print("Replaced successfully in boot3.js")
else:
    print("old_str not found")
