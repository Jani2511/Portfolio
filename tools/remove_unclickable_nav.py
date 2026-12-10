import os
import re

p = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\index.html"
with open(p, "r", encoding="utf-8") as f:
    c = f.read()

# Pattern for <nav class="hdr__nav">...</nav>
nav_pattern = r'\s*<nav class="hdr__nav" aria-label="Primary">.*?</nav>'
c = re.sub(nav_pattern, '', c, flags=re.DOTALL)

# Pattern for burger button
burger_pattern = r'\s*<button class="hdr__burger".*?</button>'
c = re.sub(burger_pattern, '', c, flags=re.DOTALL)

# Pattern for mobile menu
menu_pattern = r'\s*<nav class="menu" id="menu".*?</nav>'
c = re.sub(menu_pattern, '', c, flags=re.DOTALL)

with open(p, "w", encoding="utf-8") as f:
    f.write(c)

print("Cleaned index.html: Removed all unclickable nav items, burger, and menu!")
