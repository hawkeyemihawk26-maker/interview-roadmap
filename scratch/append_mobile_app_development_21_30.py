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
    "id": "mobile-dev-21",
    "question": "What is client-side Rate Limiting and why is it used in Mobile Apps?",
    "answer": "While rate limiting is typically handled by the backend server to protect against DDoS attacks and abuse, client-side rate limiting (or throttling) is used in mobile apps to improve user experience and save network bandwidth and battery. It involves restricting the number of times an app can make a specific network request or trigger a heavy operation within a given timeframe. For example, if a user types in a search bar, the app should not send a request for every single keystroke. Instead, it should use **Debouncing** (waiting for the user to stop typing for a few milliseconds before sending the request) or **Throttling** (sending requests at a maximum fixed rate, e.g., once every 500ms). This prevents flooding the server with unnecessary requests, reduces data usage, and keeps the UI smooth by avoiding excessive rendering of search results. Implementing this usually involves using reactive operators in Rx or coroutine operators like `debounce` in Kotlin Flows or Combine.\n\n### Debounce vs Throttle\n\n```mermaid\ngraph TD\n    subgraph Debounce\n        Event1[Type A] --> Wait1[Wait 300ms]\n        Event2[Type B] --> Wait1\n        Wait1 -->|No more events| Action1[Send Request]\n    end\n    \n    subgraph Throttle\n        Event3[Type A] --> Action2[Send Request]\n        Event4[Type B] --> Ignore[Ignore until interval ends]\n    end\n```",
    "difficulty": "Medium",
    "tags": ["Networking", "Performance", "Throttling"]
  },
  {
    "id": "mobile-dev-22",
    "question": "How does GraphQL benefit Mobile App Development compared to REST?",
    "answer": "GraphQL is a query language for APIs that allows clients to request exactly the data they need and nothing more. In mobile development, where network bandwidth and latency are critical constraints, GraphQL offers significant advantages over traditional REST APIs. In a REST API, endpoints are fixed, and the server returns a predefined JSON structure. This often leads to **Over-fetching** (receiving data the app doesn't need, wasting bandwidth) or **Under-fetching** (not receiving enough data, requiring the app to make multiple sequential network calls to different endpoints to populate a single screen). GraphQL solves both problems by allowing the mobile app to specify the exact fields it requires in a single query. This reduces payload size and the number of network roundtrips, significantly improving app performance on slow cellular networks. Libraries like Apollo Client (available for both iOS and Android) handle caching and state management efficiently, making GraphQL a powerful choice for data-heavy mobile applications.\n\n### REST vs GraphQL Request\n\n```mermaid\ngraph TD\n    subgraph REST\n        App1[Mobile App] -->|GET /users/1| Server1[Server]\n        Server1 -->|Returns full user object| App1\n    end\n    \n    subgraph GraphQL\n        App2[Mobile App] -->|Query: { user { name } }| Server2[Server]\n        Server2 -->|Returns only name| App2\n    end\n```",
    "difficulty": "Medium",
    "tags": ["Networking", "GraphQL", "REST"]
  },
  {
    "id": "mobile-dev-23",
    "question": "Explain Real-time Data handling in Mobile Apps using WebSockets.",
    "answer": "For applications that require real-time data updates, such as chat apps, live sports tickers, or collaborative tools, standard HTTP request-response polling is inefficient. Polling wastes battery and bandwidth by making requests even when there is no new data. Instead, mobile apps use **WebSockets**. A WebSocket provides a full-duplex, bidirectional communication channel over a single, long-lived TCP connection. Once the connection is established, either the client or the server can send data at any time without the overhead of establishing a new connection for each message. This allows for near-instantaneous updates. However, handling WebSockets in mobile apps requires careful management: the app must handle connection drops gracefully when the user moves between Wi-Fi and cellular networks, implement automatic reconnection strategies with exponential backoff, and properly close the connection when the app goes to the background to avoid draining the device battery. Often, libraries like Socket.IO or cloud services like Firebase Realtime Database abstract these complexities for developers.\n\n### WebSocket Connection Flow\n\n```mermaid\nsequenceDiagram\n    participant App as Mobile App\n    participant Server as Server\n    \n    App->>Server: HTTP Upgrade Request (Handshake)\n    Server-->>App: 101 Switching Protocols\n    Note over App, Server: Bidirectional WebSocket Connection Open\n    App->>Server: Send Message\n    Server->>App: Push Event Data\n    Server->>App: Push Event Data\n    App->>Server: Close Connection\n```",
    "difficulty": "Hard",
    "tags": ["Networking", "WebSockets", "Real-time"]
  },
  {
    "id": "mobile-dev-24",
    "question": "Keychain (iOS) vs Keystore (Android) for Secure Storage.",
    "answer": "Storing sensitive data like user passwords, access tokens, or biometric keys in plain text (like in SharedPreferences or UserDefaults) is a major security risk because anyone with root access to the device can read it. To solve this, both platforms provide secure, hardware-backed storage systems. In iOS, this is the **Keychain**. Keychain provides a secure encrypted database for storing small chunks of sensitive data. It persists across app uninstalls and can be shared between apps from the same developer. In Android, the system is known as the **Android Keystore system**. Keystore does not store the data itself; instead, it generates and stores cryptographic keys. These keys are used to encrypt data before saving it to local storage. Both systems can be backed by hardware security modules (like Apple's Secure Enclave or Android's Trusted Execution Environment), making it extremely difficult for attackers to extract the keys even if the main OS is compromised. They also integrate with biometric authentication (FaceID/TouchID and Fingerprint) to require user authentication before accessing the stored secrets.\n\n### Secure Storage Architecture\n\n```mermaid\ngraph TD\n    subgraph App Layer\n        App[Mobile App] -->|Request Secret| API[Storage API]\n    end\n    \n    subgraph Secure Hardware\n        API -->|Access Key| SE[Secure Enclave / TEE]\n        SE -->|Return Decrypted Data| API\n    end\n    \n    style SE fill:#ef4444,color:#fff\n```",
    "difficulty": "Hard",
    "tags": ["Security", "Keychain", "Keystore"]
  },
  {
    "id": "mobile-dev-25",
    "question": "What is Code Obfuscation and why do we use ProGuard/R8?",
    "answer": "Mobile applications are distributed as compiled binaries (APKs or IPAs), but they can be easily decompiled back into readable source code using reverse engineering tools. This exposes the app's business logic, API keys, and security mechanisms to attackers. To prevent this, developers use **Code Obfuscation**. Obfuscation modifies the source code to make it extremely difficult for humans to understand while preserving its functionality for the machine. In Android, this is handled by **ProGuard** or its modern replacement, **R8** (which is enabled by default in Android Studio). R8 performs three main tasks: 1. **Obfuscation**: Renames classes, fields, and methods with short, meaningless names (e.g., `UserService` becomes `a`). 2. **Shrinking**: Removes unused code and resources, reducing the app size. 3. **Optimization**: Optimizes the bytecode for better performance. While iOS apps are compiled to machine code and are harder to reverse engineer than Android's bytecode, similar tools can still be used to obfuscate strings and class names. Obfuscation does not make the app 100% secure, but it significantly raises the bar for attackers trying to reverse engineer the app.\n\n### Obfuscation Result\n\n```mermaid\ngraph LR\n    subgraph Original Code\n        A[class UserAccount] --> B[fun authenticateUser]\n    end\n    \n    subgraph Obfuscated Code\n        C[class a] --> D[fun b]\n    end\n    \n    A -->|Obfuscator| C\n```",
    "difficulty": "Medium",
    "tags": ["Security", "Obfuscation", "ProGuard", "R8"]
  },
  {
    "id": "mobile-dev-26",
    "question": "Explain CI/CD for Mobile Apps and tools like Fastlane.",
    "answer": "Continuous Integration and Continuous Deployment (CI/CD) for mobile apps automate the process of building, testing, and distributing apps. Unlike web development, mobile CI/CD faces unique challenges: builds require specific operating systems (macOS is required for iOS builds), code signing with certificates and provisioning profiles is complex, and app distribution involves waiting for review from Apple and Google. A typical mobile CI/CD pipeline triggers on a git push, runs unit tests, builds the app binary, signs it, and uploads it to testing platforms like TestFlight or Firebase App Distribution, or directly to the stores. **Fastlane** is an open-source tool that has become the industry standard for automating these tasks. It allows developers to define \"lanes\" in a Ruby-based configuration file to automate tasks like generating screenshots, handling code signing (Fastlane Match), building the app, and uploading it to the store with a single command. Fastlane can be integrated with CI servers like GitHub Actions, Jenkins, or Bitrise to provide fully automated deployment pipelines.\n\n### CI/CD Pipeline Flow\n\n```mermaid\ngraph TD\n    Git[Git Push] --> CI[CI Server]\n    CI --> Test[Run Tests]\n    Test -->|Pass| Build[Build & Sign App]\n    Build --> Dist[Distribute to Beta / Store]\n    \n    style Build fill:#f59e0b,color:#fff\n```",
    "difficulty": "Medium",
    "tags": ["DevOps", "CI/CD", "Fastlane"]
  },
  {
    "id": "mobile-dev-27",
    "question": "What are Feature Flags and Remote Config in Mobile Apps?",
    "answer": "Feature Flags (or feature toggles) are a technique that allows developers to enable or disable features in an application at runtime without deploying new code. In mobile development, where app updates must go through store review processes that can take hours or days, feature flags are incredibly valuable. They are often managed using a **Remote Config** service (like Firebase Remote Config). The app fetches configuration parameters from the server on startup or periodically and uses them to control its behavior. This enables several powerful workflows: 1. **Phased Rollouts**: You can enable a new feature for only 5% of users to monitor for crashes before rolling it out to everyone. 2. **A/B Testing**: You can show different UI variations to different user groups to see which one performs better. 3. **Kill Switch**: If a new feature introduced a critical bug, you can disable it instantly from the server without waiting for an emergency app store update. Developers must ensure that the app has sensible default values in case network issues prevent fetching the remote configuration.\n\n### Remote Config Workflow\n\n```mermaid\ngraph TD\n    Server[Remote Config Server] -->|Fetch Config| App[Mobile App]\n    App -->|Check Flag| Decision{Feature X Enabled?}\n    Decision -->|Yes| Show[Show New Feature]\n    Decision -->|No| Hide[Hide / Show Old Feature]\n```",
    "difficulty": "Medium",
    "tags": ["Architecture", "Feature Flags", "Remote Config"]
  },
  {
    "id": "mobile-dev-28",
    "question": "How do Analytics and Crash Reporting work in Mobile Apps?",
    "answer": "To understand how users interact with an app and to maintain its quality, developers integrate analytics and crash reporting tools. **Analytics** involves tracking user events (like button clicks, screen views, and purchases) to understand user behavior and improve the product. Services like Firebase Analytics or Mixpanel are commonly used. **Crash Reporting** tools, such as Firebase Crashlytics or Sentry, automatically capture uncaught exceptions and crashes that occur on users' devices. When a crash occurs, the library captures the stack trace, device model, OS version, and custom logs leading up to the crash, and uploads this data to the server when network is available. Because code obfuscation (like R8 or ProGuard in Android and dSYM files in iOS) makes stack traces unreadable (showing line numbers in file `a.b`), developers must upload mapping files to the crash reporting service to **De-obfuscate** the stack traces back into readable source code lines. This allows developers to quickly identify and fix critical bugs affecting users in production.\n\n### Crash Reporting Flow\n\n```mermaid\ngraph TD\n    App[App Crashes] --> Capture[Capture Stack Trace]\n    Capture --> Cache[Save to Disk]\n    Cache -->|On Next Start| Upload[Upload to Server]\n    Upload --> Dashboard[View on Dashboard with Line Numbers]\n```",
    "difficulty": "Medium",
    "tags": ["Analytics", "Crashlytics", "Debugging"]
  },
  {
    "id": "mobile-dev-29",
    "question": "Explain In-App Purchases (IAP) architecture.",
    "answer": "In-App Purchases (IAP) allow apps to sell digital goods and content directly within the application. Both Apple and Google provide their own payment systems and require apps to use them for digital goods (taking a commission, typically 15-30%). There are generally four types of IAPs: **Consumables** (used once and can be bought again, like game coins), **Non-Consumables** (bought once and do not expire, like unlocking a premium feature), **Auto-Renewing Subscriptions** (recurs billing users, like Netflix), and **Non-Renewing Subscriptions** (limited time access). A secure IAP architecture involves three parties: the App, the Store (Apple/Google), and the App's Backend Server. When a user buys something, the store provides a secure **Receipt** or token to the app. To prevent fraud (like users faking receipts), the app should send this receipt to its backend server. The server then validates the receipt directly with Apple or Google's validation servers before granting the digital goods to the user. This server-to-server validation is critical for securing revenue.\n\n### IAP Validation Flow\n\n```mermaid\nsequenceDiagram\n    participant App as Mobile App\n    participant Store as Apple / Google Store\n    participant Server as Backend Server\n    \n    App->>Store: Initiate Purchase\n    Store-->>App: Return Receipt\n    App->>Server: Send Receipt for Validation\n    Server->>Store: Validate Receipt\n    Store-->>Server: Receipt Valid\n    Server-->>App: Grant Digital Content\n```",
    "difficulty": "Hard",
    "tags": ["Monetization", "IAP", "Security"]
  },
  {
    "id": "mobile-dev-30",
    "question": "What is Dynamic Delivery and Feature Modules in Android?",
    "answer": "Dynamic Delivery is a feature of the Android App Bundle that allows Google Play to deliver certain parts of the app dynamically to users based on demand or device configuration. Instead of including all features in the base APK that every user downloads, developers can split the app into a **Base Module** and one or more **Feature Modules** (Dynamic Features). This allows for several delivery options: 1. **On-Demand Delivery**: The feature is not included in the initial download. The app requests Google Play to download and install the module only when the user tries to use that specific feature (e.g., a heavy photo editor inside a social media app). 2. **Conditional Delivery**: Features are delivered only to devices that meet specific conditions, such as specific hardware features (e.g., AR support) or users in specific countries. 3. **Instant App**: The module can be run instantly without full installation. This significantly reduces the initial app size, improving conversion rates for downloads, and allows large apps to stay modular and organized.\n\n### Dynamic Feature Architecture\n\n```mermaid\ngraph TD\n    subgraph App Bundle\n        Base[Base Module]\n        Feature1[Dynamic Feature A]\n        Feature2[Dynamic Feature B]\n    end\n    \n    User[User] -->|Initial Download| Base\n    Base -->|Requests on demand| Feature1\n    Feature1 -->|Downloaded from Play Store| User\n```",
    "difficulty": "Hard",
    "tags": ["Optimization", "Android", "Architecture"]
  }
]

questions.extend(new_questions)

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print(f"Successfully appended questions 21-30. Total questions: {len(questions)}")
