# -*- coding: utf-8 -*-
import os

index_path = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\index.html"
vault_path = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\lib\vault.js"

# 1. Update index.html
with open(index_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Title
text = text.replace(
    '<title>MANTHAN JANI — M.Sc. Cyber Forensics · B.Sc. Forensic Science · Autonomous AI Architect</title>',
    '<title>MANTHAN JANI — M.Sc. Cyber Forensics · Vibe Coder & Autonomous AI Architect</title>'
)

# Meta description
text = text.replace(
    'Autonomous AI Automations Builder & Systems Engineer',
    'Vibe Coder, Autonomous AI Systems Architect & DFIR Investigator'
)

# Schema.org jobTitle
text = text.replace(
    '"jobTitle": "Forensic Science Investigator & Autonomous AI Architect"',
    '"jobTitle": "Cyber Forensics Investigator, Vibe Coder & Autonomous AI Architect"'
)

# Hero chip
text = text.replace(
    '<p class="chip chip--artist" id="chipArtist"><span>•Creator Manthan•</span></p>',
    '<p class="chip chip--artist" id="chipArtist"><span>•Vibe Coder & Architect•</span></p>'
)

# Scene 02 Avatar caption
text = text.replace(
    '<span>Manthan Jani // M.Sc. Cyber Forensics & AI Architect</span>',
    '<span>Manthan Jani // M.Sc. Cyber Forensics · Vibe Coder & AI Architect</span>'
)

# Dossier Subtitle
text = text.replace(
    'M.Sc. Cyber Forensics Scholar (NFSU · 1st Sem) · B.Sc. Forensic Science Graduate (June 2026) · Autonomous AI Architect',
    'M.Sc. Cyber Forensics Scholar (NFSU · 1st Sem) · Vibe Coder & Autonomous AI Architect · B.Sc. Forensic Science (June 2026)'
)

# Dossier Executive Summary
old_summary_prefix = 'High-caliber Cyber Forensics scholar (M.Sc. Cyber Forensics, NFSU) and B.Sc. Forensic Science graduate (Completed June 2026) bridging hands-on crime scene investigation'
new_summary_prefix = 'High-caliber Cyber Forensics scholar (M.Sc. Cyber Forensics, NFSU), forward-thinking <strong>Vibe Coder</strong>, and B.Sc. Forensic Science graduate (June 2026) bridging DFIR investigations'
text = text.replace(old_summary_prefix, new_summary_prefix)

# Dossier Competencies Matrix
old_matrix = '<h4>Software & AI Architecture</h4>\n              <ul>\n                <li>Autonomous AI Agent Development (FastMCP, Python)</li>'
if old_matrix in text:
    text = text.replace(
        old_matrix,
        '<h4>Software & AI Architecture</h4>\n              <ul>\n                <li>Autonomous Vibe Coding & Agentic Systems</li>\n                <li>AI Agent Frameworks (FastMCP, Python, REST)</li>'
    )
elif '<h4>Software & AI Architecture</h4>' in text:
    text = text.replace(
        '<h4>Software & AI Architecture</h4>\r\n              <ul>\r\n                <li>Autonomous AI Agent Development (FastMCP, Python)</li>',
        '<h4>Software & AI Architecture</h4>\r\n              <ul>\r\n                <li>Autonomous Vibe Coding & Agentic Systems</li>\r\n                <li>AI Agent Frameworks (FastMCP, Python, REST)</li>'
    )

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(text)

print("index.html updated successfully!")

# 2. Update vault.js
with open(vault_path, 'r', encoding='utf-8') as f:
    vault_text = f.read()

vault_text = vault_text.replace(
    'Title: M.Sc. Cyber Forensics Scholar (NFSU) · B.Sc. Forensic Science Graduate · Autonomous AI Architect',
    'Title: M.Sc. Cyber Forensics Scholar (NFSU) · Vibe Coder & Autonomous AI Architect · B.Sc. Forensic Science'
)

vault_text = vault_text.replace(
    'Autonomous AI Agent Development (FastMCP, Anthropic Claude API, Google Gemini, Ollama)',
    'Autonomous Vibe Coding & Agentic Workflows (Cursor, Claude, FastMCP, Google Gemini)'
)

with open(vault_path, 'w', encoding='utf-8') as f:
    f.write(vault_text)

print("vault.js updated successfully!")
