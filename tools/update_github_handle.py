import os

# 1. Update index.html
html_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\index.html'
with open(html_path, 'r', encoding='utf-8') as f:
    html_content = f.read()

# Replace schema JSON-LD
html_content = html_content.replace(
    '"https://github.com/manthan-jani"',
    '"https://github.com/jani2511"'
)

# Replace footer link
html_content = html_content.replace(
    'href="https://github.com/manthan-jani"',
    'href="https://github.com/jani2511"'
)

# Add GitHub to dossier header if not already there
old_dossier_contact = '<small>Surat, Gujarat, India · <a href="mailto:mjani9098@gmail.com" style="color: #60a5fa;">mjani9098@gmail.com</a> · +91 8401580182 · <a href="https://www.linkedin.com/in/manthan-jani-ab368830a" target="_blank" style="color: #60a5fa;">linkedin.com/in/manthan-jani-ab368830a</a></small>'
new_dossier_contact = '<small>Surat, Gujarat, India · <a href="mailto:mjani9098@gmail.com" style="color: #60a5fa;">mjani9098@gmail.com</a> · +91 8401580182 · <a href="https://github.com/jani2511" target="_blank" style="color: #60a5fa;">github.com/jani2511</a> · <a href="https://www.linkedin.com/in/manthan-jani-ab368830a" target="_blank" style="color: #60a5fa;">linkedin.com/in/manthan-jani-ab368830a</a></small>'

if old_dossier_contact in html_content:
    html_content = html_content.replace(old_dossier_contact, new_dossier_contact)
    print("Added GitHub link to Dossier header in index.html")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html_content)
print("Updated index.html successfully")

# 2. Update src/lib/vault.js
vault_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\lib\vault.js'
with open(vault_path, 'r', encoding='utf-8') as f:
    vault_content = f.read()

old_vault_li = 'LinkedIn: https://www.linkedin.com/in/manthan-jani-ab368830a'
new_vault_li = 'GitHub: https://github.com/jani2511 | LinkedIn: https://www.linkedin.com/in/manthan-jani-ab368830a'

if old_vault_li in vault_content:
    vault_content = vault_content.replace(old_vault_li, new_vault_li)
    print("Updated cvText in vault.js with GitHub link")

with open(vault_path, 'w', encoding='utf-8') as f:
    f.write(vault_content)
print("Updated vault.js successfully")
