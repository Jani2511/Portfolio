import os

html_path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\index.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Title and Meta
old_meta = """<title>MANTHAN JANI — Forensic Science · Autonomous AI Architect · Creative Engineer</title>
<meta name="description" content="Official portfolio of Manthan Jani (Jani Mathan Bharatkumar) — B.Sc. Forensic Science (NFSU), Autonomous AI Automations Builder & Full-Stack Systems Engineer. Creator of Evidentrix, DoodlePing, and FastMCP frameworks.">
<meta name="keywords" content="Manthan Jani, Jani Mathan Bharatkumar, Forensic Science, NFSU, Evidentrix, Digital Forensics, AI Automations, FastMCP, Flutter, Python, Crime Scene Investigation">"""

new_meta = """<title>MANTHAN JANI — M.Sc. Cyber Forensics · B.Sc. Forensic Science · Autonomous AI Architect</title>
<meta name="description" content="Official portfolio of Manthan Jani (Jani Mathan Bharatkumar) — M.Sc. Cyber Forensics Scholar (NFSU, 2026-2028) & B.Sc. Forensic Science Graduate (June 2026). Autonomous AI Automations Builder & Systems Engineer. Creator of Evidentrix, DoodlePing, and FastMCP frameworks.">
<meta name="keywords" content="Manthan Jani, Jani Mathan Bharatkumar, M.Sc Cyber Forensics, B.Sc Forensic Science, NFSU, Cyber Forensics, Evidentrix, Digital Forensics, AI Automations, FastMCP, Flutter, Python, Ethical Hacking">"""

if old_meta in content:
    content = content.replace(old_meta, new_meta)
    print("Updated meta tags successfully")
else:
    print("WARNING: old_meta not found!")

# 2. Update h1 sr-only and scene 2 subtitle
old_h1 = """<h1 class="sr-only">MANTHAN JANI — Forensic Science Student, Autonomous AI Architect & Creative Engineer. Welcome to my world.</h1>"""
new_h1 = """<h1 class="sr-only">MANTHAN JANI — M.Sc. Cyber Forensics Scholar, B.Sc. Forensic Science Graduate, Autonomous AI Architect & Creative Engineer. Welcome to my world.</h1>"""

if old_h1 in content:
    content = content.replace(old_h1, new_h1)
    print("Updated h1 sr-only successfully")
else:
    print("WARNING: old_h1 not found!")

old_uni_sub = """<span>Manthan Jani // System Architect</span>"""
new_uni_sub = """<span>Manthan Jani // M.Sc. Cyber Forensics & AI Architect</span>"""

if old_uni_sub in content:
    content = content.replace(old_uni_sub, new_uni_sub)
    print("Updated uni_sub successfully")
else:
    print("WARNING: old_uni_sub not found!")

# 3. Update candidate header in Dossier
old_dossier_cand = """          <div class="dossier__candidate">
            <h2>Jani Mathan Bharatkumar (Manthan Jani)</h2>
            <p>B.Sc. Forensic Science (NFSU) · Autonomous AI & Web Systems Architect</p>"""

new_dossier_cand = """          <div class="dossier__candidate">
            <h2>Jani Mathan Bharatkumar (Manthan Jani)</h2>
            <p>M.Sc. Cyber Forensics Scholar (NFSU · 1st Sem) · B.Sc. Forensic Science Graduate (June 2026) · Autonomous AI Architect</p>"""

if old_dossier_cand in content:
    content = content.replace(old_dossier_cand, new_dossier_cand)
    print("Updated dossier candidate header successfully")
else:
    print("WARNING: old_dossier_cand not found!")

# 4. Update Executive Summary in Dossier
old_exec = """        <!-- Executive Summary -->
        <section class="dossier__section">
          <h3 class="dossier__sec-title">Executive Summary & Value Proposition</h3>
          <p style="font-size: 13px; line-height: 1.6; color: #d4d4d8;">
            High-caliber Forensic Science investigator and autonomous software engineer bridging hands-on crime scene dactyloscopy and ballistic evidence evaluation with next-generation autonomous AI swarms. Built <strong>3 production-grade AI automations</strong> and published over <strong>10 customized web platforms on GitHub</strong>. Proven record of government forensic laboratory internships (FSL Ahmedabad Ballistics, RFSL Surat Biology/DNA) and national competitive recognition (Crime Scene Excellence Award, FORENSIGHT 2026).
          </p>
        </section>"""

new_exec = """        <!-- Executive Summary -->
        <section class="dossier__section">
          <h3 class="dossier__sec-title">Executive Summary & Value Proposition</h3>
          <p style="font-size: 13px; line-height: 1.6; color: #d4d4d8;">
            High-caliber Cyber Forensics scholar (M.Sc. Cyber Forensics, NFSU) and B.Sc. Forensic Science graduate (Completed June 2026) bridging hands-on crime scene investigation, ballistics, and dactyloscopy with cutting-edge digital forensics (DFIR), offensive cybersecurity, and autonomous AI swarms. Built <strong>3 production-grade AI automations</strong> and published over <strong>10 customized web platforms on GitHub</strong>. Proven record of government forensic laboratory internships (DFS Gandhinagar AFIS, FSL Ahmedabad Ballistics, RFSL Surat Biology/DNA) and national competitive recognition (Crime Scene Excellence Award, FORENSIGHT 2026).
          </p>
        </section>"""

if old_exec in content:
    content = content.replace(old_exec, new_exec)
    print("Updated executive summary successfully")
else:
    print("WARNING: old_exec not found!")

# 5. Update Academic Credentials in Dossier
old_academic = """        <!-- Education & Academic Credentials -->
        <section class="dossier__section">
          <h3 class="dossier__sec-title">Academic Credentials</h3>
          <div class="dossier__card">
            <h4>B.Sc. Forensic Science (Class of 2026)</h4>
            <p><strong>Narnarayan Shastri Institute of Technology - IFSCS</strong>, Ahmedabad, Gujarat</p>
            <p>Affiliated with <strong>National Forensic Sciences University (NFSU)</strong> — Ministry of Home Affairs, Govt. of India</p>
            <p style="margin-top: 4px; color: #71717a; font-size: 11px;">Status: Currently Enrolled · Open for Immediate Internship / Full-Time Employment Opportunities</p>
          </div>
        </section>"""

new_academic = """        <!-- Education & Academic Credentials -->
        <section class="dossier__section">
          <h3 class="dossier__sec-title">Academic Credentials</h3>
          <div class="dossier__grid">
            <div class="dossier__card">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <h4>M.Sc. Forensic Science — Cyber Forensics</h4>
                <span style="font-size: 10px; color: #38bdf8; border: 1px solid #38bdf8; padding: 2px 6px; border-radius: 4px; text-transform: uppercase;">1st Semester · 2026–2028</span>
              </div>
              <p><strong>National Forensic Sciences University (NFSU)</strong> / NSIT-IFSCS</p>
              <p style="color: #cbd5e1; font-weight: 500;">Specialization: Cyber Forensics & Digital Investigation</p>
              <ul style="margin-top: 6px;">
                <li>Volatile memory acquisition, RAM dump analysis, bit-stream disk imaging, and file carving.</li>
                <li>Network packet forensic dissection, intrusion detection, and incident response (DFIR).</li>
                <li>Status: Active Scholar (Expected Completion: June 2028).</li>
              </ul>
            </div>
            <div class="dossier__card">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <h4>B.Sc. Forensic Science</h4>
                <span style="font-size: 10px; color: #22c55e; border: 1px solid #22c55e; padding: 2px 6px; border-radius: 4px; text-transform: uppercase;">Graduated June 2026</span>
              </div>
              <p><strong>Narnarayan Shastri Institute of Technology - IFSCS</strong>, Ahmedabad, Gujarat</p>
              <p>Affiliated with <strong>National Forensic Sciences University (NFSU)</strong> — Ministry of Home Affairs, Govt. of India</p>
              <ul style="margin-top: 6px;">
                <li>Completed June 2026 with rigorous multi-disciplinary physical forensic laboratory training.</li>
                <li>Hands-on mastery in crime scene reconstruction, ACE-V fingerprint comparison, ballistic trajectory mapping, and serological DNA triage.</li>
              </ul>
            </div>
          </div>
        </section>"""

if old_academic in content:
    content = content.replace(old_academic, new_academic)
    print("Updated academic credentials successfully")
else:
    print("WARNING: old_academic not found!")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated index.html successfully")
