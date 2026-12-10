import os

# 1. Update src/scene3/layout3.js
layout3_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\scene3\layout3.js'
with open(layout3_path, 'r', encoding='utf-8') as f:
    layout3_content = f.read()

old_2026 = """  {
    year: 2026,
    key: 'Autonomous Horizon',
    lines: ['RFSL Surat DNA & Serology', 'AI Multi-Agent Swarms', 'NFSU Class of 2026'],
    img: '2026.jpg',
  },"""

new_2026 = """  {
    year: 2026,
    key: 'Autonomous Horizon',
    lines: ['B.Sc. Forensic Graduated', 'M.Sc. Cyber Forensics 1st Sem', 'RFSL Surat & AI Agents'],
    img: '2026.jpg',
  },"""

if old_2026 in layout3_content:
    layout3_content = layout3_content.replace(old_2026, new_2026)
    with open(layout3_path, 'w', encoding='utf-8') as f:
        f.write(layout3_content)
    print("Updated layout3.js successfully")
else:
    print("WARNING: old_2026 not found in layout3.js")

# 2. Update src/lib/vault.js
vault_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\lib\vault.js'
with open(vault_path, 'r', encoding='utf-8') as f:
    vault_content = f.read()

old_cv_hdr = """    const cvText = `# CURRICULUM VITAE — JANI MATHAN BHARATKUMAR (MANTHAN JANI)
Title: Forensic Science Student & Autonomous AI / Web Architect
Affiliation: NSIT-IFSCS (Affiliated to National Forensic Sciences University - NFSU) | Class of 2026
Location: Surat, Gujarat, India | Email: mjani9098@gmail.com | Phone: +91 8401580182
GitHub: https://github.com/jani2511 | LinkedIn: https://www.linkedin.com/in/manthan-jani-ab368830a

---

## PROFESSIONAL SUMMARY
B.Sc. Forensic Science investigator bridging physical crime scene forensics with autonomous AI systems and high-performance web architectures. Built 3 production AI automations and 10+ custom web platforms on GitHub."""

new_cv_hdr = """    const cvText = `# CURRICULUM VITAE — JANI MATHAN BHARATKUMAR (MANTHAN JANI)
Title: M.Sc. Cyber Forensics Scholar & Autonomous AI / Web Architect
Affiliation: National Forensic Sciences University (NFSU) / NSIT-IFSCS
Location: Surat, Gujarat, India | Email: mjani9098@gmail.com | Phone: +91 8401580182
GitHub: https://github.com/jani2511 | LinkedIn: https://www.linkedin.com/in/manthan-jani-ab368830a

---

## PROFESSIONAL SUMMARY
Cyber Forensics post-graduate scholar (M.Sc. Cyber Forensics, 1st Semester) and B.Sc. Forensic Science graduate (Completed June 2026, NFSU-affiliated) bridging physical crime scene forensics with autonomous AI systems, digital forensics (DFIR), and high-performance web architectures. Built 3 production AI automations and 10+ custom web platforms on GitHub.

## ACADEMIC CREDENTIALS
1. M.Sc. Forensic Science (Cyber Forensics Specialization) — 2026 to 2028
   - National Forensic Sciences University (NFSU) / NSIT-IFSCS
   - Status: Active Scholar (1st Semester, Expected Completion: June 2028)
   - Focus: Digital Evidence Acquisition, DFIR, Network Forensics, Penetration Testing & Incident Response
2. B.Sc. Forensic Science — Completed June 2026
   - Narnarayan Shastri Institute of Technology - IFSCS (Affiliated to NFSU, Ministry of Home Affairs)
   - Comprehensive practical training in physical crime scene management, ACE-V dactyloscopy, ballistics & serology"""

if old_cv_hdr in vault_content:
    vault_content = vault_content.replace(old_cv_hdr, new_cv_hdr)
    with open(vault_path, 'w', encoding='utf-8') as f:
        f.write(vault_content)
    print("Updated vault.js cvText successfully")
else:
    print("WARNING: old_cv_hdr not found in vault.js")
