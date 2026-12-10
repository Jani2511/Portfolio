import json
import os

base_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio'
certs = [
    {
        "id": "dfs_fingerprint",
        "title": "AFIS - Fingerprint Division Internship",
        "issuer": "Directorate of Forensic Science (DFS), Gandhinagar",
        "authority": "Fingerprint Bureau, Govt. of Gujarat • Dir. Gr.II A.C. Prajapati",
        "date": "May 2024",
        "type": "Government Laboratory Internship",
        "badge": "DFS Fingerprint Bureau",
        "image": "public/certificates/cert_dfs_gandhinagar_fingerprint.jpg",
        "description": "17-day intensive laboratory internship in Automated Fingerprint Identification System (AFIS) and Dactyloscopy. Practical expertise in latent print development, magnetic powder lifting, cyanoacrylate fuming, ninhydrin chemical development, and minutiae ridge comparison under the ACE-V scientific framework.",
        "skills": ["AFIS", "Dactyloscopy", "Latent Prints", "ACE-V Method", "Minutiae Ridge Matching", "Powder Lifting"]
    },
    {
        "id": "fsl_ballistics",
        "title": "Ballistic Division Forensic Training",
        "issuer": "Forensic Science Laboratory (FSL), Ahmedabad",
        "authority": "Directorate of Forensic Science, Govt. of Gujarat",
        "date": "May 2025",
        "type": "Government Laboratory Training",
        "badge": "FSL Verified",
        "image": "public/certificates/cert_fsl_ahmedabad_ballistics.jpg",
        "description": "Comprehensive practical training in firearm examination, cartridge case comparison, bullet trajectory reconstruction, and ballistic chemical residue analysis.",
        "skills": ["Ballistics", "Firearm Identification", "Trajectory Mapping", "Laboratory Analysis"]
    },
    {
        "id": "rfsl_surat_biology_dna",
        "title": "Biology & DNA Division Internship",
        "issuer": "Regional Forensic Science Laboratory (RFSL), Surat",
        "authority": "Home Department, Govt. of Gujarat",
        "date": "May 2026",
        "type": "Government Laboratory Internship",
        "badge": "RFSL Certified",
        "image": "public/certificates/cert_rfsl_surat_biology_dna.jpg",
        "description": "Hands-on biological evidence isolation, serological testing, DNA sampling preservation, and chain of custody documentation under senior scientific supervision.",
        "skills": ["Serology", "DNA Sampling", "Chain of Custody", "Biological Evidence Triage"]
    },
    {
        "id": "crime_scene_excellence",
        "title": "Crime Scene Excellence Award",
        "issuer": "FORENSIGHT 2026 • ZeroDay ForenSYNQ",
        "authority": "Official Digital Media Partner • Certificate No: ZDF/FS26/CSE/001",
        "date": "2026",
        "type": "National Forensic Excellence Award",
        "badge": "Excellence Award",
        "image": "public/certificates/cert_crime_scene_excellence.jpg",
        "description": "Awarded for exceptional contribution to the design, execution, and realistic staging of a complex crime scene, demonstrating rigorous forensic protocol and investigative presentation.",
        "skills": ["CSI", "Evidence Staging", "Investigation Protocol", "Forensic Photography"]
    },
    {
        "id": "data_literacy_ai",
        "title": "Data Literacy with AI",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO • Certificate ID: CC-YFVJVGY8",
        "date": "01 September 2026",
        "type": "Artificial Intelligence & Data Literacy",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_data_literacy.jpg",
        "description": "Foundational mastery in data interpretation, AI-assisted decision making, statistical reasoning, hypothesis formulation, and data-driven analytical problem solving.",
        "skills": ["Data Literacy", "AI Decision Making", "Data Interpretation", "Statistical Reasoning", "SoloLearn"]
    },
    {
        "id": "ai_ab_testing",
        "title": "AI-Powered A/B Testing",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO • Certificate ID: CC-ID0H9FDG",
        "date": "01 September 2026",
        "type": "Artificial Intelligence",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_ai_ab_testing.jpg",
        "description": "Advanced statistical experimentation, automated AI test variant generation, p-value validation, conversion funnel optimization, and empirical hypothesis verification.",
        "skills": ["A/B Testing", "AI Experimentation", "Hypothesis Testing", "Conversion Analytics", "Statistical Validation"]
    },
    {
        "id": "sql_intro",
        "title": "Introduction to SQL",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO • Certificate ID: CC-UXROSZOM",
        "date": "20 August 2026",
        "type": "Databases & SQL",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_sql_intro.jpg",
        "description": "Core relational database architecture, relational algebra, SQL DDL/DML, table filtering, data querying, constraints, and relational integrity.",
        "skills": ["SQL", "Relational Databases", "Data Querying", "Database Schemas", "SoloLearn"]
    },
    {
        "id": "sql_intermediate",
        "title": "SQL Intermediate",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO • Certificate ID: CC-P8LUM5YV",
        "date": "21 August 2026",
        "type": "Databases & SQL",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_sql_intermediate.jpg",
        "description": "Intermediate relational query mastery: multi-table JOINs, subqueries, group aggregations, indexing strategies, and database forensics.",
        "skills": ["SQL Intermediate", "Complex JOINs", "Subqueries", "Database Forensics", "SoloLearn"]
    },
    {
        "id": "python_intro",
        "title": "Introduction to Python",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO • Certificate ID: CC-UY0GTUC2",
        "date": "21 August 2026",
        "type": "Programming",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_python.jpg",
        "description": "Python programming principles, dynamic data structures, modular function design, file I/O operations, algorithmic problem solving, and forensic automation.",
        "skills": ["Python 3", "Data Structures", "Automation", "Algorithmic Logic", "SoloLearn"]
    },
    {
        "id": "generative_ai",
        "title": "Generative AI in Practice",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO",
        "date": "2026",
        "type": "Artificial Intelligence",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_generative_ai.jpg",
        "description": "Hands-on application of Large Language Models (LLMs), multimodal foundation models, agentic workflows, and creative generative applications.",
        "skills": ["Generative AI", "LLM Workflows", "Multimodal Systems", "SoloLearn"]
    },
    {
        "id": "prompt_engineering",
        "title": "Prompt Engineering",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO",
        "date": "2026",
        "type": "Artificial Intelligence",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_prompt_engineering.jpg",
        "description": "Prompt design architectures: zero-shot, few-shot, Chain-of-Thought (CoT), structured output schemas, and adversarial jailbreak defense.",
        "skills": ["Prompt Engineering", "System Prompts", "Structured Output", "SoloLearn"]
    },
    {
        "id": "data_analytics",
        "title": "Data Analytics with AI",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO",
        "date": "2025-2026",
        "type": "Data Science",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_data_analytics.jpg",
        "description": "Forensic data analysis, predictive modeling, statistical inference, automated reporting pipelines, and interactive dashboard analytics.",
        "skills": ["Data Analytics", "Forensic Data", "Predictive Modeling", "SoloLearn"]
    },
    {
        "id": "vibe_coding",
        "title": "Vibe Coding & Rapid Prototyping",
        "issuer": "SoloLearn",
        "authority": "Yeva Hyusyan, CEO",
        "date": "2026",
        "type": "Software Engineering",
        "badge": "SoloLearn Certified",
        "image": "public/certificates/cert_vibe_coding.jpg",
        "description": "High-velocity AI-assisted software development, agentic pair-programming, full-stack architectural synthesis, and rapid iterative deployment.",
        "skills": ["Vibe Coding", "Agentic Engineering", "Rapid Prototyping", "SoloLearn"]
    },
    {
        "id": "vaultofcodes_workshop",
        "title": "Ethical Hacking & Cybersecurity Workshop",
        "issuer": "VaultofCodes",
        "authority": "UID: VOC-285QZA • Cybersecurity Division",
        "date": "20 September 2026",
        "type": "Cybersecurity Workshop",
        "badge": "VaultofCodes Verified",
        "image": "public/certificates/cert_vaultofcodes_workshop.jpg",
        "description": "Live practical workshop covering network penetration testing, web application vulnerabilities (OWASP Top 10), reconnaissance methodologies, and forensic defense.",
        "skills": ["Ethical Hacking", "Cybersecurity", "Network Pentesting", "OWASP Top 10", "Vulnerability Analysis"]
    },
    {
        "id": "vaultofcodes_assessment",
        "title": "Cybersecurity Assessment — 100/100 Achievement",
        "issuer": "VaultofCodes",
        "authority": "Examination Board • Perfect Score Distinction",
        "date": "20 September 2026",
        "type": "Cybersecurity Assessment",
        "badge": "Score: 100/100",
        "image": "public/certificates/cert_vaultofcodes_assessment.jpg",
        "description": "Achieved a perfect score of 100/100 in the rigorous Ethical Hacking & Digital Defense Assessment, demonstrating flawless technical execution in offensive security principles and vulnerability remediation.",
        "skills": ["Cyber Defense", "100/100 Perfect Score", "Offensive Security", "Vulnerability Remediation", "Security Audit"]
    },
    {
        "id": "isro_space_day",
        "title": "National Space Day Quiz 2026",
        "issuer": "ISRO & MyGov",
        "authority": "Dr. V. Narayanan (Dir. LPSC/ISRO) & Ajit Kumar IAS (CEO, MyGov)",
        "date": "August 2026",
        "type": "National Government Quiz",
        "badge": "ISRO & MyGov",
        "image": "public/certificates/cert_isro_space_day.jpg",
        "description": "Certificate of Participation in the National Space Day 2026 celebration, testing advanced technical knowledge in India's space missions, lunar and planetary exploration, and satellite technology.",
        "skills": ["ISRO", "Space Technology", "MyGov", "National Science Initiative", "Planetary Science"]
    },
    {
        "id": "semiconductor_mission",
        "title": "Quiz on India's Semiconductor Journey",
        "issuer": "India Semiconductor Mission & MyGov",
        "authority": "Amitesh Kumar Sinha (JS MeitY & CEO ISM) & Ajit Kumar IAS (CEO MyGov)",
        "date": "2026",
        "type": "National Government Quiz",
        "badge": "MeitY & ISM",
        "image": "public/certificates/cert_semiconductor_mission.jpg",
        "description": "Recognized for participating in the India Semiconductor Mission initiative, highlighting semiconductor fab technology, silicon design ecosystem, and domestic advanced hardware manufacturing.",
        "skills": ["Semiconductor Fab", "Silicon Architecture", "MeitY", "India Semiconductor Mission", "Hardware Tech"]
    },
    {
        "id": "ncb_pledge",
        "title": "Say Yes to Life, No to Drugs — National Pledge",
        "issuer": "Narcotics Control Bureau (NCB), Ministry of Home Affairs",
        "authority": "Govt. of India • Certificate ID: 5934355332",
        "date": "18 October 2023",
        "type": "National Government Pledge",
        "badge": "Govt. of India (NCB)",
        "image": "public/certificates/cert_ncb_pledge.jpg",
        "description": "Official commitment and pledge under the Narcotics Control Bureau, Ministry of Home Affairs, Govt. of India, affirming civic leadership, substance abuse prevention, and forensic integrity.",
        "skills": ["Narcotics Control Bureau", "Ministry of Home Affairs", "Forensic Integrity", "Govt of India"]
    }
]

# Verify all images exist
all_ok = True
for c in certs:
    img_rel = c['image']
    full_p = os.path.join(base_dir, img_rel.replace('/', os.sep))
    if not os.path.exists(full_p):
        print(f"ERROR: Image not found: {full_p}")
        all_ok = False
    else:
        print(f"OK: {c['id']} -> {img_rel}")

if all_ok:
    reg_path = os.path.join(base_dir, 'public', 'certificates', 'registry.json')
    with open(reg_path, 'w', encoding='utf-8') as f:
        json.dump(certs, f, indent=2, ensure_ascii=False)
    print(f"\nSuccessfully wrote {len(certs)} certificates to {reg_path}")
else:
    print("\nAborted writing due to missing images.")
