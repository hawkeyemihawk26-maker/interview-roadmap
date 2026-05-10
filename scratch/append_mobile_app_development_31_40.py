import json
import os

filepath = 'c:/projects/roadmap/scratch/mobile_app_development_100.json'

if not os.path.exists(filepath):
    print(f"Error: File not found at {filepath}")
    exit(1)

with open(filepath, 'r', encoding='utf-8') as f:
    questions = json.load(f)

new_questions = [
  {
    "id": "mobile-dev-31",
    "question": "How do you implement Biometric Authentication in Mobile Apps?",
    "answer": "Biometric authentication (Face ID, Touch ID, Fingerprint) provides a secure and convenient way for users to log into apps or authorize sensitive actions. Both platforms provide APIs to access device biometrics without exposing the actual biometric data (like face scans or fingerprint images) to the app. In iOS, you use the **LocalAuthentication** framework. You check if biometrics are available using `canEvaluatePolicy` and then prompt the user using `evaluatePolicy`. In Android, you use the **BiometricPrompt** API, which provides a standard system dialog across different Android versions and device manufacturers. The data itself is stored securely in the device's hardware (Secure Enclave on iOS, TEE on Android). The OS handles the matching and only returns a success or failure boolean to the app. For maximum security, successful biometric authentication should be used to unlock a cryptographic key in the Keystore/Keychain, which is then used to decrypt user data or tokens.\n\n### Biometric Auth Flow\n\n```mermaid\ngraph TD\n    App[App Requests Auth] --> API[System Biometric API]\n    API --> Dialog[Show System Dialog]\n    Dialog --> Hardware[Hardware Sensor]\n    Hardware -->|Match| API\n    API -->|Success/Fail| App\n    \n    style Hardware fill:#ef4444,color:#fff\n```",
    "difficulty": "Medium",
    "tags": ["Security", "Biometrics", "FaceID", "Fingerprint"]
  },
  {
    "id": "mobile-dev-32",
    "question": "Explain Data Encryption at Rest in Mobile Applications.",
    "answer": "Data encryption at rest ensures that data stored on the device's local storage is unreadable if the device is lost, stolen, or accessed by a malicious application. Both iOS and Android provide built-in full-disk encryption, but apps often need to add an extra layer of encryption for highly sensitive data. In Android, libraries like **EncryptedSharedPreferences** or SQLCipher for Room can be used. EncryptedSharedPreferences automatically encrypts keys and values using keys stored in the Android Keystore. In iOS, you can use the **Data Protection API** by setting the `accessibility` attribute when saving files or Keychain items (e.g., `kSecAttrAccessibleWhenUnlocked`). For database encryption, SQLCipher is a popular open-source extension to SQLite that provides transparent 256-bit AES encryption of database files. This ensures that even if an attacker manages to extract the database file from the device backup or through root access, they cannot read the content without the decryption key.\n\n### Encryption at Rest\n\n```mermaid\ngraph LR\n    App[App Data] -->|Encrypt with Key| Crypto[Encryption Engine]\n    Crypto -->|Saves| Storage[Encrypted File / DB]\n    Key[Key in Keystore/Keychain] --> Crypto\n    \n    style Key fill:#f59e0b,color:#fff\n```",
    "difficulty": "Hard",
    "tags": ["Security", "Encryption", "Storage"]
  },
  {
    "id": "mobile-dev-33",
    "question": "How do you optimize App Launch Time?",
    "answer": "App launch time is a critical metric for user retention; users expect apps to open and become interactive within a few seconds. App launch is categorized into three types: **Cold Launch** (app starts from scratch, slowest), **Warm Launch** (app is in memory but needs to redraw), and **Hot Launch** (app is fully in memory and just brought to foreground). To optimize cold launch time, developers should focus on: 1. **Lazy Initialization**: Do not initialize all libraries and services in the `Application.onCreate()` or `AppDelegate` during startup. Only initialize what is strictly needed for the first screen. 2. **Optimize Layouts**: Use flat view hierarchies to reduce layout measurement time. 3. **Avoid Main Thread Blocking**: Do not perform heavy I/O operations or network calls on the main thread during startup. 4. **Baseline Profiles (Android)**: Provide a list of classes and methods that the OS should pre-compile to improve app startup speed. Continuous monitoring using Firebase Performance or Xcode Instruments is essential to prevent regressions.\n\n### Cold Launch Timeline\n\n```mermaid\ngraph TD\n    Click[User Clicks Icon] --> OS[OS Creates Process]\n    OS --> Init[App Initialization]\n    Init --> Create[First Screen Created]\n    Create --> Draw[First Frame Drawn]\n    Draw --> Idle[App Interactive]\n    \n    style Init fill:#ef4444,color:#fff\n    style Create fill:#ef4444,color:#fff\n```",
    "difficulty": "Hard",
    "tags": ["Performance", "Optimization", "App Launch"]
  },
  {
    "id": "mobile-dev-34",
    "question": "How do you implement retry logic for failed network requests?",
    "answer": "In mobile environments, network connections are often unstable as users move between Wi-Fi and cellular networks or enter dead zones. Simply failing a request and showing an error message provides a poor user experience. Implementing smart retry logic can make the app feel more robust. A common strategy is **Exponential Backoff with Jitter**. Instead of retrying immediately, the app waits for a short duration (e.g., 1 second). If it fails again, it doubles the wait time (2 seconds, then 4 seconds, etc.). Jitter adds a small amount of random noise to the wait time to prevent all devices from retrying at the exact same time and overwhelming the server (Thundering Herd problem). In reactive programming with Rx or Combine, this can be implemented using operators like `retryWhen`. In Kotlin Coroutines, it can be written with a simple loop and `delay()`. It is important to set a maximum number of retries and only retry for transient errors (like network timeouts or 5xx server errors), not for client errors like 4xx (e.g., Invalid credentials).\n\n### Exponential Backoff\n\n```mermaid\ngraph TD\n    Req[Send Request] -->|Fail| Wait1[Wait 1s] --> Req\n    Req -->|Fail| Wait2[Wait 2s] --> Req\n    Req -->|Fail| Wait3[Wait 4s] --> Req\n    Req -->|Success| Done[Complete]\n```",
    "difficulty": "Medium",
    "tags": ["Networking", "Resilience", "Retry"]
  },
  {
    "id": "mobile-dev-35",
    "question": "Explain Clean Architecture in Mobile Development.",
    "answer": "Clean Architecture, popularized by Robert C. Martin (Uncle Bob), is a software design philosophy that separates the elements of a design into ring levels. The main rule of Clean Architecture is that code dependencies can only point inwards. The core of the application contains the business logic (Entities and Use Cases), which are independent of any external frameworks, UI, or databases. In mobile development, a typical Clean Architecture implementation has three layers: 1. **Data Layer**: Handles data retrieval from network, database, or cache. Contains Repositories and Data Sources. 2. **Domain Layer**: The most important layer. It contains the business logic, Entities, and Use Cases (interactors). It is purely Kotlin/Swift and has no dependencies on Android/iOS frameworks. 3. **Presentation Layer**: Handles the UI and user interaction. Contains Views and ViewModels (or Presenters). This architecture makes the app highly testable (since business logic can be tested with pure unit tests) and maintainable, as changing the database or UI framework does not affect the core business logic.\n\n### Clean Architecture Layers\n\n```mermaid\ngraph TD\n    subgraph Presentation Layer\n        View --> ViewModel\n    end\n    subgraph Domain Layer\n        ViewModel --> UseCase[Use Case / Interactor]\n        UseCase --> Entity\n    end\n    subgraph Data Layer\n        UseCase --> Repository\n        Repository --> Network[Remote Data Source]\n        Repository --> DB[Local Data Source]\n    end\n```",
    "difficulty": "Hard",
    "tags": ["Architecture", "Clean Architecture"]
  },
  {
    "id": "mobile-dev-36",
    "question": "What is the difference between Skia and Impeller in Flutter?",
    "answer": "Flutter is unique because it doesn't use native platform OEM widgets; instead, it draws every pixel of its UI using its own rendering engine. For years, Flutter relied on **Skia**, an open-source 2D graphics library used by Google Chrome and Android. While Skia is powerful, it suffered from a major issue on iOS: **Shader Compilation Jank**. When a new animation is shown for the first time, Skia compiles the required shaders at runtime, causing a noticeable frame drop (jank). To solve this, the Flutter team developed **Impeller**, a new rendering engine designed specifically for Flutter. Impeller pre-compiles a small, fixed set of shaders during the app build time, eliminating runtime shader compilation jank. It also makes better use of modern graphics APIs like Metal on iOS and Vulkan on Android, providing more predictable performance and smoother animations. Impeller is now the default rendering engine on iOS and is being rolled out for Android.\n\n### Rendering Engine Comparison\n\n```mermaid\ngraph TD\n    subgraph Skia\n        Code1[Dart Code] -->|Runtime| ShaderCompile[Shader Compilation]\n        ShaderCompile -->|Causes Jank| Render1[Draw to Screen]\n    end\n    \n    subgraph Impeller\n        Code2[Dart Code] -->|Build Time| PreCompile[Pre-compiled Shaders]\n        PreCompile -->|Smooth| Render2[Draw to Screen]\n    end\n```",
    "difficulty": "Hard",
    "tags": ["Flutter", "Rendering", "Performance"]
  },
  {
    "id": "mobile-dev-37",
    "question": "Explain the transition from Bridge to JSI in React Native.",
    "answer": "React Native allows building mobile apps using JavaScript. Traditionally, communication between the JavaScript thread and the Native thread was handled by **The Bridge**. The bridge used asynchronous JSON messages to pass data back and forth. This meant that calling a native function required serializing the arguments to JSON, sending them over the bridge, deserializing them on the native side, and vice versa. This created a performance bottleneck, especially for high-frequency events like touch interactions, scrolling, or animations. To solve this, the React Native team introduced the **JSI (JavaScript Interface)** as part of the new architecture. JSI is a lightweight, general-purpose layer written in C++ that allows the JavaScript engine to hold a reference to C++ host objects and invoke methods on them directly. This eliminates the need for JSON serialization and the bridge, allowing for synchronous communication between JS and Native code, resulting in massive performance improvements and enabling complex animations that were previously impossible in React Native.\n\n### React Native Architecture\n\n```mermaid\ngraph LR\n    subgraph Old Architecture\n        JS1[JS Thread] -->|JSON Bridge| Native1[Native Thread]\n    end\n    \n    subgraph New Architecture\n        JS2[JS Thread] -->|Direct Call via JSI| Native2[Native Thread]\n    end\n```",
    "difficulty": "Hard",
    "tags": ["React Native", "Architecture", "JSI"]
  },
  {
    "id": "mobile-dev-38",
    "question": "What are iOS App Extensions and how do they work?",
    "answer": "iOS App Extensions allow an app to extend its functionality and content to other parts of the iOS system outside the main app container. Users can interact with extensions in the notification center, the share sheet, or as home screen widgets. Common types of extensions include: **Widget Extensions** (displaying glanceable info on the home screen), **Share Extensions** (sharing content from other apps to your app), and **Notification Service Extensions** (modifying remote notification content before display, e.g., to decrypt it or download an image). App extensions are not standalone apps; they must be delivered within a containing app. They run in a separate process with their own memory limits (often much lower than the main app, e.g., 30MB for widgets). Because they run in separate processes, they cannot access the main app's memory directly. Communication between the main app and the extension is handled using shared user defaults via an **App Group** or by reading/writing to a shared container on the disk.\n\n### App Extension Architecture\n\n```mermaid\ngraph TD\n    subgraph App Sandbox\n        App[Main App]\n    end\n    subgraph Extension Sandbox\n        Ext[App Extension]\n    end\n    App -->|Reads/Writes| Shared[Shared App Group Container]\n    Ext -->|Reads/Writes| Shared\n    OS[iOS System] -->|Launches| Ext\n```",
    "difficulty": "Medium",
    "tags": ["iOS", "App Extensions", "Widgets"]
  },
  {
    "id": "mobile-dev-39",
    "question": "What are Broadcast Receivers in Android and when do you use them?",
    "answer": "Broadcast Receivers are Android components that allow an app to register for system or application-wide broadcast events. When an event occurs, the system routes the broadcast to all apps that have registered to receive it. There are two types of broadcasts: **System Broadcasts** (sent by the Android system, like `ACTION_BATTERY_LOW`, `CONNECTIVITY_CHANGE`, or `BOOT_COMPLETED`) and **Custom Broadcasts** (sent by applications to communicate between components or different apps). A receiver can be registered in two ways: **Manifest-declared** (statically in the `AndroidManifest.xml`, which allows the app to be woken up by the system to handle the event even if it wasn't running) or **Context-registered** (dynamically in code, which only receives events while the component context is valid). To prevent security risks and battery drain, modern Android versions have strictly limited static broadcast registrations. For most use cases that previously used static broadcasts, Google now recommends using `WorkManager` with constraints.\n\n### Broadcast Receiver Flow\n\n```mermaid\ngraph TD\n    System[Android System] -->|Broadcast Event| Router[Package Manager / System]\n    Router -->|Triggers| Receiver[Broadcast Receiver]\n    Receiver -->|Starts| Work[WorkManager / Service]\n```",
    "difficulty": "Medium",
    "tags": ["Android", "Broadcast Receiver", "Components"]
  },
  {
    "id": "mobile-dev-40",
    "question": "What is Deferred Deep Linking?",
    "answer": "Standard deep linking works only if the app is already installed on the user's device. If the app is not installed, the link usually falls back to a website or the App Store page, and the specific content context (like a specific product the user was looking at) is lost. **Deferred Deep Linking** solves this problem by preserving the link context through the app installation process. When a user clicks a deferred deep link and does not have the app, they are directed to the App Store. After they download and open the app for the first time, the app retrieves the original link data that triggered the installation. This allows the app to navigate the user directly to the specific product or offer they clicked on originally, providing a seamless onboarding experience and significantly increasing conversion rates. Implementing deferred deep linking usually requires third-party attribution platforms like Branch.io or AppsFlyer, as they use device fingerprinting and secure match techniques to bridge the gap across the App Store installation.\n\n### Deferred Deep Linking Flow\n\n```mermaid\nsequenceDiagram\n    participant User as User\n    participant Store as App Store\n    participant App as Mobile App\n    participant Server as Attribution Server\n    \n    User->>Server: Click Link (App not installed)\n    Server->>Store: Redirect to App Store\n    User->>Store: Download & Open App\n    App->>Server: Request Original Link Data\n    Server-->>App: Return Product ID 123\n    App->>User: Show Product 123 Screen\n```",
    "difficulty": "Hard",
    "tags": ["Deep Linking", "Deferred Deep Linking", "Onboarding"]
  }
]

questions.extend(new_questions)

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print(f"Successfully appended questions 31-40. Total questions: {len(questions)}")
