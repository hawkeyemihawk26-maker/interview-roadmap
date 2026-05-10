import json
import os

filepath = r"c:\projects\roadmap\scratch\mobile_app_development_100.json"

new_questions = [
    {
        "id": "mobile-dev-91",
        "question": "What is modularization in mobile app development and what are its benefits?",
        "answer": """Modularization is the practice of breaking a large codebase into smaller, independent, and self-contained modules (e.g., feature modules, core modules, library modules).

**Benefits**:
1. **Faster Build Times**: Only modified modules need to be recompiled.
2. **Better Code Ownership**: Teams can work on separate modules without conflicts.
3. **Reusability**: Common modules can be shared across different apps.
4. **Dynamic Delivery**: On Android, feature modules can be downloaded on demand.

```mermaid
graph TD
    A[App Module] --> B[Feature A Module]
    A --> C[Feature B Module]
    B --> D[Core Network Module]
    C --> D
    B --> E[Core UI Module]
    C --> E
```
""",
        "difficulty": "Hard",
        "tags": ["Architecture", "Modularization", "Build Speed"]
    },
    {
        "id": "mobile-dev-92",
        "question": "What is Snapshot Testing and how is it used in mobile development?",
        "answer": """Snapshot testing (or screenshot testing) is a way to verify that your UI looks exactly as expected. It works by taking a screenshot of a component or screen and comparing it to a reference "golden" image stored in the repository.

**Workflow**:
1. Render the UI component in a test environment.
2. Take a screenshot (the snapshot).
3. Compare the snapshot with the reference image.
4. If they differ, the test fails, indicating a visual regression or an intentional change.

It is highly effective for catching unintended UI changes.

```mermaid
graph LR
    A[Render UI] --> B[Capture Snapshot]
    B --> C{Reference Exists?}
    C -- Yes --> D[Compare Images]
    D --> E{Match?}
    E -- Yes --> F[Test Passes]
    E -- No --> G[Test Fails]
    C -- No --> H[Save as Reference]
```
""",
        "difficulty": "Medium",
        "tags": ["Testing", "Snapshot Testing", "UI Testing"]
    },
    {
        "id": "mobile-dev-93",
        "question": "How do you handle different screen sizes and orientations in mobile apps?",
        "answer": """Mobile devices come in a vast variety of screen sizes, aspect ratios, and resolutions. Apps must be responsive.

**Strategies**:
1. **Auto Layout (iOS) / ConstraintLayout (Android)**: Use flexible constraints that adapt to screen size changes.
2. **Declarative UI**: SwiftUI and Jetpack Compose make responsive design easier with flexible layouts and modifiers.
3. **Alternative Layouts**: Provide different layout files or composables for tablets vs phones or landscape vs portrait.
4. **Window Size Classes**: Google's recommended approach to categorize screen sizes (Compact, Medium, Expanded) and adapt UI accordingly.

```mermaid
graph TD
    A[Device Screen] --> B{Check Size Class}
    B -->|Compact Phone| C[Single Column Layout]
    B -->|Medium Foldable| D[Adaptive Layout]
    B -->|Expanded Tablet| E[Master-Detail Layout]
```
""",
        "difficulty": "Medium",
        "tags": ["UI", "Responsive Design", "Android", "iOS"]
    },
    {
        "id": "mobile-dev-94",
        "question": "How do you profile frame rate and detect UI jank in mobile apps?",
        "answer": """UI jank occurs when the app drops frames, resulting in a stuttering or non-fluid experience. To maintain a smooth 60fps (or 120fps), each frame must be rendered in less than 16.6ms (or 8.3ms).

**Tools**:
- **Android**: Profile HWUI rendering, Systrace, or Perfetto.
- **iOS**: Instruments (Core Animation template).

**Common Causes**:
1. Doing heavy work (I/O, parsing) on the main thread.
2. Overdraw (drawing the same pixel multiple times).
3. Inefficient layout inflation or measuring.

```mermaid
graph LR
    A[Frame 1] -->|16ms| B[Frame 2]
    B -->|40ms Jank!| C[Frame 3]
    C -->|16ms| D[Frame 4]
    style B fill:#f99,stroke:#333,stroke-width:2px
```
""",
        "difficulty": "Hard",
        "tags": ["Performance", "UI Jank", "Profiling", "Framerate"]
    },
    {
        "id": "mobile-dev-95",
        "question": "How do you implement Biometric Authentication in mobile apps?",
        "answer": """Biometric authentication (Face ID, Touch ID, Fingerprint) provides a secure and convenient way for users to log in.

**Implementation**:
- **iOS**: Use the LocalAuthentication framework. You evaluate the policy (e.g., `deviceOwnerAuthenticationWithBiometrics`) and handle the success or failure callback.
- **Android**: Use the BiometricPrompt API. It provides a standard system dialog and handles the hardware interaction.

Always fallback to a PIN or password if biometrics fail or are unavailable.

```mermaid
graph TD
    A[User requests Login] --> B{Biometrics Available?}
    B -- Yes --> C[Show Biometric Prompt]
    C --> D{Success?}
    D -- Yes --> E[Grant Access]
    D -- No --> F[Show Error / Fallback]
    B -- No --> G[Show Password Fallback]
```
""",
        "difficulty": "Medium",
        "tags": ["Security", "Biometrics", "Authentication"]
    },
    {
        "id": "mobile-dev-96",
        "question": "What is Geofencing and how is it used in mobile apps?",
        "answer": """Geofencing combines awareness of the user's current location with awareness of the user's proximity to locations that may be of interest.

**How it works**:
1. Define a circular area (the geofence) with a latitude, longitude, and radius.
2. The app registers the geofence with the OS.
3. The OS monitors the device's location and triggers an event when the device enters, exits, or dwells in the geofence area.
4. The app handles the event (e.g., sends a notification or updates state).

```mermaid
graph TD
    A[Define Geofence Center & Radius] --> B[Register with OS]
    B --> C{User Enters Area?}
    C -- Yes --> D[Trigger Event / Notification]
    C -- No --> E[Continue Monitoring]
```
""",
        "difficulty": "Medium",
        "tags": ["Location", "Geofencing", "Sensors"]
    },
    {
        "id": "mobile-dev-97",
        "question": "Explain the role of Feature Flags and Remote Configuration in mobile apps.",
        "answer": """Feature Flags (or toggles) allow you to enable or disable features remotely without releasing a new version of the app. Remote Configuration goes a step further by allowing you to change app behavior and appearance dynamically.

**Benefits**:
1. **Gradual Rollouts**: Enable a feature for a small percentage of users to test stability.
2. **A/B Testing**: Show different variations of a feature to different groups to measure performance.
3. **Kill Switch**: Quickly disable a buggy feature in production.

```mermaid
graph LR
    A[App Starts] --> B[Fetch Remote Config]
    B --> C{Feature X Enabled?}
    C -- Yes --> D[Show Feature X]
    C -- No --> E[Hide Feature X]
```
""",
        "difficulty": "Medium",
        "tags": ["Analytics", "Feature Flags", "Remote Config"]
    },
    {
        "id": "mobile-dev-98",
        "question": "What are the key points of the App Store Review Guidelines regarding safety and user privacy?",
        "answer": """Apple and Google have strict guidelines to protect users.

**Key Points**:
1. **User Safety**: Apps must not contain offensive or harmful content. They must have a way to report objectionable content in user-generated content apps.
2. **Privacy**: Apps must have a privacy policy. They must explain why they need permissions. iOS apps must use the App Tracking Transparency (ATT) framework to ask permission to track users across other apps and websites.
3. **Data Collection**: Apps should only collect data necessary for their core function.

```mermaid
graph TD
    A[App Store Guidelines] --> B[Safety]
    A --> C[Privacy]
    B --> D[Content Moderation]
    C --> E[Data Minimization]
    C --> F[User Consent ATT]
```
""",
        "difficulty": "Medium",
        "tags": ["App Store", "Guidelines", "Privacy", "Safety"]
    },
    {
        "id": "mobile-dev-99",
        "question": "Compare CocoaPods, Carthage, and Swift Package Manager (SPM) for iOS dependency management.",
        "answer": """Managing dependencies is crucial for code reuse.

1. **CocoaPods**: The oldest and most popular. It modifies the Xcode project file and creates a workspace. It is centralized and easy to use but can be slow.
2. **Carthage**: A decentralized manager. It builds dependencies into frameworks but requires manual integration into the project. It doesn't modify the project file.
3. **Swift Package Manager (SPM)**: Apple's official tool. Integrated directly into Xcode. It is the future of iOS dependency management, being fast and easy to use, though some older libraries may not support it yet.

```mermaid
graph TD
    A[iOS Project] --> B{Choose Manager}
    B -->|CocoaPods| C[Podfile -> Workspace]
    B -->|Carthage| D[Cartfile -> Manual Frameworks]
    B -->|SPM| E[Package.swift -> Xcode Integrated]
```
""",
        "difficulty": "Medium",
        "tags": ["iOS", "Dependency Management", "CocoaPods", "SPM"]
    },
    {
        "id": "mobile-dev-100",
        "question": "How do you implement on-device AI/Machine Learning in mobile apps?",
        "answer": """On-device ML allows running models directly on the user's device, offering benefits like low latency, offline availability, and enhanced privacy.

**Frameworks**:
- **iOS**: Core ML. It integrates with on-device hardware (Neural Engine) for acceleration. You can convert models from TensorFlow or PyTorch to Core ML format.
- **Android**: ML Kit (Google's solution for common tasks) and TensorFlow Lite (for custom models).

**Common Use Cases**:
- Image labeling, text recognition (OCR), face detection, and natural language processing.

```mermaid
graph LR
    A[Input Data: Image/Text] --> B[On-Device Model]
    B -->|Inference| C[Result: Label/Prediction]
    C --> D[Update UI]
```
""",
        "difficulty": "Hard",
        "tags": ["AI", "Machine Learning", "CoreML", "ML Kit"]
    }
]

# Load existing JSON
if os.path.exists(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
else:
    data = []

# Append new questions
data.extend(new_questions)

# Write back
with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Successfully appended questions 91-100. Total questions: {len(data)}")
