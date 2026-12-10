with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

hdr_start = content.find('<header class="hdr" id="hdr">')
hdr_end = content.find('</header>') + len('</header>')

if hdr_start == -1 or hdr_end == -1:
    print("Could not find header block")
    exit(1)

hdr_block = content[hdr_start:hdr_end]
content_without_hdr = content[:hdr_start] + content[hdr_end:]

target = '<div class="stage-wrap">'
if target not in content_without_hdr:
    print("Target stage-wrap not found")
    exit(1)

new_content = content_without_hdr.replace(target, hdr_block + '\n\n' + target, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Successfully relocated header outside stage-wrap in index.html!")
