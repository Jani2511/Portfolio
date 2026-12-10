import os

p = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\index.html"
with open(p, "r", encoding="utf-8") as f:
    c = f.read()

# 1. Update Evidentrix Scene 02 Card
old_s2_ev = """          <article class="uni-card">
            <div class="uni-card__tag">Production Active</div>
            <h3 class="uni-card__title">01 Evidentrix Forensic AI</h3>
            <p class="uni-card__desc">Interactive crime scene cordoning, 3D trajectory calculation, and tamper-evident SHA-256 evidence logging assistant built for forensic examiners.</p>
          </article>"""

new_s2_ev = """          <article class="uni-card">
            <div class="uni-card__tag" style="color: #f59e0b;">Pre-Deployment Testing</div>
            <h3 class="uni-card__title">01 Evidentrix Forensic AI</h3>
            <p class="uni-card__desc">Interactive crime scene cordoning, 3D trajectory calculation, and tamper-evident SHA-256 evidence logging. Comprehensive pre-deployment validation tests actively underway.</p>
          </article>"""

if old_s2_ev in c:
    c = c.replace(old_s2_ev, new_s2_ev)
    print("Replaced Evidentrix in Scene 02")
else:
    print("old_s2_ev not matched, trying line-by-line replace")

# 2. Update DoodlePing & 10+ Web Platforms Scene 02 Card
old_s2_web = """          <article class="uni-card">
            <div class="uni-card__tag" style="color: #60a5fa;">GitHub Published</div>
            <h3 class="uni-card__title">10+ Custom Web Platforms</h3>
            <p class="uni-card__desc">High-performance production frontends, Flutter mobile engines, SQLite data layers, and brutalist 3D spatial environments.</p>
          </article>"""

new_s2_web = """          <article class="uni-card">
            <div class="uni-card__tag" style="color: #38bdf8;">Under Development</div>
            <h3 class="uni-card__title">DoodlePing & 10+ Web Platforms</h3>
            <p class="uni-card__desc">DoodlePing real-time Flutter engine in active core development. 10+ high-performance web frontends and brutalist 3D spatial environments published on GitHub.</p>
          </article>"""

if old_s2_web in c:
    c = c.replace(old_s2_web, new_s2_web)
    print("Replaced Web/DoodlePing in Scene 02")

# 3. Update FSL Trainings Card in Scene 02
old_s2_fsl = """          <article class="uni-card">
            <div class="uni-card__tag" style="color: #c084fc;">NFSU Lab Affiliated</div>
            <h3 class="uni-card__title">Government FSL Trainings</h3>
            <p class="uni-card__desc">Practical Ballistics Training at FSL Ahmedabad & Serology/DNA Internship at Regional FSL Surat (Govt. of Gujarat).</p>
          </article>"""

new_s2_fsl = """          <article class="uni-card">
            <div class="uni-card__tag" style="color: #c084fc;">NFSU Lab Affiliated</div>
            <h3 class="uni-card__title">Government FSL Internships</h3>
            <p class="uni-card__desc">AFIS Fingerprint Bureau at DFS Gandhinagar, Ballistics Training at FSL Ahmedabad & Biology/DNA Internship at RFSL Surat (Govt. of Gujarat).</p>
          </article>"""

if old_s2_fsl in c:
    c = c.replace(old_s2_fsl, new_s2_fsl)
    print("Replaced FSL card in Scene 02")

# 4. Add AFIS Fingerprint Bureau in Dossier Modal
old_dossier_trainings = """        <section class="dossier__section">
          <h3 class="dossier__sec-title">Verified Government Laboratory Trainings & Awards</h3>
          <div class="dossier__grid">
            <div class="dossier__card">
              <h4>FSL Ahmedabad — Ballistics Division</h4>"""

new_dossier_trainings = """        <section class="dossier__section">
          <h3 class="dossier__sec-title">Verified Government Laboratory Trainings & Awards</h3>
          <div class="dossier__grid">
            <div class="dossier__card">
              <h4>DFS Gandhinagar — AFIS Fingerprint Division</h4>
              <p>Directorate of Forensic Science, Fingerprint Bureau, Gujarat (May 2024)</p>
              <ul>
                <li>Automated Fingerprint Identification System (AFIS) operations and dactyloscopy.</li>
                <li>Latent print development, cyanoacrylate fuming, magnetic powder lifting, and ACE-V ridge comparison.</li>
              </ul>
            </div>
            <div class="dossier__card">
              <h4>FSL Ahmedabad — Ballistics Division</h4>"""

if old_dossier_trainings in c:
    c = c.replace(old_dossier_trainings, new_dossier_trainings)
    print("Added Fingerprint Bureau to Dossier")

# 5. Update Project Statuses in Dossier Modal
old_dossier_ev = """            <div class="dossier__card">
              <h4>Evidentrix — Forensic Investigation Platform</h4>
              <p>Interactive 3D crime scene simulation, SHA-256 tamper-evident custody ledger, and passive OSINT cyber triage.</p>"""

new_dossier_ev = """            <div class="dossier__card">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <h4>Evidentrix — Forensic Investigation Suite</h4>
                <span style="font-size: 10px; color: #f59e0b; border: 1px solid #f59e0b; padding: 2px 6px; border-radius: 4px; text-transform: uppercase;">Pre-Deployment Testing</span>
              </div>
              <p>Interactive 3D crime scene simulation, SHA-256 tamper-evident custody ledger, and passive OSINT cyber triage. Pre-deploy validation tests in progress.</p>"""

if old_dossier_ev in c:
    c = c.replace(old_dossier_ev, new_dossier_ev)
    print("Updated Evidentrix status in Dossier")

old_dossier_dp = """            <div class="dossier__card">
              <h4>DoodlePing — Flutter Real-time Mobile Engine</h4>
              <p>High-FPS 2D sprite simulation, responsive state flow, and local SQLite offline caching.</p>"""

new_dossier_dp = """            <div class="dossier__card">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <h4>DoodlePing — Flutter Mobile Engine</h4>
                <span style="font-size: 10px; color: #38bdf8; border: 1px solid #38bdf8; padding: 2px 6px; border-radius: 4px; text-transform: uppercase;">Under Development</span>
              </div>
              <p>High-FPS 2D sprite simulation, responsive state flow, and local SQLite offline caching. Mobile architecture in active development.</p>"""

if old_dossier_dp in c:
    c = c.replace(old_dossier_dp, new_dossier_dp)
    print("Updated DoodlePing status in Dossier")

with open(p, "w", encoding="utf-8") as f:
    f.write(c)
print("Finished updating index.html")
