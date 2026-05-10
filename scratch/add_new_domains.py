import json
import os

filepath = r'c:\projects\roadmap\src\data\roadmap-data.json'

if not os.path.exists(filepath):
    print(f"Error: File not found at {filepath}")
    exit(1)

with open(filepath, 'r', encoding='utf-8') as f:
    data = json.load(f)

new_domains = [
    {
        "id": "cybersecurity",
        "name": "Cybersecurity / DevSecOps",
        "slug": "cybersecurity-devsecops",
        "icon": "ShieldCheck",
        "description": "Master application security, threat modeling, and secure CI/CD.",
        "foundation": [],
        "advanced": [],
        "interviewVault": []
    },
    {
        "id": "mobile-dev",
        "name": "Mobile App Development",
        "slug": "mobile-app-development",
        "icon": "Smartphone",
        "description": "Master iOS, Android, and cross-platform mobile app development.",
        "foundation": [],
        "advanced": [],
        "interviewVault": []
    },
    {
        "id": "web3",
        "name": "Web3 & Blockchain",
        "slug": "web3-blockchain",
        "icon": "Link",
        "description": "Master smart contracts, dApps, and blockchain architecture.",
        "foundation": [],
        "advanced": [],
        "interviewVault": []
    }
]

# Check if already exists
existing_ids = [item.get('id') for item in data]
added_count = 0

for domain in new_domains:
    if domain['id'] not in existing_ids:
        data.append(domain)
        added_count += 1
        print(f"Added domain: {domain['name']}")
    else:
        print(f"Domain already exists: {domain['name']}")

if added_count > 0:
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Successfully updated {filepath} with {added_count} new domains.")
else:
    print("No new domains were added.")
