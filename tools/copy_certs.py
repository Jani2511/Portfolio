import os
import shutil

src_dir = r'C:\Users\Administrator\Documents\O+ Connect'
dst_dir = r'C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\public\certificates'

file_mappings = {
    'Data Literacy with AI_certificate.jpg': 'cert_data_literacy.jpg',
    'AI-Powered A_B Testing_certificate.jpg': 'cert_ai_ab_testing.jpg',
    'Introduction to SQL_certificate.jpg': 'cert_sql_intro.jpg',
    'SQL Intermediate_certificate.jpg': 'cert_sql_intermediate.jpg',
    'Introduction to Python_certificate.jpg': 'cert_python.jpg',
    'Generative AI in Practice_certificate.jpg': 'cert_generative_ai.jpg',
    'Prompt Engineering_certificate.jpg': 'cert_prompt_engineering.jpg',
    'Data Analytics with AI_certificate.jpg': 'cert_data_analytics.jpg',
    'Vibe Coding_certificate.jpg': 'cert_vibe_coding.jpg',
    '1789919368350.jpg': 'cert_vaultofcodes_workshop.jpg',
    '1789919368707.jpg': 'cert_vaultofcodes_assessment.jpg',
    'certificate.jpg': 'cert_isro_space_day.jpg',
    'certificate (1).jpg': 'cert_semiconductor_mission.jpg',
    'certificate (2).jpg': 'cert_ncb_pledge.jpg',
}

for src_name, dst_name in file_mappings.items():
    src_path = os.path.join(src_dir, src_name)
    dst_path = os.path.join(dst_dir, dst_name)
    if os.path.exists(src_path):
        shutil.copy2(src_path, dst_path)
        print(f"Copied {src_name} -> {dst_name}")
    elif os.path.exists(dst_path):
        print(f"Already exists in dst: {dst_name}")
    else:
        print(f"WARNING: {src_name} not found in {src_dir}")
