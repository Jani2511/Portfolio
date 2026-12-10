import os

path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\lib\vault.js'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace filter logic
old_filter = """    const list = certificates.filter((c) => {
      if (filter === 'all') return true;
      if (filter === 'gov') return c.type.includes('Government') || c.type.includes('National');
      if (filter === 'ai') return c.type.includes('Artificial Intelligence');
      if (filter === 'code') return c.type.includes('Programming') || c.type.includes('Data') || c.type.includes('Databases') || c.type.includes('Software');
      return true;
    });"""

new_filter = """    const list = certificates.filter((c) => {
      if (filter === 'all') return true;
      if (filter === 'gov') return c.type.includes('Government') || c.type.includes('National') || c.type.includes('Pledge');
      if (filter === 'ai') return c.type.includes('Artificial Intelligence') || c.type.includes('Data Literacy') || c.type.includes('Data Science');
      if (filter === 'code') return c.type.includes('Programming') || c.type.includes('Databases') || c.type.includes('Software') || c.type.includes('SQL');
      if (filter === 'cyber') return c.type.includes('Cybersecurity') || c.skills.some(s => s.toLowerCase().includes('cyber') || s.toLowerCase().includes('hacking') || s.toLowerCase().includes('pentest') || s.toLowerCase().includes('defense'));
      return true;
    });"""

if old_filter in content:
    content = content.replace(old_filter, new_filter)
    print("Replaced filter logic successfully")
else:
    print("WARNING: old_filter not found!")

# Replace cvText
old_cv = """    const cvText = `# CURRICULUM VITAE — JANI MATHAN BHARATKUMAR (MANTHAN JANI)
Title: Forensic Science Student & Autonomous AI / Web Architect
Affiliation: NSIT-IFSCS (Affiliated to National Forensic Sciences University - NFSU) | Class of 2026
Location: Surat, Gujarat, India | Email: mjani9098@gmail.com | Phone: +91 8401580182
LinkedIn: https://www.linkedin.com/in/manthan-jani-ab368830a

---

## PROFESSIONAL SUMMARY
B.Sc. Forensic Science investigator bridging physical crime scene forensics with autonomous AI systems and high-performance web architectures. Built 3 production AI automations and 10+ custom web platforms on GitHub.

## GOVERNMENT LABORATORY INTERNSHIPS & AWARDS
- Regional Forensic Science Laboratory (RFSL), Surat: Biology & DNA Division Internship (May 2026)
- Forensic Science Laboratory (FSL), Ahmedabad: Ballistics Division Practical Training (May 2025)
- FORENSIGHT 2026: Crime Scene Excellence Award (Certificate No: ZDF/FS26/CSE/001)

## FLAGSHIP PROJECTS
1. Evidentrix — Forensic Science Investigation Suite (3D Scene Simulator, Chain of Custody, OSINT)
2. DoodlePing — Production-Ready Flutter Mobile Game Engine
3. HexStrike AI — Autonomous FastMCP Security Reconnaissance & Pentesting Bridge
4. Forensic Document OCR & Vision — Toxicology & Ballistic Scanned Intelligence Engine

## CORE COMPETENCIES
- Forensics: Crime Scene Cordoning, ACE-V Latent Fingerprint Analysis, Serology, Ballistic Trajectory
- Digital Investigation: Bit-stream Disk Acquisition, File Carving, OSINT Footprinting, SHA-256 Custody
- Technologies: Python 3, Flutter/Dart, FastMCP, React, Vite, Node.js, SQLite, Nmap, Playwright`;"""

new_cv = """    const cvText = `# CURRICULUM VITAE — JANI MATHAN BHARATKUMAR (MANTHAN JANI)
Title: Forensic Science Student & Autonomous AI / Web Architect
Affiliation: NSIT-IFSCS (Affiliated to National Forensic Sciences University - NFSU) | Class of 2026
Location: Surat, Gujarat, India | Email: mjani9098@gmail.com | Phone: +91 8401580182
LinkedIn: https://www.linkedin.com/in/manthan-jani-ab368830a

---

## PROFESSIONAL SUMMARY
B.Sc. Forensic Science investigator bridging physical crime scene forensics with autonomous AI systems and high-performance web architectures. Built 3 production AI automations and 10+ custom web platforms on GitHub.

## GOVERNMENT LABORATORY INTERNSHIPS & FORENSIC HONORS
- Directorate of Forensic Science (DFS), Gandhinagar: Fingerprint Bureau AFIS & Latent Print Development Internship (May 2024)
- Forensic Science Laboratory (FSL), Ahmedabad: Ballistics Division Practical Training (May 2025)
- Regional Forensic Science Laboratory (RFSL), Surat: Biology & DNA Division Internship (May 2026)
- FORENSIGHT 2026: Crime Scene Excellence Award (Cert No: ZDF/FS26/CSE/001)

## PROFESSIONAL CERTIFICATIONS & TECHNICAL ATTESTATIONS
- SoloLearn: Data Literacy with AI (Cert CC-YFVJVGY8, Issued Sept 2026)
- SoloLearn: AI-Powered A/B Testing (Cert CC-ID0H9FDG, Issued Sept 2026)
- SoloLearn: Introduction to SQL & SQL Intermediate (Certs CC-UXROSZOM, CC-P8LUM5YV)
- SoloLearn: Introduction to Python (Cert CC-UY0GTUC2)
- SoloLearn: Generative AI in Practice, Prompt Engineering, Data Analytics with AI, Vibe Coding
- VaultofCodes: Cybersecurity Assessment (100/100 Score Distinction) & Ethical Hacking Workshop (UID: VOC-285QZA)
- ISRO & MyGov: National Space Day Quiz 2026
- India Semiconductor Mission (ISM) & MyGov: Semiconductor Journey
- Narcotics Control Bureau (NCB), Ministry of Home Affairs: National Pledge (Cert: 5934355332)

## FLAGSHIP PROJECTS
1. Evidentrix — Forensic Science Investigation Suite (Pre-Deployment Testing)
2. DoodlePing — Production-Ready Flutter Mobile Engine (Under Development)
3. HexStrike AI — Autonomous FastMCP Security Reconnaissance & Pentesting Bridge
4. Forensic Document OCR & Vision — Toxicology & Ballistic Scanned Intelligence Engine

## CORE COMPETENCIES
- Forensics: Crime Scene Cordoning, AFIS & ACE-V Latent Prints, Serology, Ballistic Trajectory
- Digital Investigation: Bit-stream Disk Acquisition, File Carving, OSINT Footprinting, SHA-256 Custody
- Technologies: Python 3, SQL, Flutter/Dart, FastMCP, React, Vite, Node.js, SQLite, Nmap, Playwright`;"""

if old_cv in content:
    content = content.replace(old_cv, new_cv)
    print("Replaced cvText successfully")
else:
    print("WARNING: old_cv not found!")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated vault.js successfully")
