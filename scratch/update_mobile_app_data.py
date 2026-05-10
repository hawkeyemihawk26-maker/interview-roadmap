import json
import os

roadmap_path = r"c:\projects\roadmap\src\data\roadmap-data.json"
mobile_app_path = r"c:\projects\roadmap\scratch\mobile_app_development_100.json"

# Load the 100 questions
with open(mobile_app_path, 'r', encoding='utf-8') as f:
    mobile_questions = json.load(f)

# Load the roadmap data
with open(roadmap_path, 'r', encoding='utf-8') as f:
    roadmap_data = json.load(f)

# Find the mobile app development domain and update it
found = False
for domain in roadmap_data:
    if domain.get('slug') == 'mobile-app-development':
        domain['interviewVault'] = mobile_questions
        found = True
        break

if found:
    # Save the updated roadmap data
    with open(roadmap_path, 'w', encoding='utf-8') as f:
        json.dump(roadmap_data, f, indent=2, ensure_ascii=False)
    print(f"Successfully updated roadmap-data.json with {len(mobile_questions)} questions.")
else:
    print("Mobile app development domain not found in roadmap-data.json")
