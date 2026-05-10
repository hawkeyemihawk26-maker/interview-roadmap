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
    "id": "mobile-dev-41",
    "question": "How do Runtime Permissions work in Android and iOS?",
    "answer": "To protect user privacy, both Android (since 6.0 Marshmallow) and iOS require apps to request permissions at runtime rather than granting all permissions at install time. When an app needs access to a dangerous feature (like camera, location, or contacts), it must check if it already has the permission. If not, it requests the permission from the user, showing a system dialog. In iOS, you must also provide a usage description string in the `Info.plist` file (e.g., `NSCameraUsageDescription`), which is displayed in the dialog to explain *why* the app needs the permission. In Android, the request is handled using `ActivityCompat.requestPermissions`. If the user denies the permission, both platforms allow the app to show a custom rationale explaining the need before asking again. If the user permanently denies it, the app should guide the user to the system settings to enable it manually. Good practice is to request permissions only when needed (contextual request) rather than all at once on app startup.\n\n### Permission Request Flow\n\n```mermaid\ngraph TD\n    App[App Needs Feature] --> Check{Has Permission?}\n    Check -->|Yes| Use[Use Feature]\n    Check -->|No| Request[Show System Dialog]\n    Request --> User{User Choice}\n    User -->|Allow| Use\n    User -->|Deny| Rationale[Show Rationale / Disable Feature]\n```",
    "difficulty": "Medium",
    "tags": ["Security", "Permissions", "Android", "iOS"]
  },
  {
    "id": "mobile-dev-42",
    "question": "How do you handle Conflict Resolution in Offline-First Apps?",
    "answer": "Offline-first apps allow users to modify data without an internet connection and sync changes later. This introduces the problem of data conflicts when the same data is modified on different devices or on the server simultaneously. There are several strategies for conflict resolution: 1. **Last Write Wins (LWW)**: The most common and simplest approach. The update with the latest timestamp is kept, and the other is discarded. While simple, it can lead to data loss. 2. **Merge / Custom Logic**: The app attempts to merge the changes. For example, if user A edits the title and user B edits the description, both changes are kept. 3. **Deterministic algorithms (CRDTs)**: Conflict-free Replicated Data Types allow mathematical merging of data without conflicts, ideal for collaborative apps. 4. **Manual Resolution**: The app shows the conflict to the user and asks them to choose which version to keep. Implementing offline-first requires a robust local database (like Room or Realm) and a sync engine that can track modifications (using flags like `isDirty` or entity tags/versions) to know what needs to be uploaded when the connection returns.\n\n### Conflict Resolution\n\n```mermaid\ngraph TD\n    App[Local Edit] --> Sync[Sync with Server]\n    Sync --> Check{Version Conflict?}\n    Check -->|No| Save[Save Data]\n    Check -->|Yes| Resolve{Strategy}\n    Resolve -->|LWW| TakeLatest[Take Latest Timestamp]\n    Resolve -->|Manual| Prompt[Ask User]\n```",
    "difficulty": "Hard",
    "tags": ["Storage", "Offline-First", "Data Sync"]
  },
  {
    "id": "mobile-dev-43",
    "question": "What is the benefit of using Vector Graphics over Bitmap images in Mobile Apps?",
    "answer": "Mobile devices come in a wide variety of screen sizes and pixel densities (from ldpi to xxxhdpi in Android, and 1x, 2x, 3x in iOS). Using traditional bitmap images (like PNG or JPEG) requires creating multiple versions of every asset to ensure they look sharp on high-density screens and don't waste memory on low-density ones. This inflates the app's download size. **Vector Graphics** (like SVG, VectorDrawable in Android, or PDFs/SF Symbols in iOS) solve this by describing images using geometric shapes and paths rather than pixels. This means a single vector file can scale infinitely to any size or density without losing quality or becoming blurry. Using vector graphics significantly reduces the app's asset size and simplifies the development workflow, as designers only need to provide a single file. However, vector graphics are not suitable for complex images like photographs, as rendering complex paths requires more CPU processing than simply displaying a grid of pixels. For icons and simple illustrations, vectors are the best practice.\n\n### Scaling Comparison\n\n```mermaid\ngraph LR\n    subgraph Bitmap\n        Img1[Small PNG] -->|Scale Up| Img2[Blurry / Pixelated Image]\n    end\n    \n    subgraph Vector\n        Vec1[Small SVG] -->|Scale Up| Vec2[Sharp Image at any size]\n    end\n```",
    "difficulty": "Medium",
    "tags": ["UI", "Images", "Vector Graphics"]
  },
  {
    "id": "mobile-dev-44",
    "question": "What is Server-Driven UI in Mobile Apps and when is it used?",
    "answer": "Server-Driven UI is an architectural pattern where the backend server determines the layout, structure, and content of the mobile app's screen rather than hardcoding it in the app's source code. In a traditional app, the server sends raw data (JSON), and the app decides how to render it. In Server-Driven UI, the server sends a response that describes the UI components to render (e.g., `type: 'banner', title: 'Sale', imageUrl: '...'`). The app acts as a renderer that understands these component types. This approach is highly powerful because it allows companies to change the app's layout, run A/B tests, or launch new campaigns instantly without waiting for an app store release and review process. It is used by large companies like Airbnb, Spotify, and Lyft for dynamic screens like homepages or checkout flows. However, it requires a complex infrastructure to ensure that the app handles unknown component types gracefully and that network latency does not cause a poor user experience.\n\n### Server-Driven UI Flow\n\n```mermaid\ngraph TD\n    App[Mobile App] -->|Request Screen| Server[Backend Server]\n    Server -->|Returns UI Schema JSON| App\n    App -->|Parses Schema| Renderer[UI Renderer Engine]\n    Renderer -->|Displays| Screen[Dynamic UI Screen]\n```",
    "difficulty": "Hard",
    "tags": ["Architecture", "Server-Driven UI"]
  },
  {
    "id": "mobile-dev-45",
    "question": "How do you protect Mobile Apps against Reverse Engineering?",
    "answer": "While it is impossible to make a mobile app 100% secure against a determined attacker with physical access to the device, several techniques can significantly increase the difficulty of reverse engineering. Beyond code obfuscation (using R8 or ProGuard), developers should implement: 1. **Root/Jailbreak Detection**: Checking if the device has been rooted (Android) or jailbroken (iOS). Rooted devices allow attackers to bypass system security controls and access private app data. Apps can refuse to run or disable sensitive features on such devices. 2. **Emulator/Debugger Detection**: Detecting if the app is running in an emulator or if a debugger is attached, which are common environments for analyzing app behavior. 3. **SafetyNet / Play Integrity (Android) and DeviceCheck (iOS)**: Using official platform APIs to verify the integrity of the device and the app binary against tampering. 4. **Certificate Pinning**: To prevent traffic interception. Combining these layers provides a defense-in-depth strategy that deters casual attackers and makes advanced attacks much more time-consuming.\n\n### Security Layers\n\n```mermaid\ngraph TD\n    App[Mobile App] --> Layer1[Obfuscation]\n    Layer1 --> Layer2[Root/Jailbreak Check]\n    Layer2 --> Layer3[Integrity APIs]\n    Layer3 --> Layer4[SSL Pinning]\n    Layer4 --> Secure[Access Backend]\n```",
    "difficulty": "Hard",
    "tags": ["Security", "Reverse Engineering", "Anti-Tampering"]
  },
  {
    "id": "mobile-dev-46",
    "question": "Difference between Static and Dynamic Libraries in iOS?",
    "answer": "When developing iOS applications and using third-party code or modularizing your own code, you choose between static and dynamic libraries. A **Static Library** (`.a` file or static framework) is copied directly into the app executable at compile time by the linker. This means the app binary includes all the library's code. This results in faster app launch times because the dynamic linker doesn't need to find and load the library at startup. However, if multiple targets (like an app and an extension) use the same static library, the code is duplicated in both, increasing the total app size. A **Dynamic Library** (`.dylib` or dynamic framework) is not copied into the executable; instead, it is loaded into memory at runtime when needed. This allows multiple targets to share a single copy of the library, reducing disk space. However, loading many dynamic libraries at startup can slow down the app's cold launch time. Since iOS 8, Apple allows third-party dynamic frameworks, and they are required if your project includes Swift code or app extensions.\n\n### Linking Comparison\n\n```mermaid\ngraph TD\n    subgraph Static Linking\n        Code1[App Code] + Lib1[Static Lib] --> Exec1[Fat App Binary]\n    end\n    \n    subgraph Dynamic Linking\n        Code2[App Code] --> Exec2[App Binary]\n        Exec2 -->|Loads at Runtime| Lib2[Dynamic Lib file]\n    end\n```",
    "difficulty": "Hard",
    "tags": ["iOS", "Architecture", "Frameworks"]
  },
  {
    "id": "mobile-dev-47",
    "question": "Compare Hybrid Apps (Cordova/Ionic) with Native and Cross-Platform.",
    "answer": "Mobile development approaches can be categorized into three main types based on how they render UI and execute code. **Native Apps** use platform languages (Swift/Kotlin) and UI components, offering maximum performance and full hardware access but requiring dual codebases. **Cross-Platform Apps** (Flutter, React Native) share a single codebase (Dart/JS) and either compile to native components or use a high-performance custom rendering engine, offering near-native performance. **Hybrid Apps** (using frameworks like Apache Cordova or Ionic) run a web application (HTML, CSS, JavaScript) inside a native container called a **WebView** (essentially an embedded browser). Hybrid apps are the easiest to develop for web developers and offer the highest code reuse (you can use your existing website code). However, because they run inside a browser, they have the poorest performance, suffer from clunky UI interactions that don't feel native, and have limited or delayed access to device hardware via plugins. Hybrid approaches are declining in favor of Cross-Platform frameworks like Flutter.\n\n### Tech Stack Comparison\n\n```mermaid\ngraph TD\n    Native[Native] -->|Renders| OEM[Native OEM Widgets]\n    Cross[Cross-Platform] -->|Renders| OEM2[Native Widgets / Canvas]\n    Hybrid[Hybrid] -->|Renders| WV[Browser WebView]\n```",
    "difficulty": "Medium",
    "tags": ["Architecture", "Hybrid", "Webview"]
  },
  {
    "id": "mobile-dev-48",
    "question": "What is Grand Central Dispatch (GCD) in iOS?",
    "answer": "Grand Central Dispatch (GCD) is a low-level C-based API provided by Apple to manage concurrent operations in iOS applications. It abstracts away the complexity of manual thread management by using **Dispatch Queues**. Instead of creating and managing threads directly (which is resource-intensive), developers submit tasks (blocks of code) to dispatch queues, and GCD handles the thread pool execution automatically. There are two types of queues: 1. **Main Queue**: Runs on the main thread and is used exclusively for UI updates. Blocking this queue freezes the app UI. 2. **Global Queues**: Concurrent queues shared by the system, categorized by Quality of Service (QoS) classes like `userInteractive`, `userInitiated`, `utility`, and `background`, depending on the priority of the task. Tasks can be submitted **Synchronously** (blocking the current thread until the task completes) or **Asynchronously** (returning immediately while the task runs in the background). While modern Swift uses `async/await`, GCD remains the underlying engine for concurrency in iOS.\n\n### GCD Queue Execution\n\n```mermaid\ngraph TD\n    MainThread[Main Thread - UI] -->|Dispatch Async| BgQueue[Background Queue]\n    BgQueue --> Task1[Heavy Operation]\n    Task1 -->|Dispatch Async back to Main| UpdateUI[Update UI]\n    UpdateUI --> MainThread\n```",
    "difficulty": "Hard",
    "tags": ["iOS", "Concurrency", "GCD"]
  },
  {
    "id": "mobile-dev-49",
    "question": "What are Content Providers in Android?",
    "answer": "Content Providers are one of the four fundamental component types in Android applications. They manage access to a central repository of data. A Content Provider presents data to external applications as one or more tables, similar to a database, and allows other apps to query or modify the data if they have the proper permissions. This is the standard mechanism in Android for sharing data between different applications securely. For example, the system Contacts app uses a Content Provider so that other apps (like WhatsApp or email clients) can read the user's contacts. Content Providers abstract the underlying storage mechanism, which could be a SQLite database, a file, or network storage, and expose data via a standard URI (Uniform Resource Identifier) interface. Apps access Content Providers using a `ContentResolver` object. For security, access can be restricted using custom permissions defined in the manifest.\n\n### Content Provider sharing\n\n```mermaid\ngraph LR\n    AppA[App A] -->|ContentResolver| CP[Content Provider]\n    CP --> DB[(SQLite Database)]\n    AppB[App B] -->|ContentResolver| CP\n```",
    "difficulty": "Hard",
    "tags": ["Android", "Content Provider", "Data Sharing"]
  },
  {
    "id": "mobile-dev-50",
    "question": "Explain App Analytics: Funnels and Cohorts.",
    "answer": "To measure and improve app performance and user retention, product managers and developers use advanced analytics concepts like Funnels and Cohorts. A **Funnel** analysis tracks a series of sequential steps a user takes towards a specific goal in the app. For example, an e-commerce funnel might be: `App Open -> Product View -> Add to Cart -> Checkout -> Purchase`. By analyzing the funnel, developers can see where the biggest drop-off occurs (e.g., if 80% of users leave at the checkout screen, there is likely a friction point or bug there) and optimize that specific screen. A **Cohort** is a group of users who share a common characteristic or experience within a defined time-span. For example, a cohort could be \"users who installed the app during the Christmas promotion.\" Cohort analysis allows tracking retention over time (e.g., how many users from the Christmas cohort are still active after 30 days compared to the Black Friday cohort). This helps measure the long-term value of marketing campaigns and feature updates.\n\n### Funnel Drop-off\n\n```mermaid\ngraph LR\n    Step1[100% Users Open App] -->|Drop 40%| Step2[60% View Product]\n    Step2 -->|Drop 30%| Step3[30% Add to Cart]\n    Step3 -->|Drop 20%| Step4[10% Complete Purchase]\n    \n    style Step4 fill:#4ade80,color:#fff\n```",
    "difficulty": "Medium",
    "tags": ["Analytics", "Funnels", "Cohorts"]
  }
]

questions.extend(new_questions)

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print(f"Successfully appended questions 41-50. Total questions: {len(questions)}")
