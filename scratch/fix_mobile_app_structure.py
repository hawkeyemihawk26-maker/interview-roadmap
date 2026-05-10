import json

roadmap_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

# Load the roadmap data
with open(roadmap_path, 'r', encoding='utf-8') as f:
    roadmap_data = json.load(f)

# Find the mobile app development domain and update its structure
found = False
for domain in roadmap_data:
    if domain.get('slug') == 'mobile-app-development':
        domain['foundation'] = {
            "title": "Core Foundations",
            "items": [
                "iOS Development (Swift & SwiftUI)",
                "Android Development (Kotlin & Jetpack Compose)",
                "Cross-Platform Frameworks (React Native, Flutter)",
                "Mobile App Architecture (MVVM, MVI)",
                "Networking & API Integration",
                "Local Storage & Core Data/Room"
            ]
        }
        domain['advanced'] = {
            "title": "Advanced Specializations",
            "items": [
                "Performance Optimization & Profiling",
                "Advanced State Management",
                "Mobile Security & Secure Storage",
                "CI/CD for Mobile (Fastlane, Bitrise)",
                "Deep Linking & Push Notifications",
                "Offline-First Application Design"
            ]
        }
        found = True
        break

if found:
    # Save the updated roadmap data
    with open(roadmap_path, 'w', encoding='utf-8') as f:
        json.dump(roadmap_data, f, indent=2, ensure_ascii=False)
    print("Successfully fixed structure for mobile-app-development in roadmap-data.json")
else:
    print("Mobile app development domain not found in roadmap-data.json")
