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
    "id": "mobile-dev-51",
    "question": "Compare Push Notifications: FCM vs APNs.",
    "answer": "Push notifications are essential for re-engaging users. Android and iOS use different native services to deliver them. Android uses **FCM (Firebase Cloud Messaging)**, a cross-platform messaging solution that lets you reliably deliver messages at no cost. FCM acts as a hub; you send a message from your server to FCM, and FCM delivers it to the Android device. iOS uses **APNs (Apple Push Notification service)**. APNs is Apple's proprietary service that handles the secure delivery of notifications to iOS devices. While FCM can also send messages to iOS devices (by acting as a wrapper around APNs), iOS apps must still configure APNs certificates or keys in the Firebase console. The key difference is that APNs is strictly for Apple devices and is required for iOS, while FCM is Google's service that supports Android, iOS, and Web. Both services handle device tokens, message payloads, and delivery feedback.\n\n### Push Notification Flow\n\n```mermaid\ngraph LR\n    Server[Backend Server] -->|Send| Hub[FCM Hub]\n    Hub -->|Deliver| Android[Android Device]\n    Hub -->|Forward to| APNs[APNs Service]\n    APNs -->|Deliver| iOS[iOS Device]\n```",
    "difficulty": "Medium",
    "tags": ["Notifications", "FCM", "APNs"]
  },
  {
    "id": "mobile-dev-52",
    "question": "What is the difference between Data Binding and View Binding in Android?",
    "answer": "Both Data Binding and View Binding are features of Android Jetpack designed to replace `findViewById()` and make it easier to interact with views. **View Binding** is the simpler and more lightweight solution. It generates a binding class for each XML layout file, providing direct references to all views with an ID in that layout. It offers null safety and type safety but does not allow binding data directly in the XML. **Data Binding** does everything View Binding does but adds the ability to bind application data directly to the layout components in XML using declarative layout files with the `<layout>` tag. This allows for two-way data binding (e.g., updating a ViewModel property automatically when the user types in an EditText). Data Binding is more powerful but adds more overhead and can make XML harder to debug. For most use cases that don't need direct XML binding, View Binding is preferred for its speed and simplicity.\n\n### Binding Comparison\n\n```mermaid\ngraph TD\n    subgraph View Binding\n        XML1[XML Layout] --> Gen1[Binding Class]\n        Gen1 -->|Direct Ref| Code1[Activity / Fragment]\n    end\n    \n    subgraph Data Binding\n        XML2[XML with layout tag] --> Gen2[Binding Class]\n        Gen2 <-->|Two-way Data| Data[Data Model / ViewModel]\n    end\n```",
    "difficulty": "Medium",
    "tags": ["Android", "View Binding", "Data Binding"]
  },
  {
    "id": "mobile-dev-53",
    "question": "Explain SwiftUI State Management: @State, @Binding, @ObservedObject.",
    "answer": "SwiftUI uses a declarative approach to UI development, where the UI is a function of its state. Managing state correctly is crucial for performance and bug-free apps. SwiftUI provides several property wrappers for state management: 1. **@State**: Used for simple, local state that belongs to a single view (like a toggle switch value). It is private to the view and should not be accessed from outside. 2. **@Binding**: Creates a two-way connection between a view and a state property owned by a parent view. It allows a child view to read and modify data owned by the parent without owning it itself. 3. **@ObservedObject**: Used for complex, external data models that conform to the `ObservableObject` protocol. It tells SwiftUI to watch the object for changes (marked with `@Published`) and redraw the view when they occur. Understanding when to use each wrapper ensures that your views update predictably and efficiently.\n\n### SwiftUI State Flow\n\n```mermaid\ngraph TD\n    Parent[Parent View]\n    Child[Child View]\n    \n    Parent -->|Owns @State| State[Local State]\n    Parent -->|Passes as @Binding| Child\n    Child -->|Modifies| State\n    \n    Obj[ObservableObject] -->|Observed by| Parent\n    Obj -->|Observed by| Child\n```",
    "difficulty": "Hard",
    "tags": ["iOS", "SwiftUI", "State Management"]
  },
  {
    "id": "mobile-dev-54",
    "question": "Explain Jetpack Compose State Management: remember and mutableStateOf.",
    "answer": "Jetpack Compose, like SwiftUI, is a declarative UI framework. State in Compose is any value that can change over time. To make a composable function stateful and reactive, you use `mutableStateOf` and `remember`. **`mutableStateOf(value)`** creates an observable `MutableState` object. When its value changes, Compose automatically schedules recomposition (redrawing) of any composable functions that read that value. However, during recomposition, the function executes again from the top. If we just use `mutableStateOf`, the state would be reset to its initial value on every recomposition. To prevent this, we wrap it in **`remember`**. `remember` stores the value in the composition tree and remembers it across recompositions. Often used together as `val state = remember { mutableStateOf(initialValue) }` or using property delegation `var state by remember { mutableStateOf(initialValue) }`. For state that needs to survive configuration changes (like screen rotation), `rememberSaveable` is used instead.\n\n### Compose Recomposition\n\n```mermaid\ngraph TD\n    Event[User Interaction] --> Modify[Modify State]\n    Modify -->|Triggers| Recomp[Recomposition]\n    Recomp -->|Reads| State[Remembered State]\n    State -->|Updates| UI[New UI Layout]\n```",
    "difficulty": "Hard",
    "tags": ["Android", "Jetpack Compose", "State Management"]
  },
  {
    "id": "mobile-dev-55",
    "question": "Difference between Mocking and Stubbing in Mobile Testing?",
    "answer": "When writing unit tests for mobile apps, you often need to isolate the component being tested from its dependencies (like network services or databases). Test doubles are used for this purpose, and the terms Mock and Stub are often confused. A **Stub** is a simple object that provides predetermined answers to calls made during the test. For example, a stubbed network service will always return a successful user profile object without making an actual network call. Stubs are used to provide indirect inputs to the system under test. A **Mock**, on the other hand, is a more advanced object that is pre-programmed with expectations about how it should be called. It verifies that the system under test interacted with the dependency as expected. For example, a mock can verify that the app attempted to call `saveUser()` exactly once when the user clicked the save button. In short: Stubs are for providing data to the test, while Mocks are for verifying behavior.\n\n### Test Doubles\n\n```mermaid\ngraph TD\n    subgraph Stub\n        Test1[Test] -->|Calls| S[Stub Object]\n        S -->|Returns Fixed Data| Test1\n    end\n    \n    subgraph Mock\n        Test2[Test] -->|Performs Action| System[System Under Test]\n        System -->|Calls| M[Mock Object]\n        Test2 -->|Verify Call| M\n    end\n```",
    "difficulty": "Medium",
    "tags": ["Testing", "Mocks", "Stubs"]
  },
  {
    "id": "mobile-dev-56",
    "question": "What is Overdraw in Android and how do you fix it?",
    "answer": "Overdraw is a performance issue in Android that occurs when the system draws a pixel on the screen multiple times in a single frame. This happens when there are multiple overlapping views, each with its own background color or image. For example, if an Activity has a white background, a layout on top has a white background, and a card view on top of that also has a white background, the system draws that pixel three times. This wastes GPU processing power and can cause frame drops and lag, especially in complex lists. To detect overdraw, Android provides a developer option called **\"Debug GPU Overdraw\"**, which colors the screen based on how many times each pixel was drawn (1x = blue, 2x = green, 3x = pink, 4x = red). To fix overdraw, developers should remove unnecessary backgrounds from layouts, use transparent colors wisely, and use flat view hierarchies to reduce overlapping layers. Modern frameworks like Jetpack Compose naturally reduce overdraw by optimizing the rendering tree.\n\n### Overdraw Visualization\n\n```mermaid\ngraph TD\n    subgraph Screen Pixel\n        Layer1[Window Background] --> Layer2[Layout Background] --> Layer3[Card Background]\n    end\n    Note over Screen Pixel: Drawn 3 times (Overdraw)\n```",
    "difficulty": "Medium",
    "tags": ["Performance", "Android", "Overdraw"]
  },
  {
    "id": "mobile-dev-57",
    "question": "Explain the iOS App Lifecycle states.",
    "answer": "An iOS app can be in one of five execution states at any given time, managed by the operating system to optimize resources and battery life: 1. **Not Running**: The app has not been launched or was terminated by the user or the system. 2. **Inactive**: The app is running in the foreground but is not receiving events (for example, when a phone call comes in or the user pulls down the notification center). 3. **Active**: The app is running in the foreground and receiving events. This is the normal interactive state. 4. **Background**: The app is not visible on the screen but is executing code. Apps usually enter this state briefly before being suspended, but apps with background modes (like audio or location) can stay here longer. 5. **Suspended**: The app is in the background but is not executing code. Its memory is preserved, but the system can purge it at any time if it needs memory for other apps. Developers use delegate methods in `AppDelegate` or `SceneDelegate` (or `onChange(of: scenePhase)` in SwiftUI) to respond to these state transitions.\n\n### iOS App States\n\n```mermaid\ngraph TD\n    NotRunning[Not Running] -->|Launch| Inactive\n    Inactive -->|Become Active| Active\n    Active -->|Resign Active| Inactive\n    Inactive -->|Enter Background| Background\n    Background -->|Suspended| Suspended\n    Suspended -->|Terminate| NotRunning\n    Background -->|Wake Up| Inactive\n```",
    "difficulty": "Medium",
    "tags": ["iOS", "Lifecycle", "App States"]
  },
  {
    "id": "mobile-dev-58",
    "question": "Explain the Android Activity Lifecycle.",
    "answer": "In Android, an Activity represents a single screen with a user interface. As the user navigates through the app, the activity transitions through different states in its lifecycle. The system calls specific callback methods at each transition: 1. **onCreate()**: Called when the activity is first created. This is where you initialize the UI and load data. 2. **onStart()**: Called when the activity becomes visible to the user. 3. **onResume()**: Called when the activity starts interacting with the user (it has focus). This is where you start animations or camera previews. 4. **onPause()**: Called when another activity comes into the foreground, but this activity is still visible (e.g., a dialog). You should pause heavy operations here. 5. **onStop()**: Called when the activity is no longer visible to the user. You should release resources here. 6. **onDestroy()**: Called before the activity is destroyed (by the user or the system to reclaim memory). Understanding this lifecycle is critical to prevent memory leaks and ensure the app state is preserved when the screen rotates (which destroys and recreates the activity).\n\n### Activity Lifecycle\n\n```mermaid\ngraph TD\n    Created[Created] -->|onCreate| Started[Visible]\n    Started -->|onStart| Resumed[Active / Focused]\n    Resumed -->|onPause| Paused[Partially Visible]\n    Paused -->|onResume| Resumed\n    Paused -->|onStop| Stopped[Hidden]\n    Stopped -->|onDestroy| Destroyed[Destroyed]\n    Stopped -->|onRestart| Started\n```",
    "difficulty": "Medium",
    "tags": ["Android", "Lifecycle", "Activity"]
  },
  {
    "id": "mobile-dev-59",
    "question": "What are Universal Links (iOS) and App Links (Android)?",
    "answer": "Universal Links (iOS) and App Links (Android) are standard mechanisms that allow a mobile app to handle standard web URLs instead of opening them in a browser. For example, if a user clicks a link to `example.com/product/123` in an email, and they have the Example app installed, the link opens directly in the app showing that product. If the app is not installed, it falls back to opening the website in Safari or Chrome. This provides a seamless user experience. To implement this securely and prevent app hijacking (where a malicious app claims to handle your domain), both platforms require a secure association between the website and the app. In iOS, you place an `apple-app-site-association` (AASA) JSON file on your web server. In Android, you place an `assetlinks.json` file in the `.well-known` directory. The OS fetches these files during app installation or first launch to verify that the app developer actually owns the domain. This ensures that only your authorized app can handle your website's links.\n\n### Link Verification\n\n```mermaid\ngraph TD\n    User[Clicks example.com Link] --> OS[Mobile OS]\n    OS -->|Checks installed apps| App{App handling domain?}\n    App -->|Yes, Verified| OpenApp[Open in App]\n    App -->|No| OpenBrowser[Open in Browser]\n    \n    subgraph Verification at Install\n        Install[App Install] --> Fetch[Fetch assetlinks.json / AASA from Web Server]\n        Fetch --> Verify[Verify App ID matches]\n    end\n```",
    "difficulty": "Hard",
    "tags": ["Deep Linking", "Universal Links", "App Links"]
  },
  {
    "id": "mobile-dev-60",
    "question": "What is Kotlin Multiplatform (KMP) and how does it work?",
    "answer": "Kotlin Multiplatform (KMP) is a feature of the Kotlin language that allows developers to share code across different platforms, such as Android, iOS, Web, and Desktop, while still retaining the benefits of native programming. Unlike cross-platform frameworks like Flutter or React Native that share the UI layer, KMP focuses on sharing the **Business Logic** layer (data models, networking, data storage, and processing). The UI layer is still written using native technologies (Jetpack Compose for Android and SwiftUI for iOS). This means you get 100% native performance and full access to platform-specific APIs without the overhead of a bridge or custom rendering engine. KMP works by compiling the shared Kotlin code to platform-specific targets: JVM bytecode for Android and native machine code (via Kotlin/Native) for iOS. It uses an `expect/actual` mechanism that allows shared code to define an interface (expect) and platform-specific modules to provide the implementation (actual) for features that require OS-specific APIs (like bluetooth or file systems).\n\n### KMP Architecture\n\n```mermaid\ngraph TD\n    subgraph Native UI Layer\n        AndUI[Jetpack Compose] \n        iOSUI[SwiftUI]\n    end\n    \n    subgraph Shared KMP Layer\n        Shared[Shared Business Logic - Kotlin]\n        Shared -->|Compiles to| JVM[JVM Bytecode]\n        Shared -->|Compiles to| Native[Native Machine Code]\n    end\n    \n    AndUI --> JVM\n    iOSUI --> Native\n```",
    "difficulty": "Hard",
    "tags": ["Cross-Platform", "KMP", "Architecture"]
  }
]

questions.extend(new_questions)

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(questions, f, indent=2, ensure_ascii=False)

print(f"Successfully appended questions 51-60. Total questions: {len(questions)}")
