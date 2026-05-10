import json
import os

filepath = r"c:\projects\roadmap\scratch\mobile_app_development_100.json"

new_questions = [
    {
        "id": "mobile-dev-81",
        "question": "Explain the principles of Clean Architecture in mobile development.",
        "answer": """Clean Architecture is a software design philosophy that separates the elements of a design into ring levels. The main rule is that source code dependencies can only point inwards.

**Layers**:
1. **Entities**: Enterprise wide business rules.
2. **Use Cases (Domain)**: Application-specific business rules. This layer contains the core logic and is independent of any database or UI.
3. **Interface Adapters (Presentation)**: Converts data from the use cases to a format convenient for the UI (e.g., ViewModels, Presenters).
4. **Frameworks & Drivers (Data/UI)**: The outermost layer where the database, UI, network, and device APIs live.

```mermaid
graph TD
    A[UI / DB / Network] --> B[Presenters / ViewModels]
    B --> C[Use Cases]
    C --> D[Entities]
```
""",
        "difficulty": "Hard",
        "tags": ["Architecture", "Clean Architecture", "Design Patterns"]
    },
    {
        "id": "mobile-dev-82",
        "question": "How do you handle mocking dependencies in mobile unit tests?",
        "answer": """Mocking is essential for isolating the code under test by replacing real dependencies with controlled objects. This ensures tests are fast, predictable, and don't rely on external factors (like a network).

**Common Tools**:
- **Android**: MockK (Kotlin first) or Mockito.
- **iOS**: Cuckoo or manual mocks using protocols.

**Best Practices**:
1. Use constructor injection to provide dependencies, making them easy to mock.
2. Mock only what you need for the test.
3. Verify that specific methods were called on the mock.

```mermaid
graph LR
    A[Unit Test] --> B[Class Under Test]
    B --> C[Mock Repository]
    C -->|Return Dummy Data| B
    B -->|Assert Result| A
```
""",
        "difficulty": "Medium",
        "tags": ["Testing", "Unit Test", "Mocking", "MockK"]
    },
    {
        "id": "mobile-dev-83",
        "question": "What is Fastlane and how does it improve mobile deployment workflows?",
        "answer": """Fastlane is an open-source platform that automates the tedious tasks of mobile app deployment, such as generating screenshots, dealing with code signing, and releasing builds.

**Key Features**:
1. **Deliver**: Uploads screenshots, metadata, and the app to the App Store.
2. **Supply**: Uploads app bundles and metadata to Google Play.
3. **Match**: Automates iOS code signing by syncing certificates and profiles across your team via a git repo.
4. **Screengrab/Snapshot**: Automates taking localized screenshots.

```mermaid
graph TD
    A[Code Commit] --> B[CI Server]
    B --> C[Fastlane]
    C -->|Match| D[Sync Certs]
    C -->|Gym/Gradle| E[Build App]
    C -->|Deliver/Supply| F[Deploy to App Store / Play Store]
```
""",
        "difficulty": "Medium",
        "tags": ["CI/CD", "Fastlane", "Deployment", "Automation"]
    },
    {
        "id": "mobile-dev-84",
        "question": "How can you optimize the launch time of a mobile app?",
        "answer": """App launch time is a critical metric for user experience. Users expect apps to be responsive immediately.

**Types of Launch**:
- **Cold Launch**: App starts from scratch (longest).
- **Warm Launch**: App is in memory but needs to redraw.

**Optimization Strategies**:
1. **Lazy Initialization**: Don't initialize everything at startup. Use lazy loading or initialize on a background thread.
2. **Minimize Main Thread Work**: Keep the main thread free from disk I/O and network calls.
3. **Optimize Layouts**: Avoid deep view hierarchies. Use flat layouts.
4. **Reduce App Size**: Smaller binaries load faster.

```mermaid
graph TD
    A[User Taps App Icon] --> B[OS Loads Binary]
    B --> C[App.onCreate / application:didFinishLaunching]
    C --> D[Initialize Core SDKs]
    D --> E[Inflate First Screen]
    E --> F[App Ready]
    style C fill:#f9f,stroke:#333,stroke-width:2px
```
""",
        "difficulty": "Hard",
        "tags": ["Performance", "Optimization", "App Launch"]
    },
    {
        "id": "mobile-dev-85",
        "question": "Explain the difference between explicit and implicit intents in Android.",
        "answer": """Intents are message objects used to request an action from another app component.

1. **Explicit Intents**: Specify the exact component to start by its class name. Typically used to start components within your own app.
2. **Implicit Intents**: Do not name a specific component. Instead, they declare a general action to perform (e.g., "pick a contact" or "view a webpage"). The OS finds the best component to handle the request by matching the intent against Intent Filters declared in other apps.

```mermaid
graph TD
    A[App A] -->|Implicit Intent: ACTION_SEND| B[Android OS]
    B --> C{Find Matching Apps}
    C -->|App B| D[Gmail]
    C -->|App C| E[WhatsApp]
    B -->|Prompt User| F[App Chooser]
```
""",
        "difficulty": "Easy",
        "tags": ["Android", "Intents", "Component Communication"]
    },
    {
        "id": "mobile-dev-86",
        "question": "How do you handle permissions in modern Android and iOS apps?",
        "answer": """Both platforms require apps to request permissions at runtime for sensitive features (camera, location, contacts).

**Best Practices**:
1. **Ask when needed**: Don't ask for all permissions at startup. Ask when the user tries to use the feature.
2. **Explain why**: Provide a rationale before showing the system prompt if the permission is critical.
3. **Handle denial gracefully**: Disable the feature or show a message explaining that permission is required.

```mermaid
graph TD
    A[User Clicks Camera Button] --> B{Permission Granted?}
    B -- Yes --> C[Open Camera]
    B -- No --> D{Show Rationale?}
    D -- Yes --> E[Show Explanation Dialog]
    E --> F[Request Permission]
    D -- No --> F
    F --> G{User Allows?}
    G -- Yes --> C
    G -- No --> H[Show Permission Denied State]
```
""",
        "difficulty": "Medium",
        "tags": ["Permissions", "Security", "Android", "iOS"]
    },
    {
        "id": "mobile-dev-87",
        "question": "What are the best practices for implementing WebViews in mobile apps?",
        "answer": """WebViews allow displaying web content within a native app. They must be handled carefully for security and performance.

**Best Practices**:
1. **Disable JavaScript if not needed**: Reduces the attack surface.
2. **Use HTTPS**: Ensure all content is loaded over a secure connection.
3. **Handle SSL Errors**: Never ignore SSL certificate errors in production.
4. **Inject CSS/JS carefully**: Use safe methods for communication between web and native code.
5. **Consider alternatives**: Use Custom Tabs (Android) or SFSafariViewController (iOS) for a better and safer user experience when viewing external links.

```mermaid
graph LR
    A[App] -->|Load URL| B[WebView]
    B -->|Execute| C[JavaScript]
    C -->|Bridge| A
    style B fill:#fff,stroke:#333,stroke-width:2px
```
""",
        "difficulty": "Medium",
        "tags": ["WebView", "Security", "Hybrid"]
    },
    {
        "id": "mobile-dev-88",
        "question": "What is Jailbreak (iOS) and Root (Android) detection, and why do apps use it?",
        "answer": """Jailbreaking and Rooting allow users to bypass the OS security model, giving them full control over the file system and system settings.

**Why detect it?**
1. **Security**: Compromised devices are more vulnerable to malware and data theft.
2. **Fraud Prevention**: Users can bypass in-app purchase checks or modify app behavior.
3. **Compliance**: Many banking and enterprise apps require running on unmodified OS versions to ensure data security.

Detection involves checking for the presence of specific files (e.g., Cydia on iOS, su binary on Android) or checking system properties.

```mermaid
graph TD
    A[App Start] --> B[Run Security Checks]
    B --> C{Device Rooted/Jailbroken?}
    C -- Yes --> D[Alert User & Terminate / Limit Features]
    C -- No --> E[Continue Normal Operation]
```
""",
        "difficulty": "Hard",
        "tags": ["Security", "Jailbreak", "Root", "Detection"]
    },
    {
        "id": "mobile-dev-89",
        "question": "Explain the concept of 'State' in declarative UI frameworks like Jetpack Compose or SwiftUI.",
        "answer": """In declarative UI, the UI is a function of state: `UI = f(State)`. When the state changes, the UI automatically updates to reflect the new state.

**Key Concepts**:
1. **State**: The data that can change over time and affects what is displayed on the screen.
2. **Recomposition (Compose) / Rerendering (SwiftUI)**: The process of updating the UI when state changes. The framework intelligently updates only the parts of the UI that depend on the changed state.
3. **State Hoisting**: Moving state up to a common ancestor to share it between components or make components stateless.

```mermaid
graph LR
    A[State] -->|Triggers| B[Recomposition]
    B -->|Produces| C[Updated UI]
    C -->|User Interaction| D[Update State]
    D --> A
```
""",
        "difficulty": "Medium",
        "tags": ["UI", "Jetpack Compose", "SwiftUI", "State Management"]
    },
    {
        "id": "mobile-dev-90",
        "question": "What are the common reasons for app rejection on the App Store and Google Play?",
        "answer": """Understanding common rejection reasons helps in planning a smooth release.

**Common Reasons**:
1. **Crashes and Bugs**: Apps must be stable and tested.
2. **Broken Links**: All links (privacy policy, support) must work.
3. **Incomplete Information**: Missing demo accounts for review or poor metadata.
4. **Privacy Violations**: Not having a privacy policy or asking for unnecessary permissions.
5. **Copycat Apps**: Apps that look too similar to existing popular apps.
6. **Payment Systems**: Bypassing in-app purchase systems for digital goods on iOS.

```mermaid
graph TD
    A[Submit App] --> B[Review Process]
    B --> C{Meets Guidelines?}
    C -- Yes --> D[App Approved]
    C -- No --> E[App Rejected]
    E --> F[Fix Issues & Resubmit]
    F --> B
```
""",
        "difficulty": "Easy",
        "tags": ["App Store", "Google Play", "Guidelines", "Rejection"]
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

print(f"Successfully appended questions 81-90. Total questions: {len(data)}")
