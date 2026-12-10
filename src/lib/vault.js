// Interactive Credentials Vault & Recruiter ATS Dossier Engine
// Handles certificate filtering, high-res inspection lightbox,
// ATS-compliant curriculum vitae generation, and markdown export.

export async function initVault() {
  const vaultModal = document.getElementById('vaultModal');
  const dossierModal = document.getElementById('dossierModal');
  const lightbox = document.getElementById('lightbox');
  const lightboxImg = document.getElementById('lightboxImg');
  const lightboxPanWrap = document.getElementById('lightboxPanWrap');
  const lightboxStage = document.getElementById('lightboxStage');
  const lightboxTitle = document.getElementById('lightboxTitle');
  const lightboxBadge = document.getElementById('lightboxBadge');
  const lightboxNewTab = document.getElementById('lightboxNewTab');
  const lbZoomLevel = document.getElementById('lbZoomLevel');
  const lbZoomIn = document.getElementById('lbZoomIn');
  const lbZoomOut = document.getElementById('lbZoomOut');
  const lbFit = document.getElementById('lbFit');
  const lbZoom2x = document.getElementById('lbZoom2x');
  const lbZoom3x = document.getElementById('lbZoom3x');

  let certificates = [];
  try {
    certificates = await fetch('public/certificates/registry.json').then((r) => r.json());
  } catch (e) {
    console.warn('[Vault] Failed to load registry.json', e);
  }

  // ---- Certificate Rendering ----------------------------------------------
  const certGrid = document.getElementById('certGrid');
  const filterBtns = document.querySelectorAll('[data-cert-filter]');

  function renderCerts(filter = 'all') {
    if (!certGrid) return;
    certGrid.innerHTML = '';

    const list = certificates.filter((c) => {
      if (filter === 'all') return true;
      if (filter === 'gov') return c.type.includes('Government') || c.type.includes('National') || c.type.includes('Pledge');
      if (filter === 'ai') return c.type.includes('Artificial Intelligence') || c.type.includes('Data Literacy') || c.type.includes('Data Science');
      if (filter === 'code') return c.type.includes('Programming') || c.type.includes('Databases') || c.type.includes('Software') || c.type.includes('SQL');
      if (filter === 'cyber') return c.type.includes('Cybersecurity') || c.skills.some(s => s.toLowerCase().includes('cyber') || s.toLowerCase().includes('hacking') || s.toLowerCase().includes('pentest') || s.toLowerCase().includes('defense'));
      return true;
    });

    list.forEach((c) => {
      const card = document.createElement('div');
      card.className = 'cert-card';
      card.setAttribute('role', 'button');
      card.setAttribute('tabindex', '0');
      card.setAttribute('aria-label', `View ${c.title} Certificate`);

      card.innerHTML = `
        <div class="cert-thumb">
          <img src="${c.image}" alt="${c.title}" loading="lazy" />
          <span class="cert-badge">${c.badge}</span>
        </div>
        <div class="cert-content">
          <div class="cert-meta">
            <span>${c.date}</span>
            <span>${c.type}</span>
          </div>
          <h3 class="cert-title">${c.title}</h3>
          <p class="cert-issuer">${c.issuer}</p>
          <p class="cert-desc">${c.description}</p>
          <div class="cert-tags">
            ${c.skills.map((s) => `<span class="cert-tag">${s}</span>`).join('')}
          </div>
        </div>
      `;

      card.addEventListener('click', () => openLightbox(c.image, c.title, c.issuer));
      card.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          openLightbox(c.image, c.title, c.issuer);
        }
      });

      certGrid.appendChild(card);
    });
  }

  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      filterBtns.forEach((b) => b.classList.remove('is-active'));
      btn.classList.add('is-active');
      renderCerts(btn.dataset.certFilter);
    });
  });

  renderCerts('all');

  // ---- Lightbox Pan & Zoom Inspector --------------------------------------
  let scale = 1;
  let panX = 0;
  let panY = 0;
  let isDragging = false;
  let startX = 0;
  let startY = 0;

  function updateTransform() {
    if (!lightboxPanWrap) return;
    lightboxPanWrap.style.transform = `translate(${panX}px, ${panY}px) scale(${scale})`;
    if (lbZoomLevel) {
      lbZoomLevel.textContent = `${Math.round(scale * 100)}%`;
    }
  }

  function resetZoom() {
    scale = 1;
    panX = 0;
    panY = 0;
    updateTransform();
  }

  function setZoom(targetScale) {
    scale = Math.max(0.6, Math.min(5.0, targetScale));
    updateTransform();
  }

  function zoomStep(factor) {
    setZoom(scale * factor);
  }

  function openLightbox(src, title, issuer) {
    if (!lightbox || !lightboxImg) return;
    lightboxImg.src = src;
    if (lightboxNewTab) lightboxNewTab.href = src;
    if (lightboxTitle) lightboxTitle.textContent = title || 'Certificate Inspection';
    if (lightboxBadge) lightboxBadge.textContent = issuer || 'VERIFIED CREDENTIAL';
    resetZoom();
    lightbox.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    if (!lightbox) return;
    lightbox.classList.remove('is-open');
    resetZoom();
    document.body.style.overflow = '';
  }

  // Lightbox Zoom Buttons
  lbZoomIn?.addEventListener('click', () => zoomStep(1.3));
  lbZoomOut?.addEventListener('click', () => zoomStep(0.75));
  lbFit?.addEventListener('click', resetZoom);
  lbZoom2x?.addEventListener('click', () => setZoom(2.0));
  lbZoom3x?.addEventListener('click', () => setZoom(3.0));

  // Mouse Wheel Zoom
  lightboxStage?.addEventListener('wheel', (e) => {
    e.preventDefault();
    const factor = e.deltaY < 0 ? 1.18 : 0.85;
    setZoom(scale * factor);
  }, { passive: false });

  // Double Click to Toggle 2.5x Zoom
  lightboxStage?.addEventListener('dblclick', (e) => {
    e.preventDefault();
    if (scale > 1.2) {
      resetZoom();
    } else {
      setZoom(2.5);
    }
  });

  // Pan / Dragging (mouse)
  lightboxStage?.addEventListener('mousedown', (e) => {
    if (e.target.closest('.lb-tool') || e.target.closest('.lightbox__topbar')) return;
    isDragging = true;
    startX = e.clientX - panX;
    startY = e.clientY - panY;
    lightboxStage.classList.add('is-panning');
  });

  window.addEventListener('mousemove', (e) => {
    if (!isDragging) return;
    panX = e.clientX - startX;
    panY = e.clientY - startY;
    updateTransform();
  });

  window.addEventListener('mouseup', () => {
    if (isDragging) {
      isDragging = false;
      lightboxStage?.classList.remove('is-panning');
    }
  });

  // Touch Pan, Pinch-to-Zoom & Double-Tap (mobile)
  let pinchStartDist = 0;
  let pinchStartScale = 1;
  let touchDragging = false;
  let lastTapAt = 0;
  const touchDist = (t) => Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY);

  lightboxStage?.addEventListener('touchstart', (e) => {
    if (e.target.closest('.lb-tool') || e.target.closest('.lightbox__topbar')) return;
    if (e.touches.length === 2) {
      touchDragging = false;
      pinchStartDist = touchDist(e.touches) || 1;
      pinchStartScale = scale;
      return;
    }
    if (e.touches.length === 1) {
      const now = Date.now();
      if (now - lastTapAt < 280) {
        e.preventDefault();
        if (scale > 1.2) resetZoom();
        else setZoom(2.5);
        lastTapAt = 0;
        return;
      }
      lastTapAt = now;
      touchDragging = true;
      startX = e.touches[0].clientX - panX;
      startY = e.touches[0].clientY - panY;
      lightboxStage.classList.add('is-panning');
    }
  }, { passive: false });

  lightboxStage?.addEventListener('touchmove', (e) => {
    if (e.touches.length === 2 && pinchStartDist > 0) {
      e.preventDefault();
      const factor = touchDist(e.touches) / pinchStartDist;
      setZoom(pinchStartScale * factor);
      return;
    }
    if (e.touches.length === 1 && touchDragging) {
      e.preventDefault();
      panX = e.touches[0].clientX - startX;
      panY = e.touches[0].clientY - startY;
      updateTransform();
    }
  }, { passive: false });

  lightboxStage?.addEventListener('touchend', (e) => {
    if (e.touches.length < 2) pinchStartDist = 0;
    if (e.touches.length === 0) {
      touchDragging = false;
      lightboxStage.classList.remove('is-panning');
    }
  });

  // Keyboard navigation for Lightbox
  window.addEventListener('keydown', (e) => {
    if (!lightbox?.classList.contains('is-open')) return;
    if (e.key === '+' || e.key === '=') {
      zoomStep(1.3);
    } else if (e.key === '-' || e.key === '_') {
      zoomStep(0.75);
    } else if (e.key === '0' || e.key === 'r') {
      resetZoom();
    }
  });

  document.getElementById('lightboxClose')?.addEventListener('click', closeLightbox);
  lightbox?.addEventListener('click', (e) => {
    if (e.target === lightbox || e.target === lightboxStage) {
      if (!isDragging && scale === 1) closeLightbox();
    }
  });

  // ---- Modal Open/Close Controls ------------------------------------------
  function openModal(modal) {
    if (!modal) return;
    modal.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  }

  function closeModal(modal) {
    if (!modal) return;
    modal.classList.remove('is-open');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('[data-open-vault]').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      openModal(vaultModal);
    });
  });

  document.querySelectorAll('[data-open-dossier]').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      openModal(dossierModal);
    });
  });

  document.querySelectorAll('[data-modal-close]').forEach((btn) => {
    btn.addEventListener('click', () => {
      closeModal(vaultModal);
      closeModal(dossierModal);
      closeLightbox();
    });
  });

  // Close on backdrop click
  [vaultModal, dossierModal].forEach((modal) => {
    modal?.addEventListener('click', (e) => {
      if (e.target === modal) closeModal(modal);
    });
  });

  // Escape key listener
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeModal(vaultModal);
      closeModal(dossierModal);
      closeLightbox();
    }
  });

  // ---- Dossier Actions (Print & Markdown Copy) ----------------------------
  document.getElementById('dossierPrintBtn')?.addEventListener('click', () => {
    window.print();
  });

  document.getElementById('dossierCopyBtn')?.addEventListener('click', async () => {
    const cvText = `# CURRICULUM VITAE — JANI MANTHAN BHARATKUMAR (MANTHAN JANI)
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
   - Comprehensive practical training in physical crime scene management, ACE-V dactyloscopy, ballistics & serology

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
- Technologies: Python 3, SQL, Flutter/Dart, FastMCP, React, Vite, Node.js, SQLite, Nmap, Playwright`;

    try {
      await navigator.clipboard.writeText(cvText);
      const btn = document.getElementById('dossierCopyBtn');
      if (btn) {
        const original = btn.textContent;
        btn.textContent = '✓ COPIED TO CLIPBOARD';
        setTimeout(() => { btn.textContent = original; }, 2500);
      }
    } catch (err) {
      alert('Copied CV markdown to clipboard.');
    }
  });

  // ---- Smooth Navigation for [data-nav] links & Logo ---------------------
  document.querySelectorAll('a[data-nav]').forEach(link => {
    link.addEventListener('click', (e) => {
      const href = link.getAttribute('href');
      if (!href || href === '#') {
        e.preventDefault();
        window.scrollTo({ top: 0, behavior: 'smooth' });
        document.querySelectorAll('a[data-nav]').forEach(a => a.classList.remove('is-active'));
        link.classList.add('is-active');
        return;
      }
      if (href.startsWith('#')) {
        e.preventDefault();
        const target = document.querySelector(href);
        if (target) {
          target.scrollIntoView({ behavior: 'smooth' });
          document.querySelectorAll('a[data-nav]').forEach(a => a.classList.remove('is-active'));
          link.classList.add('is-active');
        }
      }
    });
  });

  document.querySelector('.hdr__mark')?.addEventListener('click', (e) => {
    e.preventDefault();
    window.scrollTo({ top: 0, behavior: 'smooth' });
    const homeNav = document.querySelector('a[data-nav][href="#"]');
    if (homeNav) {
      document.querySelectorAll('a[data-nav]').forEach(a => a.classList.remove('is-active'));
      homeNav.classList.add('is-active');
    }
  });
}
