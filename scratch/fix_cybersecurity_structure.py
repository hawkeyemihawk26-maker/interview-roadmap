import json

roadmap_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(roadmap_path, 'r', encoding='utf-8') as f:
    roadmap_data = json.load(f)

for domain in roadmap_data:
    if domain.get('id') == 'cybersecurity':
        domain['foundation'] = {
            "title": "Core Security Foundations",
            "items": [
                "Network Security & Protocols",
                "Cryptography Basics",
                "Identity & Access Management (IAM)",
                "Vulnerability Assessment"
            ]
        }
        domain['advanced'] = {
            "title": "Advanced DevSecOps & Operations",
            "items": [
                "Zero Trust Architecture",
                "Cloud Security (CSPM/CWPP)",
                "Automated Security Testing (SAST/DAST)",
                "Incident Response & Threat Hunting"
            ]
        }
        print("Updated cybersecurity domain structure.")
        break

with open(roadmap_path, 'w', encoding='utf-8') as f:
    json.dump(roadmap_data, f, indent=2, ensure_ascii=False)

print("Successfully updated roadmap-data.json")
