import os

path = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update filter bar
old_filter_bar = """      <div class="filter-bar">
        <button class="filter-btn is-active" data-cert-filter="all" type="button">All Credentials (12+)</button>
        <button class="filter-btn" data-cert-filter="gov" type="button">Govt FSL Labs & Awards</button>
        <button class="filter-btn" data-cert-filter="ai" type="button">Artificial Intelligence</button>
        <button class="filter-btn" data-cert-filter="code" type="button">Programming & Data</button>
      </div>"""

new_filter_bar = """      <div class="filter-bar">
        <button class="filter-btn is-active" data-cert-filter="all" type="button">All Credentials (18+)</button>
        <button class="filter-btn" data-cert-filter="gov" type="button">Govt FSL Labs & National</button>
        <button class="filter-btn" data-cert-filter="ai" type="button">Artificial Intelligence & Data</button>
        <button class="filter-btn" data-cert-filter="code" type="button">Programming & Databases</button>
        <button class="filter-btn" data-cert-filter="cyber" type="button">Cybersecurity & Workshops</button>
      </div>"""

if old_filter_bar in content:
    content = content.replace(old_filter_bar, new_filter_bar)
    print("Filter bar updated successfully")
else:
    print("WARNING: old_filter_bar not found!")

# 2. Add Professional Certifications to Dossier
dossier_target = """            <div class="dossier__card">
              <h4>National Crime Scene Excellence Award</h4>
              <p>FORENSIGHT 2026 · ZeroDay ForenSYNQ (Cert No: ZDF/FS26/CSE/001)</p>
              <ul>
                <li>Awarded 1st Place for exceptional crime scene design and investigative realism.</li>
              </ul>
            </div>
          </div>
        </section>"""

dossier_replacement = """            <div class="dossier__card">
              <h4>National Crime Scene Excellence Award</h4>
              <p>FORENSIGHT 2026 · ZeroDay ForenSYNQ (Cert No: ZDF/FS26/CSE/001)</p>
              <ul>
                <li>Awarded 1st Place for exceptional crime scene design and investigative realism.</li>
              </ul>
            </div>
          </div>
        </section>

        <!-- Professional Certifications & Cyber Defense -->
        <section class="dossier__section">
          <h3 class="dossier__sec-title">Professional Certifications & National Recognitions</h3>
          <div class="dossier__grid">
            <div class="dossier__card">
              <h4>SoloLearn — AI & Data Science Stack</h4>
              <p>Verified Industry Certifications (2025–2026)</p>
              <ul>
                <li><strong>Data Literacy with AI</strong> (Cert CC-YFVJVGY8) · AI-Powered A/B Testing (Cert CC-ID0H9FDG)</li>
                <li><strong>Introduction to SQL & SQL Intermediate</strong> (Certs CC-UXROSZOM, CC-P8LUM5YV)</li>
                <li><strong>Introduction to Python</strong> (Cert CC-UY0GTUC2) · Generative AI in Practice · Prompt Engineering</li>
              </ul>
            </div>
            <div class="dossier__card">
              <h4>VaultofCodes — Ethical Hacking & Cybersecurity</h4>
              <p>Practical Defense Training & Formal Assessment (Sept 2026)</p>
              <ul>
                <li><strong>Cybersecurity Assessment Distinction: 100/100 Perfect Score</strong></li>
                <li>Network Penetration Testing, OWASP Top 10 vulnerabilities & incident response (UID: VOC-285QZA)</li>
              </ul>
            </div>
            <div class="dossier__card">
              <h4>ISRO, ISM & Govt. of India Recognitions</h4>
              <p>National Science & Defense Initiatives</p>
              <ul>
                <li><strong>ISRO & MyGov:</strong> National Space Day Quiz 2026 Certificate of Participation</li>
                <li><strong>India Semiconductor Mission (ISM):</strong> Semiconductor Journey Recognition</li>
                <li><strong>Narcotics Control Bureau (NCB):</strong> National Commitment Pledge (ID: 5934355332)</li>
              </ul>
            </div>
          </div>
        </section>"""

if dossier_target in content:
    content = content.replace(dossier_target, dossier_replacement)
    print("Dossier updated successfully")
else:
    print("WARNING: dossier_target not found!")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated index.html successfully")
