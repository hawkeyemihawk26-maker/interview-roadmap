import json
import os

filepath = r"c:\projects\roadmap\scratch\mobile_app_development_100.json"

new_questions = [
    {
        "id": "mobile-dev-71",
        "question": "Explain the difference between Deep Links, Universal Links (iOS), and App Links (Android).",
        "answer": """Deep Linking is a mechanism that allows a mobile app to be opened to a specific page or content via a URL. There are three main types:

1. **Custom URL Schemes**: Traditional deep links (e.g., `myapp://profile`). They are easy to implement but lack security because any app can register the same scheme, leading to conflicts. If the app is not installed, the link fails unless handled by a fallback.

2. **Universal Links (iOS)**: Apple's standard for deep linking. They use standard HTTP/HTTPS links (e.g., `https://mywebsite.com/profile`). The OS verifies ownership of the domain via a `apple-app-site-association` file hosted on the website. If the app is installed, it opens directly without prompting the user. If not, it opens the website in Safari.

3. **App Links (Android)**: Google's equivalent to Universal Links. They also use HTTP/HTTPS links and verify ownership via a Digital Asset Links JSON file hosted on the web server. They provide a seamless user experience and prevent link hijacking.

Here is a diagram showing how the OS handles Universal Links / App Links:

```mermaid
graph TD
    A[User clicks HTTPS Link] --> B{App Installed?}
    B -- Yes --> C{Domain Verified?}
    C -- Yes --> D[Open Specific Content in App]
    C -- No --> E[Open in Browser]
    B -- No --> E
    E --> F[Fallback: Suggest App Download]
```
""",
        "difficulty": "Medium",
        "tags": ["Deep Linking", "iOS", "Android", "Navigation"]
    },
    {
        "id": "mobile-dev-72",
        "question": "How can you optimize the size of a mobile application?",
        "answer": """Optimizing app size is crucial for improving download and retention rates. Large apps deter users, especially in regions with limited bandwidth. Key strategies include:

1. **Asset Optimization**: Compress images (use WebP format), use vector graphics (SVG/VectorDrawable) instead of multi-density bitmaps, and remove unused assets.
2. **Code Shrinking and Obfuscation**: Use ProGuard or R8 on Android to remove unused code and resources, and obfuscate the remaining code to reduce size and improve security.
3. **App Bundles & App Thinning**: Use Android App Bundles (.aab) to deliver optimized APKs tailored to the specific device configuration (ABI, screen density, language). On iOS, leverage App Thinning (Slicing, On-Demand Resources, and Bitcode) to achieve the same result.
4. **Dynamic Delivery**: Download non-critical features or assets only when needed (Dynamic Features on Android).

```mermaid
graph LR
    A[Source Code & Assets] --> B[R8/ProGuard Shrinking]
    A --> C[Image Compression WebP]
    B --> D[App Bundle / App Thinning]
    C --> D
    D --> E[Optimized Device APK/IPA]
```
""",
        "difficulty": "Medium",
        "tags": ["Optimization", "App Size", "Android", "iOS"]
    },
    {
        "id": "mobile-dev-73",
        "question": "Describe the best practices for handling background tasks in Android and iOS.",
        "answer": """Handling background tasks efficiently is critical for battery life and system performance. Both platforms have strict limits on what can be done in the background.

**Android**:
- **WorkManager**: The recommended solution for persistent work. It handles constraints (like charging, network availability) and guarantees execution even if the app or device restarts.
- **Foreground Services**: Used for tasks that the user is actively aware of (e.g., music playback).
- **AlarmManager**: For precise time-based scheduling.

**iOS**:
- **Background Tasks Framework**: Allows requesting time from the OS to run tasks in the background (e.g., background app refresh, database cleanup).
- **Silent Push Notifications**: Wakes up the app to download content in the background.

```mermaid
sequenceDiagram
    participant App
    participant OS
    participant WorkManager/BGTasks
    
    App->>OS: Schedule Background Task (with constraints)
    OS->>OS: Wait for conditions (e.g., WiFi, Charging)
    OS->>WorkManager/BGTasks: Trigger Execution
    WorkManager/BGTasks->>App: Run Task
    App->>WorkManager/BGTasks: Mark Task Completed
```
""",
        "difficulty": "Hard",
        "tags": ["Background Processing", "Android", "iOS", "Performance"]
    },
    {
        "id": "mobile-dev-74",
        "question": "How do you implement secure data storage in a mobile app?",
        "answer": """Storing sensitive data (like tokens, passwords, or personal info) securely is a fundamental requirement for mobile apps.

**Key Mechanisms**:
1. **iOS Keychain**: A secure database for storing small chunks of sensitive data. It encrypts data using hardware-backed keys and survives app uninstalls.
2. **Android Keystore & EncryptedSharedPreferences**: The Keystore system lets you store cryptographic keys securely. `EncryptedSharedPreferences` automatically encrypts keys and values in a standard SharedPreferences file.
3. **Database Encryption**: For large amounts of data, use encrypted databases like SQLCipher or encrypted Realm.

Never store sensitive data in plain text in standard files, SharedPreferences, or NSUserDefaults.

```mermaid
graph TD
    A[App Request to Store Data] --> B{Sensitive?}
    B -- Yes --> C[Encrypt Data]
    C --> D[Store in Keychain / EncryptedSharedPreferences]
    D --> E[Hardware Backed Security]
    B -- No --> F[Store in standard SharedPreferences / UserDefaults]
```
""",
        "difficulty": "Hard",
        "tags": ["Security", "Data Storage", "Keychain", "Android Keystore"]
    },
    {
        "id": "mobile-dev-75",
        "question": "Explain the workflow of In-App Purchases (IAP) and Receipt Validation.",
        "answer": """In-App Purchases allow users to buy digital content or subscriptions. The workflow involves the app, the app store (Apple/Google), and ideally, a backend server for verification.

**Workflow**:
1. App requests product list from the Store.
2. User initiates a purchase.
3. Store processes payment and returns a receipt/token to the app.
4. **Receipt Validation**: To prevent fraud, the app sends the receipt to its backend server.
5. The backend server verifies the receipt with Apple or Google servers.
6. If valid, the backend grants the content and notifies the app.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant App Store
    participant Backend
    
    User->>App: Buy Item
    App->>App Store: Initiate Purchase
    App Store->>User: Prompt for Payment
    User->>App Store: Authorize
    App Store->>App: Return Receipt
    App->>Backend: Send Receipt for Validation
    Backend->>App Store: Verify Receipt
    App Store->>Backend: Receipt Valid
    Backend->>App: Grant Content
```
""",
        "difficulty": "Hard",
        "tags": ["IAP", "Monetization", "Security", "Backend"]
    },
    {
        "id": "mobile-dev-76",
        "question": "How do push notifications work in a mobile app architecture?",
        "answer": """Push notifications allow servers to send information to mobile devices even when the app is not running. They rely on centralized services provided by Apple and Google.

**Components**:
1. **Provider Server**: Your backend server that generates notifications.
2. **Push Notification Service**: APNs (Apple Push Notification service) for iOS and FCM (Firebase Cloud Messaging) for Android.
3. **Client App**: The mobile app that receives the notification.

**Flow**:
1. App registers for remote notifications and receives a unique device token.
2. App sends this token to your backend server.
3. When the backend wants to send a message, it sends it to APNs/FCM along with the device token.
4. APNs/FCM delivers the message to the device.

```mermaid
graph LR
    A[Backend Server] -->|Send Payload + Token| B[FCM / APNs]
    B -->|Push Message| C[User Device]
    C -->|Trigger| D[App / Notification Center]
```
""",
        "difficulty": "Medium",
        "tags": ["Notifications", "Push", "FCM", "APNs"]
    },
    {
        "id": "mobile-dev-77",
        "question": "What are the common strategies for Offline-First data synchronization?",
        "answer": """Offline-First apps are designed to work seamlessly without an internet connection, syncing data when connectivity is restored.

**Strategies**:
1. **Local Database as Source of Truth**: The UI always reads from the local database (e.g., Room, CoreData). Network operations update the local DB.
2. **Queueing Operations**: User actions performed offline are queued in a local persistent queue and executed when online.
3. **Conflict Resolution**:
   - **Last Write Wins**: Simple but can lose data.
   - **Timestamp-based**: Uses modification times.
   - **Manual/User Merging**: Prompts the user to resolve conflicts.

```mermaid
graph TD
    A[User Action] --> B[Update Local DB]
    B --> C[Queue Sync Task]
    C --> D{Is Online?}
    D -- Yes --> E[Push to Server]
    E --> F[Handle Conflicts]
    D -- No --> G[Wait for Connectivity]
    G --> D
```
""",
        "difficulty": "Hard",
        "tags": ["Offline-First", "Data Sync", "Architecture"]
    },
    {
        "id": "mobile-dev-78",
        "question": "How do you profile and optimize memory usage in a mobile application?",
        "answer": """Memory profiling is essential to prevent crashes (Out of Memory errors) and ensure smooth performance.

**Steps**:
1. **Identify Leaks**: Use tools like LeakCanary (Android) or Xcode Memory Graph Debugger to find objects that are not being garbage collected/deallocated.
2. **Analyze Heap Dumps**: Look for large memory consumers (e.g., bitmaps, cached data).
3. **Optimize Bitmaps**: Scale images to the required view size, use appropriate color configurations (e.g., ARGB_8888 vs RGB_565), and recycle them when done.
4. **Avoid Retain Cycles**: In iOS (Swift), use `weak` or `unowned` references in closures to prevent strong reference cycles.

```mermaid
graph LR
    A[Run App with Profiler] --> B[Monitor Memory Graph]
    B --> C{Look for Growing Baseline}
    C -- Yes --> D[Capture Heap Dump]
    D --> E[Identify Retained Objects]
    E --> F[Fix Reference Leaks]
    C -- No --> G[Normal Operation]
```
""",
        "difficulty": "Hard",
        "tags": ["Performance", "Memory Management", "Profiling", "Leaks"]
    },
    {
        "id": "mobile-dev-79",
        "question": "Discuss the trade-offs between Native development and Cross-Platform frameworks (like Flutter or React Native).",
        "answer": """Choosing between Native and Cross-Platform is a strategic decision based on project requirements, budget, and timeline.

**Native (Swift/Kotlin)**:
- **Pros**: Best performance, full access to platform APIs, immediate support for new OS features, superior UX.
- **Cons**: Separate codebases, higher cost, longer development time.

**Cross-Platform (Flutter/React Native)**:
- **Pros**: Single codebase for both platforms, faster time to market, lower cost, hot reload.
- **Cons**: Bridge overhead (React Native), non-native UI look and feel (sometimes), dependency on third-party plugins for native features.

```mermaid
graph TD
    A[Project Requirements] --> B{Need Best Performance & OS Integration?}
    B -- Yes --> C[Choose Native]
    B -- No --> D{Need Fast Delivery & Lower Cost?}
    D -- Yes --> E[Choose Cross-Platform]
    D -- No --> F[Analyze Further]
```
""",
        "difficulty": "Medium",
        "tags": ["Architecture", "Cross-Platform", "Native", "Flutter", "React Native"]
    },
    {
        "id": "mobile-dev-80",
        "question": "What is code obfuscation and why is it important for mobile app security?",
        "answer": """Code obfuscation is the process of modifying the source code or compiled bytecode to make it difficult for humans to understand or reverse-engineer, while preserving its functionality.

**Importance**:
1. **Prevents Reverse Engineering**: Makes it harder for attackers to understand your proprietary logic, algorithms, or API endpoints.
2. **Protects Intellectual Property**: Deters competitors from copying your code.
3. **Enhances Security**: Hides sensitive strings and logic, making it harder to find vulnerabilities or patch security checks.

Tools like **ProGuard** and **R8** on Android provide shrinking and obfuscation. iOS relies more on binary stripping and the fact that compiled Swift/Obj-C is harder to decompile than Java bytecode, but advanced obfuscators exist.

```mermaid
graph LR
    A[Original Code: calculatePremium] --> B[Obfuscator]
    B --> C[Obfuscated Code: a.b.c]
    C --> D[Harder to Reverse Engineer]
```
""",
        "difficulty": "Medium",
        "tags": ["Security", "Obfuscation", "Reverse Engineering", "ProGuard"]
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

print(f"Successfully appended questions 71-80. Total questions: {len(data)}")
