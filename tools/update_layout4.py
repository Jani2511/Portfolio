p = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\scene4\layout4.js"
with open(p, "r", encoding="utf-8") as f:
    c = f.read()

replacements = {
    "'Evidentrix - Forensic Suite'": "'Evidentrix (Pre-Deploy Testing)'",
    "'DoodlePing - Flutter Game Engine'": "'DoodlePing (Under Development)'",
    "'Autonomous Multi-Agent Swarms'": "'AFIS Fingerprint Bureau (DFS Gandhinagar)'",
    "'NFSU Latent Fingerprint Lab'": "'FSL Ahmedabad Ballistics Training'",
    "'Digital Forensic Artifact Vault'": "'RFSL Surat Biology & DNA Lab'",
    "'Chain of Custody Blockchain Logs'": "'Chain of Custody SHA-256 Ledger'",
    "'3 Production AI Automations'": "'3 Autonomous AI Automations'",
    "'10+ Custom Web Architectures'": "'10+ Custom Web Platforms'",
    "'Continuous Agentic Innovation'": "'FORENSIGHT 2026 Excellence Winner'",
}

for old, new in replacements.items():
    if old in c:
        c = c.replace(old, new)
        print(f"Replaced {old}")
    else:
        print(f"NOT FOUND: {old}")

with open(p, "w", encoding="utf-8") as f:
    f.write(c)
print("Updated layout4.js")
