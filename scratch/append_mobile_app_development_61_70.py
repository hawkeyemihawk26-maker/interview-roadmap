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
    "id": "mobile-dev-61",
    "question": "What is App Store Optimization (ASO)?",
    "answer": "App Store Optimization (ASO) is the process of improving the visibility and conversion rate of a mobile app within the app stores (Apple App Store and Google Play Store). Similar to SEO for websites, ASO aims to drive more organic downloads. Key components of ASO include: 1. **App Title and Subtitle**: Including relevant keywords that users search for. 2. **Description**: Explaining the app's features and benefits clearly, using keywords naturally (especially important for Google Play). 3. **Keywords Field (iOS)**: A hidden field where developers list search terms. 4. **App Icon**: A visually appealing and memorable icon increases click-through rates. 5. **Screenshots and Video Trailers**: High-quality visuals that showcase the app's UI and main features. 6. **Ratings and Reviews**: Higher ratings and positive reviews improve store ranking and user trust. ASO is an ongoing process that requires monitoring keyword rankings and A/B testing store assets.\n\n### ASO Components\n\n```mermaid\ngraph TD\n    ASO[App Store Optimization] --> Keywords[Keywords & Metadata]\n    ASO --> Visuals[Icon & Screenshots]\n    ASO --> Social[Ratings & Reviews]\n    ASO --> Conversion[Download Conversion]\n```",
    "difficulty": "Medium",
    "tags": ["Marketing", "ASO", "App Store"]
  },
  {
    "id": "mobile-dev-62",
    "question": "How do you handle App Localization and Internationalization?",
    "answer": "Localization (l10n) and Internationalization (i18n) are the processes of adapting an app to support multiple languages and cultures. **Internationalization** is the engineering work to make the app capable of being localized (e.g., removing hardcoded strings and using resource keys instead). **Localization** is the actual process of translating the strings and adapting content for a specific region. In iOS, this involves using `NSLocalizedString` and `.strings` files. In Android, you use `strings.xml` files in resource folders with language qualifiers (e.g., `values-es/` for Spanish). Beyond text translation, full localization requires: 1. **Date and Time Formatting**: Using system formatters to respect user locale (e.g., DD/MM/YYYY vs MM/DD/YYYY). 2. **Currency and Numbers**: Formatting currency symbols and decimal separators correctly. 3. **RTL Support**: Designing layouts to support Right-to-Left languages like Arabic and Hebrew, ensuring the UI flips correctly.\n\n### Localization Resource Structure\n\n```mermaid\ngraph TD\n    subgraph Android Resources\n        Default[values/strings.xml - English]\n        Spanish[values-es/strings.xml - Spanish]\n        Arabic[values-ar/strings.xml - Arabic]\n    end\n    \n    App[App Code] -->|Requests 'app_name'| OS[Android OS]\n    OS -->|Checks Locale| Spanish\n```",
    "difficulty": "Medium",
    "tags": ["UI", "Localization", "i18n"]
  },
  {
    "id": "mobile-dev-63",
    "question": "Explain Accessibility in Mobile Apps (VoiceOver and TalkBack).",
    "answer": "Accessibility ensures that people with disabilities (visual, auditory, physical, or cognitive) can use your mobile app. Both platforms provide built-in screen readers: **VoiceOver** on iOS and **TalkBack** on Android. These tools read aloud the elements on the screen to visually impaired users. To make an app accessible, developers must: 1. **Provide Content Descriptions**: Adding labels to images and buttons that don't have text (e.g., setting `contentDescription` in Android or `accessibilityLabel` in iOS for a trash icon button). 2. **Ensure High Contrast**: Text should be readable against its background. 3. **Support Dynamic Type**: UI should scale gracefully when the user increases the system font size. 4. **Maintain Focus Order**: The screen reader should navigate through elements in a logical reading order. Making an app accessible not only helps disabled users but often improves the code quality and overall user experience for everyone.\n\n### Accessibility Tree\n\n```mermaid\ngraph TD\n    subgraph UI Layout\n        Btn[Image Button]\n        Txt[Title Label]\n    end\n    \n    subgraph Accessibility Tree\n        A_Btn[Label: 'Delete Item', Role: Button]\n        A_Txt[Label: 'Shopping List', Role: Header]\n    end\n    \n    Btn -->|Mapped to| A_Btn\n    Txt -->|Mapped to| A_Txt\n```",
    "difficulty": "Medium",
    "tags": ["UI", "Accessibility", "VoiceOver", "TalkBack"]
  },
  {
    "id": "mobile-dev-64",
    "question": "How do you detect and fix Memory Leaks in Mobile Apps?",
    "answer": "A memory leak occurs when an app allocates memory for an object but fails to release it when the object is no longer needed. Over time, leaks accumulate, reducing available memory and eventually causing the app to crash with an **OutOfMemoryError (OOM)**. Common causes include keeping static references to Activities/Views or not canceling background tasks when a screen is destroyed. To detect leaks: 1. **Android**: Use **LeakCanary**, a powerful library that automatically detects memory leaks in debug builds and shows a trace of the leaking objects. Android Studio's Profiler can also be used. 2. **iOS**: Use **Xcode Instruments** (specifically the Leaks and Allocations instruments) and the **Memory Graph Debugger** to visualize object references and find retain cycles. To fix leaks, ensure that you use weak references (`weak` in Swift, `WeakReference` in Java/Kotlin) for delegates and listeners, cancel Rx subscriptions or Coroutine jobs in `onStop` or `onDestroy`, and avoid passing Activity contexts to singleton objects.\n\n### Memory Leak Concept\n\n```mermaid\ngraph TD\n    GC[Garbage Collector] -->|Cannot free| Obj[Leaked Object]\n    Obj -->|Holds reference to| Act[Destroyed Activity]\n    Static[Static Variable] -->|References| Obj\n    \n    style Static fill:#ef4444,color:#fff\n```",
    "difficulty": "Hard",
    "tags": ["Performance", "Memory Leaks", "Debugging"]
  },
  {
    "id": "mobile-dev-65",
    "question": "Explain SSL Certificate Pinning in detail.",
    "answer": "SSL Certificate Pinning is a security technique used to prevent Man-in-the-Middle (MITM) attacks. By default, a mobile app trusts any server certificate signed by a trusted Certificate Authority (CA) in the device's trust store. However, if an attacker installs a malicious root certificate on the user's device (or compromises a CA), they can intercept and decrypt the app's network traffic. **Certificate Pinning** hardcodes the expected server certificate or its public key hash directly inside the app. When the app makes a network request, it verifies that the certificate provided by the server matches the pinned certificate. If it doesn't match, the connection is aborted. While highly secure, it has a major drawback: if the server certificate expires and is renewed, the app must be updated with the new pin. If users don't update the app, it will stop working. To mitigate this, developers often pin the public key of the intermediate CA or include backup pins in the app.\n\n### SSL Pinning Flow\n\n```mermaid\ngraph TD\n    App[Mobile App] -->|Connects| Server[Server]\n    Server -->|Sends Certificate X| App\n    App -->|Checks| Verify{Certificate X == Pinned Certificate?}\n    Verify -->|Yes| Secure[Allow Connection]\n    Verify -->|No| Fail[Abort Connection]\n    \n    style Verify fill:#f59e0b,color:#fff\n```",
    "difficulty": "Hard",
    "tags": ["Security", "Networking", "SSL Pinning"]
  },
  {
    "id": "mobile-dev-66",
    "question": "iOS Combine Framework vs RxSwift.",
    "answer": "Both Combine and RxSwift are frameworks for reactive programming in iOS, allowing developers to handle asynchronous events and data streams using declarative operators. **RxSwift** is a mature, open-source framework part of the ReactiveX ecosystem (similar to RxJava). It has been the industry standard for years, works on older iOS versions, and has a vast community and ecosystem of extensions. **Combine** is Apple's native reactive framework introduced in iOS 13. It is built directly into the OS, offering better performance and integration with system APIs, and is the foundation for state management in SwiftUI. Combine uses terms like `Publisher` and `Subscriber`, while RxSwift uses `Observable` and `Observer`. For new projects targeting iOS 13+, Combine is generally preferred as it removes the need for a third-party dependency. However, RxSwift is still widely used in legacy codebases and projects that require its advanced operators or support for older iOS versions.\n\n### Concept Mapping\n\n```mermaid\ngraph LR\n    subgraph RxSwift\n        Obs[Observable] --> Op1[map / filter] --> Obser[Observer]\n    end\n    \n    subgraph Combine\n        Pub[Publisher] --> Op2[map / filter] --> Sub[Subscriber]\n    end\n    \n    Obs -.-> Pub\n    Obser -.-> Sub\n```",
    "difficulty": "Hard",
    "tags": ["iOS", "Reactive", "Combine", "RxSwift"]
  },
  {
    "id": "mobile-dev-67",
    "question": "What is Dagger Hilt and why is it used in Android?",
    "answer": "Dependency Injection (DI) is a technique where an object receives other objects that it depends on, rather than creating them itself. This makes code more modular, maintainable, and testable. **Dagger** has long been the standard DI library for Android, known for its compile-time validation and high performance. However, Dagger has a steep learning curve and requires a lot of boilerplate code to set up in Android. To solve this, Google created **Hilt**, a library built on top of Dagger specifically for Android. Hilt simplifies Dagger by providing a standard way to incorporate Dagger DI into an Android application. It automatically generates the boilerplate components that Dagger requires and provides predefined scopes and annotations for Android classes like `@AndroidEntryPoint` for Activities/Fragments and `@HiltViewModel` for ViewModels. This allows developers to get all the benefits of Dagger's performance and safety with a much simpler setup.\n\n### Hilt Dependency Graph\n\n```mermaid\ngraph TD\n    subgraph Hilt Module\n        Provide[Provide NetworkService]\n    end\n    \n    subgraph Android Component\n        View[Activity] -->|Injects| VM[ViewModel]\n        VM -->|Injects| Repo[Repository]\n        Repo -->|Injects| Net[NetworkService]\n    end\n    \n    Provide --> Net\n```",
    "difficulty": "Hard",
    "tags": ["Android", "DI", "Dagger", "Hilt"]
  },
  {
    "id": "mobile-dev-68",
    "question": "How do you handle App Distribution for Beta Testing?",
    "answer": "Before releasing an app to the general public, it is crucial to distribute it to a limited group of testers (beta testing) to find bugs and gather feedback. Both platforms provide official tools for this. On iOS, you use **TestFlight**. TestFlight allows you to invite up to 10,000 external testers using just their email address or a public link. Testers install the TestFlight app on their device to download your beta builds. Builds remain active for 90 days. On Android, the Google Play Console provides several testing tracks: **Internal Testing** (for quick distribution to up to 100 internal team members), **Closed Testing** (for larger groups of specific testers), and **Open Testing** (anyone on Google Play can join the beta). Alternatively, cross-platform services like **Firebase App Distribution** or Microsoft App Center can be used to distribute both iOS and Android builds to testers outside the official store tracks, which is often faster as it bypasses the initial store review processes.\n\n### Distribution Channels\n\n```mermaid\ngraph TD\n    Build[App Build] --> Firebase[Firebase App Distribution]\n    Build --> TF[Apple TestFlight]\n    Build --> Play[Google Play Console Beta]\n    \n    Firebase --> Testers[QA / Testers]\n    TF --> Testers\n    Play --> Testers\n```",
    "difficulty": "Medium",
    "tags": ["DevOps", "Distribution", "Beta Testing"]
  },
  {
    "id": "mobile-dev-69",
    "question": "Explain the MVI (Model-View-Intent) architecture.",
    "answer": "MVI (Model-View-Intent) is a modern architectural pattern for mobile apps, especially popular in reactive environments with Jetpack Compose or SwiftUI. It is based on the idea of **Unidirectional Data Flow (UDF)**. 1. **Intent**: Represents the user's intention to perform an action (e.g., `ClickSearchButton`, `LoadData`). It is sent from the View to the ViewModel. 2. **Model (State)**: Represents the state of the screen at a given time (e.g., `Loading`, `Content(list)`, `Error`). The ViewModel processes the Intent, updates the State, and exposes it as a single stream. 3. **View**: Renders the State. It is a passive component that observes the State stream and updates the UI accordingly. MVI makes state management highly predictable and easy to debug because the state is immutable and comes from a single source of truth. It also makes testing easy, as you can verify that a specific Intent produces the expected State.\n\n### MVI Flow\n\n```mermaid\ngraph LR\n    View[View] -->|Sends Intent| VM[ViewModel]\n    VM -->|Updates| State[State / Model]\n    State -->|Renders| View\n    \n    style View fill:#3b82f6,color:#fff\n    style VM fill:#f59e0b,color:#fff\n```",
    "difficulty": "Hard",
    "tags": ["Architecture", "MVI", "UDF"]
  },
  {
    "id": "mobile-dev-70",
    "question": "How do you handle Bluetooth Low Energy (BLE) in Mobile Apps?",
    "answer": "Bluetooth Low Energy (BLE) is used by mobile apps to communicate with IoT devices like smartwatches, heart rate monitors, and smart home appliances. Unlike classic Bluetooth, BLE is designed for low power consumption and small data transfers. Communication in BLE is based on the **GATT (Generic Attribute Profile)** profile. A BLE device acts as a **Peripheral** and exposes services (e.g., Heart Rate Service), which contain characteristics (e.g., Heart Rate Measurement). The mobile app acts as the **Central** device. The app scans for peripherals, connects to them, discovers services, and reads or writes to characteristics. On iOS, you use the `CoreBluetooth` framework. On Android, you use the `android.bluetooth` APIs. Handling BLE is notoriously complex due to permissions (location permission is required for scanning on both platforms), connection instability, and OS-specific threading requirements. Libraries like RxAndroidBle or Bluejay are often used to simplify the callbacks into reactive streams.\n\n### BLE GATT Communication\n\n```mermaid\ngraph LR\n    App[Central App] -->|Scan / Connect| Device[Peripheral Device]\n    Device -->|Exposes| Service[Service]\n    Service -->|Contains| Char[Characteristic]\n    App -->|Read / Write / Notify| Char\n```",
    "difficulty": "Hard",
    "tags": ["Hardware", "Bluetooth", "BLE"]
  }
]

questions.extend(new_questions)

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print(f"Successfully appended questions 61-70. Total questions: {len(questions)}")
