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
    "id": "mobile-dev-11",
    "question": "What is Dependency Injection and how is it used in Mobile Apps?",
    "answer": "Dependency Injection (DI) is a design pattern used to implement IoC (Inversion of Control), allowing the creation of dependent objects outside of a class and passing those dependencies to a class in various ways. In mobile apps, DI is crucial for creating modular, testable, and maintainable code. Without DI, classes create their own dependencies, leading to tight coupling and making unit testing difficult because you cannot easily mock dependencies. Popular DI frameworks include Dagger and Hilt for Android, and Swinject or custom containers for iOS. Hilt is built on top of Dagger and simplifies its usage by providing standard components for Android classes (like Activities and ViewModels) and handling their lifecycle automatically. By using DI, we can easily swap implementations (e.g., using a mock network service for testing instead of the real one), manage object lifecycles efficiently, and keep our classes focused on their primary responsibility rather than creating objects.\n\n### Dependency Injection Workflow\n\n```mermaid\ngraph TD\n    subgraph Without DI\n        ClassA[Class A] -->|Creates| ClassB[Class B]\n    end\n    \n    subgraph With DI\n        Injector[DI Container / Injector] -->|Provides| ClassB2[Class B]\n        Injector -->|Injects into| ClassA2[Class A]\n        ClassA2 -->|Uses| ClassB2\n    end\n```",
    "difficulty": "Hard",
    "tags": ["Architecture", "DI", "Dagger", "Hilt", "Swinject"]
  },
  {
    "id": "mobile-dev-12",
    "question": "Compare Reactive Programming (RxJava/RxSwift) with Coroutines/Combine.",
    "answer": "Reactive programming is a paradigm concerned with data streams and the propagation of change. For a long time, **RxJava** (Android) and **RxSwift** (iOS) were the dominant libraries for handling asynchronous tasks and event-driven code in mobile apps. They use Observables to emit streams of data and operators to transform them. While extremely powerful, they have a steep learning curve and can lead to complex code (callback hell if not used properly). Modern alternatives have emerged as first-class citizens in the platforms: **Coroutines** (Kotlin/Android) and **Combine** (Swift/iOS). Coroutines allow writing asynchronous code in a sequential, imperative style using `suspend` functions, making it much easier to read and debug. Combine is Apple's native framework for processing values over time, providing a declarative Swift API. Coroutines are generally preferred in Android now because they are lightweight and integrated into the language, while Combine is the standard for SwiftUI apps. Both modern solutions reduce external dependencies and provide better performance integration with the OS.\n\n### Async Pattern Comparison\n\n```mermaid\ngraph TD\n    subgraph Rx (Streams)\n        Stream[Observable] -->|map| Op1[Operator]\n        Op1 -->|filter| Op2[Operator]\n        Op2 -->|subscribe| Observer[Observer]\n    end\n    \n    subgraph Coroutines (Sequential)\n        direction TB\n        Step1[suspend fun getData]\n        Step1 -->|Await| Step2[suspend fun processData]\n        Step2 -->|Return| Result[Final Result]\n    end\n```",
    "difficulty": "Hard",
    "tags": ["Async", "RxJava", "Coroutines", "Combine"]
  },
  {
    "id": "mobile-dev-13",
    "question": "Explain app architecture patterns: MVVM vs VIPER.",
    "answer": "Choosing the right architecture is essential for app scalability and testability. **MVVM (Model-View-ViewModel)** is the most popular pattern for modern mobile apps, especially with declarative UI frameworks like SwiftUI and Jetpack Compose. In MVVM, the View observes the ViewModel, which holds the UI state and handles business logic. The ViewModel communicates with the Model (repository/data source). It provides great separation of concerns and is easy to test. On the other hand, **VIPER** is a highly modular architecture based on Clean Architecture principles, popular in large iOS projects. It stands for View, Interactor (business logic), Presenter (mapping data to view), Entity (models), and Router (navigation). VIPER separates responsibilities even further than MVVM, making classes very small and focused, which is great for large teams working on the same codebase. However, VIPER introduces a lot of boilerplate code and can be over-engineering for simple or medium-sized apps, whereas MVVM strikes a good balance between simplicity and separation.\n\n### VIPER Architecture Flow\n\n```mermaid\ngraph TD\n    View[View] <--> Presenter[Presenter]\n    Presenter <--> Interactor[Interactor]\n    Interactor <--> Entity[Entity]\n    Presenter --> Router[Router]\n    Router --> NewView[Next View]\n```",
    "difficulty": "Hard",
    "tags": ["Architecture", "MVVM", "VIPER"]
  },
  {
    "id": "mobile-dev-14",
    "question": "How is Background Processing handled in Android and iOS?",
    "answer": "Mobile operating systems strictly control background processing to preserve battery life and ensure system responsiveness. In Android, the standard for background work is **WorkManager**. It is part of Android Jetpack and is used for persistent, deferrable background work. It handles compatibility issues across different OS versions and ensures that tasks run even if the app restarts or the device reboots. For immediate, short-lived tasks, Coroutines or Foreground Services are used. In iOS, background processing is managed by the **Background Tasks** framework (introduced in iOS 13). Apps can register for background app refresh or background processing tasks. The system decides when to run these tasks based on factors like battery level and user usage patterns. iOS also provides specific background modes for tasks like audio playback, location updates, and VoIP. Both platforms require developers to respect system constraints; failure to do so can lead to the OS terminating the app or rejecting it from the store for excessive battery drain.\n\n### Background Task Execution\n\n```mermaid\ngraph TD\n    App[App in Background] -->|Schedule| Scheduler[OS Scheduler]\n    Scheduler -->|Criteria Met| Task[Execute Task]\n    Task -->|Notify| System[Complete & Save State]\n    \n    style Scheduler fill:#f59e0b,color:#fff\n```",
    "difficulty": "Hard",
    "tags": ["Background Processing", "Android", "iOS", "WorkManager"]
  },
  {
    "id": "mobile-dev-15",
    "question": "Explain Image Loading and Caching strategies in Mobile Apps.",
    "answer": "Loading images efficiently is one of the biggest performance challenges in mobile apps, as images consume significant memory and network bandwidth. A good image loading strategy involves asynchronous loading, downsampling, and multi-level caching. Popular libraries like Glide or Coil (Android) and Kingfisher (iOS) handle this automatically. The standard strategy is to use a **Three-Level Cache**: 1. **Memory Cache**: Images are stored in memory (RAM) for instant access. This is the fastest but limited in size. 2. **Disk Cache**: Images are saved to the device's local storage. This is slower than RAM but persists across app restarts. 3. **Network**: If not found in cache, the image is downloaded from the server, then saved to disk and memory caches. Downsampling is also critical; if an image is 2000x2000 pixels but displayed in a 100x100 view, the library should decode it at the smaller size to save memory. This prevents Out-Of-Memory (OOM) errors and keeps list scrolling smooth.\n\n### Image Caching Flow\n\n```mermaid\ngraph TD\n    Request[Load Image] -->|Check| Mem{In Memory?}\n    Mem -->|Yes| Display1[Display Image]\n    Mem -->|No| Disk{On Disk?}\n    Disk -->|Yes| LoadMem[Load to Memory] --> Display1\n    Disk -->|No| Net[Download from Network] --> SaveDisk[Save to Disk] --> LoadMem\n```",
    "difficulty": "Medium",
    "tags": ["Performance", "Images", "Caching"]
  },
  {
    "id": "mobile-dev-16",
    "question": "Difference between Unit Testing and UI Testing in Mobile Apps?",
    "answer": "Testing is critical for maintaining app quality as it grows. **Unit Testing** focuses on testing individual components or functions in isolation, without relying on the UI or external systems like networks or databases. In Android, JUnit and Mockito are commonly used, while iOS uses XCTest. Unit tests are extremely fast to execute and help verify business logic correctness. **UI Testing** (or Functional Testing), on the other hand, tests the app from the user's perspective by interacting with the UI elements. Tools like Espresso (Android) and XCUITest (iOS) are used to simulate clicks, swipes, and text input, and verify that the screen displays the expected output. UI tests run on a real device or emulator, making them much slower than unit tests. A healthy testing strategy follows the Testing Pyramid: a large number of fast unit tests at the bottom, a medium number of integration tests, and a small number of slow, high-fidelity UI tests at the top to cover critical user flows.\n\n### Testing Pyramid\n\n```mermaid\ngraph TD\n    subgraph Pyramid\n        UI[UI Tests - Slow, High Cost] --> Int[Integration Tests]\n        Int --> Unit[Unit Tests - Fast, Low Cost]\n    end\n```",
    "difficulty": "Medium",
    "tags": ["Testing", "Unit Test", "UI Test"]
  },
  {
    "id": "mobile-dev-17",
    "question": "How do you profile and detect Memory Leaks in Mobile Apps?",
    "answer": "Memory leaks occur when objects are no longer needed by the app but are still referenced by other active objects, preventing the Garbage Collector or ARC from reclaiming their memory. Over time, memory leaks lead to increased memory usage and eventually cause the app to crash with an Out-Of-Memory (OOM) error. To detect leaks, developers use profiling tools provided by the IDEs. In Android Studio, the **Memory Profiler** shows a realtime graph of memory usage. You can capture a heap dump and analyze it to see which objects are retaining memory. A popular library for automatic leak detection in Android is **LeakCanary**, which monitors the lifecycle and notifies you when a memory leak occurs. In iOS, Xcode provide the **Instruments** app, specifically the Leaks and Allocations instruments. It can automatically detect leaked memory and show the retain tree that points to the source of the leak. Common causes of leaks include holding static references to context/activities, unclosed streams, and retain cycles in closures/blocks.\n\n### Memory Leak Detection\n\n```mermaid\ngraph TD\n    Profile[Run App with Profiler] --> Monitor[Monitor Memory Graph]\n    Monitor -->|Spike / No Drop| Dump[Capture Heap Dump]\n    Dump --> Analyze[Analyze Retain Tree]\n    Analyze --> Find[Identify Leaking Object]\n    Find --> Fix[Break Reference Cycle]\n```",
    "difficulty": "Hard",
    "tags": ["Performance", "Memory Leaks", "Profiling"]
  },
  {
    "id": "mobile-dev-18",
    "question": "Explain Localization and Internationalization in Mobile Apps.",
    "answer": "To reach a global audience, mobile apps must support multiple languages and cultural formats. **Internationalization (i18n)** is the process of designing and preparing the app codebase to support multiple locales without hardcoding strings or formats. **Localization (l10n)** is the actual process of translating the resources and adapting the content for a specific locale. In Android, this is handled by creating specific resource folders like `values-es/strings.xml` for Spanish. In iOS, you use `.strings` or `.stringsdict` files. Beyond text translation, localization involves handling plural rules (which vary greatly between languages), date and time formats, currency symbols, and text direction (Left-to-Right vs Right-to-Left for languages like Arabic). Both platforms provide system APIs to format numbers and dates automatically based on the user's device settings. Testing localized UIs is also important to ensure that translated strings, which might be longer than the original English, do not break the UI layout or get truncated.\n\n### i18n vs l10n Flow\n\n```mermaid\ngraph LR\n    Code[App Code] -->|i18n| Resource[Resource Files / Keys]\n    Resource -->|l10n| LangEN[English strings.xml]\n    Resource -->|l10n| LangES[Spanish strings.xml]\n    Resource -->|l10n| LangAR[Arabic strings.xml]\n```",
    "difficulty": "Medium",
    "tags": ["Localization", "i18n", "l10n"]
  },
  {
    "id": "mobile-dev-19",
    "question": "What is Accessibility (A11y) in Mobile Apps and how do you implement it?",
    "answer": "Accessibility (A11y) in mobile apps ensures that the application is usable by everyone, including people with vision, hearing, motor, or cognitive impairments. Both Android and iOS provide powerful screen readers: **TalkBack** for Android and **VoiceOver** for iOS. To implement accessibility, developers must ensure that all interactive UI elements have descriptive accessibility labels. For example, an icon-only button with a trash can should have a label like \"Delete Item\" so the screen reader can read it aloud. Other important considerations include supporting dynamic font sizes (so users can increase text size in system settings), maintaining high color contrast for readability, and ensuring that touch targets are large enough (minimum 44x44 points/dp) for users with motor impairments. Implementing accessibility is not only a best practice for reaching more users but is also a legal requirement in many jurisdictions for public and enterprise applications.\n\n### Accessibility Principles\n\n```mermaid\ngraph TD\n    A11y[Mobile Accessibility] --> Vision[Screen Readers & Contrast]\n    A11y --> Motor[Large Touch Targets]\n    A11y --> Hearing[Captions & Transcripts]\n    A11y --> Cognitive[Simple Navigation]\n```",
    "difficulty": "Medium",
    "tags": ["Accessibility", "A11y", "UI"]
  },
  {
    "id": "mobile-dev-20",
    "question": "What are the common reasons for App Store and Play Store rejections?",
    "answer": "Submitting an app to the Apple App Store or Google Play Store requires adhering to strict guidelines. Failure to comply leads to app rejection. **Apple** is known for its rigorous manual review process. Common reasons for iOS rejection include: crashes and bugs during review, broken links, placeholder content, incomplete documentation (like not providing a test account), and violating privacy guidelines (e.g., asking for permissions not used in the app). Apple also strictly enforces the use of in-app purchases for digital goods and rejects apps that try to bypass their 30% fee. **Google Play** relies more on automated scans but has become stricter. Common reasons for Android rejection include: violation of intellectual property (using brand names in title or screenshots), deceptive behavior, inappropriate content, and improper use of sensitive permissions (like background location or SMS access). To avoid rejections, developers should thoroughly test the app, provide clear privacy policies, and read the respective guidelines (App Store Review Guidelines and Google Play Developer Program Policies) before submission.\n\n### App Submission Workflow\n\n```mermaid\ngraph TD\n    Build[Create App Build] --> Upload[Upload to Store]\n    Upload --> Review[Store Review Process]\n    Review -->|Pass| Publish[App Published]\n    Review -->|Fail| Reject[App Rejected]\n    Reject --> Fix[Fix Issues] --> Upload\n```",
    "difficulty": "Medium",
    "tags": ["Deployment", "App Store", "Play Store", "Guidelines"]
  }
]

questions.extend(new_questions)

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print(f"Successfully appended questions 11-20. Total questions: {len(questions)}")
