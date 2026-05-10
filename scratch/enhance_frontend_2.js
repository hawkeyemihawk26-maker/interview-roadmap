const fs = require('fs');
const e = {
"frontend-21": `**Image Optimization** is crucial for modern web apps, as images often account for >60% of downloaded bytes. Proper optimization directly impacts LCP and overall Core Web Vitals.

### Modern Strategies (2026)

\`\`\`mermaid
graph TB
    IO[Image Optimization] --> F[Format]
    IO --> S[Sizing]
    IO --> D[Delivery]
    
    F --> F1["AVIF (Primary)<br/>WebP (Fallback)"]
    S --> S1["Responsive srcset<br/>Intrinsic width/height"]
    D --> D1["Native lazy loading<br/>loading='lazy'"]
    D --> D2["Fetch Priority<br/>fetchpriority='high'"]
    style F1 fill:#10b981,color:#fff
    style S1 fill:#10b981,color:#fff
    style D2 fill:#f59e0b,color:#fff
\`\`\`

### Key Techniques
1. **Next-Gen Formats**: Use AVIF (compresses 30-50% better than WebP) with WebP/JPEG fallbacks via the \`<picture>\` element.
2. **Prioritization**:
   - Above-the-fold (Hero images): \`fetchpriority="high"\`, NO lazy loading.
   - Below-the-fold: \`loading="lazy"\`, \`decoding="async"\`.
3. **Responsive Images**: Use \`srcset\` and \`sizes\` so mobile devices don't download 4K desktop images.
4. **Image CDNs**: Use services (Cloudinary, Imgix) or framework components (\`next/image\`) for on-the-fly resizing, format negotiation, and caching.`,

"frontend-22": `**Tree Shaking** is a dead-code elimination technique applied by modern bundlers (like Rollup, esbuild, Webpack) to remove unused code from the final bundle.

### How it Works
It relies entirely on the static structure of ES2015 modules (\`import\` and \`export\`).

\`\`\`mermaid
graph LR
    subgraph "Your Code"
        A["import { goodFunction } from './utils'"]
    end
    subgraph "utils.js"
        G["export const goodFunction = () => { ... }"]
        B["export const unusedFunction = () => { ... }"]
    end
    subgraph "Bundler (Tree Shaking)"
        C["Includes goodFunction"]
        D["Drops unusedFunction 🗑️"]
    end
    A --> C
    G --> C
    B --> D
    style C fill:#10b981,color:#fff
    style D fill:#ef4444,color:#fff
\`\`\`

### Why it Fails
Tree shaking fails if the bundler cannot guarantee that removing a piece of code is safe. This happens due to **Side Effects**.
If a module mutates a global variable or prototype when imported, the bundler *must* include it, even if its exports aren't used.

**Best Practice:**
Ensure your \`package.json\` includes \`"sideEffects": false\` (if true) so bundlers know they can aggressively prune your library.`,

"frontend-23": `**Code Splitting** is the practice of dividing your application's JavaScript into smaller "chunks" that can be loaded on demand, rather than serving a single massive \`bundle.js\`.

### Why Code Split?
A 2MB JavaScript bundle will block the main thread and delay interactivity (ruining INP/TTI). By splitting the code, you only load what is necessary for the current view.

### Types of Code Splitting

\`\`\`mermaid
graph TB
    CS[Code Splitting] --> R["Route-based"]
    CS --> C["Component-based"]
    CS --> V["Vendor-based"]
    
    R --> R1["Only load /dashboard<br/>code on dashboard"]
    C --> C1["Lazy load heavy Modal<br/>only when clicked"]
    V --> V1["Split React/libraries<br/>into separate chunk (cacheable)"]
    style R1 fill:#10b981,color:#fff
    style C1 fill:#f59e0b,color:#fff
\`\`\`

### Implementation in React
Using Dynamic Imports and Suspense:
\`\`\`tsx
import { lazy, Suspense } from 'react';
// This component won't be in the main bundle!
const HeavyChart = lazy(() => import('./HeavyChart'));

function Dashboard() {
  return (
    <Suspense fallback={<Spinner />}>
      <HeavyChart />
    </Suspense>
  );
}
\`\`\`
Frameworks like Next.js handle route-based splitting automatically.`,

"frontend-24": `**Micro-Frontends** is an architectural style where a single, large frontend application is decomposed into smaller, independently deliverable frontend apps.

### Architecture Comparison

\`\`\`mermaid
graph TB
    subgraph "Monolith Frontend"
        M["Single React App<br/>(One codebase, one team,<br/>one deployment)"]
    end
    subgraph "Micro-Frontends"
        S["App Shell"] --> TeamA["Header / Auth<br/>(React)"]
        S --> TeamB["Product Catalog<br/>(Vue)"]
        S --> TeamC["Shopping Cart<br/>(React)"]
    end
    style S fill:#6366f1,color:#fff
    style TeamA fill:#10b981,color:#fff
    style TeamB fill:#10b981,color:#fff
    style TeamC fill:#10b981,color:#fff
\`\`\`

### Implementation Techniques
1. **Module Federation (Webpack / Rspack)**: Dynamically load code from another build at runtime. (The industry standard).
2. **Iframes**: High isolation, terrible UX/performance.
3. **Web Components**: Framework-agnostic wrappers.

### Pros & Cons
| Pros | Cons |
|------|------|
| Independent deployments | Complex CI/CD and orchestration |
| Autonomous, decoupled teams | Redundant dependencies (larger total size) |
| Framework agnostic | Inconsistent UX / Styling challenges |
*(Note: Micro-frontends are overkill for 95% of companies. They solve organizational scaling problems, not technical ones.)*`,

"frontend-25": `The **Shadow DOM** is a Web standard that allows developers to attach a hidden, encapsulated DOM tree to an element. It is the core technology behind Web Components.

### What it Solves: Encapsulation

\`\`\`mermaid
graph TB
    subgraph "Global DOM (No Shadow)"
        S1["h1 { color: red; }"] --> E1["Global h1 is red"]
        S1 --> E2["Component h1 is accidentally red!"]
    end
    subgraph "Shadow DOM"
        S2["h1 { color: red; }"] --> E3["Global h1 is red"]
        SD["Shadow Root<br/>h1 { color: blue; }"] --> E4["Component h1 is safely blue"]
        S2 -.->|Blocked| SD
    end
    style E2 fill:#ef4444,color:#fff
    style SD fill:#10b981,color:#fff
\`\`\`

### How it Works
When a Shadow DOM is attached to a host element, CSS and JavaScript are scoped:
1. **CSS Scoping**: Global CSS doesn't bleed in (mostly), and internal CSS doesn't bleed out.
2. **DOM Encapsulation**: \`document.querySelector\` won't find elements inside a Shadow Root.

Native HTML elements like \`<video>\` and \`<input type="range">\` have used the Shadow DOM internally for years to hide their complex UI controls from developers.`,

"frontend-26": `**CSS Variables (Custom Properties)** are entities defined by CSS authors that contain specific values to be reused throughout a document.

### Syntax and Cascade
Unlike preprocessor variables (Sass/LESS) which compile away to static values, CSS Variables are living properties parsed by the browser.

\`\`\`css
:root {
  --primary-color: #3b82f6; /* Global scope */
}
.dark-mode {
  --primary-color: #1d4ed8; /* Overridden in scope! */
}
.button {
  background-color: var(--primary-color);
}
\`\`\`

### Why They Are Powerful

\`\`\`mermaid
graph LR
    A["JavaScript"] -->|style.setProperty| B["CSS Variable"]
    B --> C["Instantly updates<br/>all UI elements"]
    B --> D["Triggers smooth<br/>CSS transitions"]
    style A fill:#f59e0b,color:#fff
    style B fill:#6366f1,color:#fff
    style C fill:#10b981,color:#fff
\`\`\`

1. **Dynamic updates**: They can be manipulated by JavaScript in real-time without rewriting inline styles on hundreds of elements.
2. **Theming**: They make dark mode and user-customizable themes trivial to implement.
3. **No Build Step**: Native to the browser.`,

"frontend-27": `**Flexbox** and **CSS Grid** are the two primary layout systems in modern CSS. While they can overlap, they are designed for different core purposes.

### The Fundamental Difference

\`\`\`mermaid
graph TB
    subgraph "Flexbox (1-Dimensional)"
        F1["Row OR Column"]
        F2["Content dictates the layout"]
    end
    subgraph "CSS Grid (2-Dimensional)"
        G1["Rows AND Columns simultaneously"]
        G2["Layout dictates the content placement"]
    end
    style F1 fill:#6366f1,color:#fff
    style G1 fill:#10b981,color:#fff
\`\`\`

### When to Use Which

| Scenario | Use Flexbox | Use Grid |
|----------|-------------|----------|
| **Navigation Bar** | ✅ (Aligning items in a row) | ❌ (Overkill) |
| **Centering an icon**| ✅ (Align-items/justify-content) | ✅ (place-items: center) |
| **Photo Gallery** | ❌ (Wrapping gets messy) | ✅ (Perfect rigid columns) |
| **Full Page Layout** | ❌ (Hackish with calc) | ✅ (Header, Main, Sidebar, Footer) |

**Modern Best Practice:** Combine them! Use Grid for the macro-layout (the skeleton of the page) and Flexbox for the micro-layout (aligning elements within a specific container).`,

"frontend-28": `**CSS-in-JS** is a pattern where CSS is composed using JavaScript, tightly coupling styles to their specific React/JS components (e.g., Styled Components, Emotion).

### The Evolution of CSS

\`\`\`mermaid
graph LR
    S["1. Global CSS<br/>(Conflicts, Specificity wars)"] --> B["2. BEM / CSS Modules<br/>(Scoped classes)"]
    B --> C["3. CSS-in-JS<br/>(Runtime dynamic styling)"]
    C --> T["4. Utility CSS / Zero-Runtime<br/>(Tailwind, Vanilla Extract)"]
    style C fill:#f59e0b,color:#fff
    style T fill:#10b981,color:#fff
\`\`\`

### Pros and Cons of CSS-in-JS (Runtime)
| Pros | Cons |
|------|------|
| True scoping, no class name collisions | **Performance hit**: Browser must parse JS to inject styles at runtime |
| Dynamic styling based on JS variables | Blocks React Server Components (RSC) |
| Everything in one file (colocation) | Larger JavaScript bundles |

### The 2026 Shift
Runtime CSS-in-JS is largely considered a legacy pattern now because it is incompatible with Server Components. The industry has shifted heavily toward **Tailwind CSS** or **Zero-Runtime CSS-in-JS** (like Vanilla Extract or Panda CSS), which provide the DX of CSS-in-JS but compile down to static \`.css\` files at build time.`,

"frontend-29": `**Accessibility (A11y)** ensures that web applications are usable by everyone, including people with visual, auditory, motor, or cognitive disabilities.

### Core Principles (POUR)

\`\`\`mermaid
graph TB
    A11y[Web Accessibility] --> P["Perceivable"]
    A11y --> O["Operable"]
    A11y --> U["Understandable"]
    A11y --> R["Robust"]
    
    P --> P1["Alt text, high contrast"]
    O --> O1["Keyboard navigation (Tab)"]
    U --> U1["Clear error states, readable text"]
    R --> R1["Semantic HTML, screen reader support"]
    
    style P fill:#6366f1,color:#fff
    style O fill:#10b981,color:#fff
    style U fill:#f59e0b,color:#fff
    style R fill:#ef4444,color:#fff
\`\`\`

### Quick Wins & Best Practices
1. **Semantic HTML**: Use \`<button>\` instead of \`<div onClick>\`. Use \`<nav>\`, \`<main>\`, \`<aside>\`.
2. **Focus Management**: Ensure elements have a visible \`:focus-visible\` state. Never outline: none without a replacement.
3. **Color Contrast**: Text must have a contrast ratio of at least 4.5:1 against its background.
4. **Forms**: Every \`<input>\` must have an associated \`<label>\`.
5. **Alt Text**: Informative images need \`alt="description"\`. Decorative images need \`alt=""\` so screen readers skip them.`,

"frontend-30": `**ARIA (Accessible Rich Internet Applications)** is a set of attributes that define ways to make web content and web applications more accessible to people with disabilities using assistive technologies.

### The First Rule of ARIA
**No ARIA is better than bad ARIA.**
Native HTML semantics should always be preferred. Only use ARIA when native HTML falls short (e.g., custom tabs, modals, accordions).

### Key ARIA Concepts

| Attribute Type | Examples | Purpose |
|----------------|----------|---------|
| **Roles** | \`role="dialog"\`, \`role="tablist"\` | Tells the screen reader WHAT the element is |
| **Properties** | \`aria-label\`, \`aria-describedby\` | Gives the element an accessible name or description |
| **States** | \`aria-expanded="true"\`, \`aria-hidden\` | Tells the screen reader the CURRENT STATE of the element |

### Common Use Case: A Custom Checkbox
If you build a custom toggle switch using a \`<div>\`:
\`\`\`html
<!-- Without ARIA: Screen reader just says "div" -->
<div class="toggle"></div>

<!-- With ARIA: Screen reader says "Notifications, Switch, On" -->
<div role="switch" aria-checked="true" aria-label="Notifications" tabindex="0"></div>
\`\`\`
*(But you should have just used \`<input type="checkbox">\`!)*`,

"frontend-31": `**Frontend Testing in 2026** is characterized by a heavy reliance on End-to-End (E2E) testing and integration testing, rather than obsessing over isolated unit tests.

### The Testing Trophy

\`\`\`mermaid
graph BT
    S["Static Analysis<br/>(TypeScript, ESLint)"] 
    U["Unit Tests<br/>(Vitest) - Pure logic/utils"]
    I["Integration Tests<br/>(React Testing Library) - Components"]
    E["E2E Tests<br/>(Playwright) - User Flows"]
    
    S --> U
    U --> I
    I --> E
    
    style E fill:#10b981,color:#fff
    style I fill:#6366f1,color:#fff
\`\`\`

### Modern Philosophy
"Write tests. Not too many. Mostly integration." (Guillermo Rauch)

1. **E2E (Playwright/Cypress)**: Test the critical business flows (Login, Checkout) in a real browser. Gives the highest confidence.
2. **Integration (Testing Library)**: Test how components interact and render together. Focus on accessibility and user interactions, not implementation details (don't test state variables).
3. **Visual Regression**: Use tools like Percy or Chromatic to catch unintended CSS changes.`,

"frontend-32": `**Vitest** is a blazing fast, modern unit testing framework powered by Vite. It has largely replaced Jest in the modern frontend ecosystem.

### Why Vitest Replaced Jest

\`\`\`mermaid
graph LR
    subgraph "Jest (Legacy)"
        J1["Babel/Webpack config"] --> J2["Slow startup"]
        J2 --> J3["CJS/ESM friction"]
    end
    subgraph "Vitest (Modern)"
        V1["Vite pipeline"] --> V2["Instant startup (HMR)"]
        V2 --> V3["Native ESM support"]
    end
    style J1 fill:#ef4444,color:#fff
    style V1 fill:#10b981,color:#fff
\`\`\`

### Key Features
1. **Shared Configuration**: It uses the exact same \`vite.config.ts\` as your application, meaning you don't have to duplicate aliases, plugins, or build steps for your testing environment.
2. **Speed**: It uses Vite's dev server and esbuild for transforming files, resulting in significantly faster test execution, especially in watch mode.
3. **Jest Compatible**: It implements a Jest-compatible API (\`describe\`, \`it\`, \`expect\`), making migration nearly painless.
4. **Out-of-the-box TypeScript**: No need to configure \`ts-jest\` or Babel.`,

"frontend-33": `**Playwright** (by Microsoft) is the industry-standard End-to-End (E2E) testing framework, widely considered superior to Cypress for modern web applications.

### Playwright vs Cypress

| Feature | Playwright | Cypress |
|---------|------------|---------|
| **Architecture** | Out-of-process (WebSocket) | In-process (runs inside the browser) |
| **Multi-Tab/Window**| ✅ Full support | ❌ Cannot test multi-tab flows |
| **Iframes** | ✅ Native, easy support | ⚠️ Historically difficult |
| **Browsers** | All (Webkit, Chromium, Firefox) | Chrome, Firefox (No true Safari) |
| **Speed/Parallelism**| Extremely fast, native parallel | Slower, parallel requires paid tier |

### Key Advantages
1. **Auto-waiting**: It automatically waits for elements to be actionable (visible, enabled, stable) before interacting, eliminating flaky \`setTimeout\` calls.
2. **Codegen**: It can record your browser actions and automatically generate the test code.
3. **Network Interception**: Easily mock APIs, modify responses, or block analytics scripts during tests.`,

"frontend-34": `**Storybook** is a frontend workshop environment used for developing UI components in isolation, outside of the main application logic or routing.

### Why Use Storybook?

\`\`\`mermaid
graph TB
    S[Storybook Benefits] --> D["Development<br/>Build UI without backend APIs"]
    S --> T["Testing<br/>Visual regression & Interaction tests"]
    S --> C["Documentation<br/>Living style guide for teams"]
    
    style D fill:#6366f1,color:#fff
    style T fill:#10b981,color:#fff
    style C fill:#f59e0b,color:#fff
\`\`\`

### Core Concepts
Instead of navigating through your app to trigger a specific error state on a specific modal, you write a "Story" that represents that exact state:
\`\`\`tsx
export const ErrorState = {
  args: {
    isOpen: true,
    title: 'Payment Failed',
    errorMessage: 'Insufficient funds'
  }
};
\`\`\`

### Impact
- **Design Systems**: It is the standard tool for building and documenting corporate Design Systems.
- **Component Driven Development**: Encourages developers to build dumb, pure presentational components rather than tightly coupling UI to business logic.`,

"frontend-35": `**Progressive Web Apps (PWAs)** are web applications that use modern web APIs to deliver a native-app-like experience to users, functioning reliably across different network conditions.

### The 3 Pillars of a PWA

\`\`\`mermaid
graph LR
    PWA[PWA] --> C["Capable<br/>Web APIs (Bluetooth, Push, File System)"]
    PWA --> R["Reliable<br/>Works offline & on poor networks"]
    PWA --> I["Installable<br/>Add to Home Screen, standalone window"]
    style C fill:#6366f1,color:#fff
    style R fill:#10b981,color:#fff
    style I fill:#f59e0b,color:#fff
\`\`\`

### Technical Requirements
1. **HTTPS**: Required for security and Service Worker registration.
2. **Web App Manifest**: A JSON file (\`manifest.json\`) providing metadata like the app name, icons, and display mode (standalone).
3. **Service Worker**: A background script that intercepts network requests to serve cached assets, enabling offline functionality.

### 2026 Context
PWAs are widely supported on Android/Chrome. On iOS, Apple historically crippled PWAs (like blocking Push Notifications), but regulatory pressure (EU DMA) has forced iOS to gradually adopt better PWA standards.`,

"frontend-36": `A **Service Worker** is a JavaScript script that your browser runs in the background, separate from a web page. It acts as a network proxy between the web app, the browser, and the network.

### The Service Worker Lifecycle

\`\`\`mermaid
graph TB
    R["Register"] --> I["Install<br/>(Cache static assets)"]
    I --> W["Waiting<br/>(Old worker still active)"]
    W --> A["Activate<br/>(Clean old caches)"]
    A --> F["Fetch / Listen<br/>(Intercept network requests)"]
    
    style I fill:#6366f1,color:#fff
    style A fill:#f59e0b,color:#fff
    style F fill:#10b981,color:#fff
\`\`\`

### Key Capabilities
1. **Offline Support**: It can intercept HTTP requests (\`fetch\` event) and return responses from the local Cache API instead of the network.
2. **Background Sync**: Can defer actions (like sending a message) until the user has a stable internet connection.
3. **Push Notifications**: Can receive push messages from a server even when the web app is closed.

*(Note: Service Workers have NO access to the DOM. They communicate with the main thread via the postMessage API.)*`,

"frontend-37": `**WebAssembly (Wasm)** is a binary instruction format designed as a portable compilation target for programming languages (like Rust, C++, Go), allowing them to run on the web at near-native speed.

### What Wasm IS and ISN'T
- **IS**: A complement to JavaScript for heavy computational tasks.
- **ISN'T**: A replacement for JavaScript or the DOM.

### How it Fits Together

\`\`\`mermaid
graph LR
    subgraph "Browser"
        JS["JavaScript<br/>(UI, DOM, APIs)"] <-->|Interop| W["WebAssembly<br/>(Heavy Math, Video, Games)"]
        JS --> DOM["DOM"]
    end
    style W fill:#6366f1,color:#fff
    style JS fill:#f59e0b,color:#fff
\`\`\`

### Key Use Cases
1. **Porting Desktop Apps**: Figma (C++), AutoCAD, and Photoshop run in the browser via Wasm.
2. **High Performance**: Video/audio encoding, complex data visualization, 3D rendering engines, and cryptographic hashing.
3. **AI in the Browser**: Running ONNX models or local LLMs directly in the browser without server calls.`,

"frontend-38": `**WebGPU** is the modern successor to WebGL, providing web applications with low-level, high-performance access to the device's Graphics Processing Unit (GPU) for both graphics and compute tasks.

### WebGL vs WebGPU

| Feature | WebGL (Legacy) | WebGPU (Modern) |
|---------|----------------|-----------------|
| **Basis** | OpenGL (1990s architecture) | Vulkan, Metal, Direct3D 12 |
| **Overhead** | High CPU overhead | Low CPU overhead |
| **Compute** | Hacky (rendering to textures) | First-class Compute Shaders |
| **Multithreading**| Poor | Excellent |

### Why it's a Game Changer
Historically, the web could only use the GPU for drawing pixels (graphics). WebGPU introduces **Compute Shaders**, allowing developers to utilize the massive parallel processing power of the GPU for general-purpose math.

**Impact:**
This is the technology enabling sophisticated physics simulations, massive data processing, and **running AI/Machine Learning models (like Transformers/LLMs) natively in the browser** at incredible speeds.`,

"frontend-39": `**HTTP/3** is the latest major version of the Hypertext Transfer Protocol. Its defining feature is that it discards TCP in favor of **QUIC**, a new transport protocol built on top of UDP.

### The Head-of-Line Blocking Problem

\`\`\`mermaid
graph TB
    subgraph "HTTP/2 (TCP)"
        TCP["TCP Connection"]
        TCP --> P1["Packet 1 (Lost) ❌"]
        TCP --> P2["Packet 2 (Blocked) ⏳"]
        TCP --> P3["Packet 3 (Blocked) ⏳"]
    end
    subgraph "HTTP/3 (QUIC/UDP)"
        QUIC["QUIC Connection"]
        QUIC --> Q1["Stream A: Packet 1 (Lost) ❌"]
        QUIC --> Q2["Stream B: Packet 2 (Arrives) ✅"]
        QUIC --> Q3["Stream C: Packet 3 (Arrives) ✅"]
    end
    style TCP fill:#ef4444,color:#fff
    style QUIC fill:#10b981,color:#fff
\`\`\`

### Key Benefits for Frontend
1. **Zero Round-Trip Time (0-RTT)**: Subsequent connections to a server require zero handshake delays, making page loads noticeably faster.
2. **No Head-of-Line Blocking**: In HTTP/2 (TCP), if one packet is lost, the entire connection halts until it's retransmitted. In HTTP/3 (UDP), streams are independent; a lost image packet won't delay the CSS packet.
3. **Connection Migration**: If a user switches from WiFi to Cellular, the connection survives without dropping (because it tracks a Connection ID, not an IP address).`,

"frontend-40": `**Brotli** (\`.br\`) is a modern data compression algorithm developed by Google, designed specifically to replace Gzip for text compression on the web.

### Brotli vs Gzip

| Metric | Gzip | Brotli |
|--------|------|--------|
| **Compression Ratio** | Baseline | **15-20% smaller** files |
| **Compression Speed** | Fast | Slower (at max settings) |
| **Decompression Speed**| Fast | **Faster** than Gzip |
| **Browser Support** | Universal | Modern browsers (HTTPS only) |

### Why It's Better for the Web
Brotli uses a built-in static dictionary containing tens of thousands of common HTML, CSS, and JavaScript keywords and phrases. When it sees \`<script type="text/javascript">\`, it compresses it down to a tiny reference, resulting in significantly smaller JS/CSS bundles.

### Best Practice
Because compressing with Brotli at its maximum setting (level 11) is slow, you should:
1. Pre-compress static assets (HTML/JS/CSS) with Brotli at build time.
2. Let the CDN/Server serve the \`.br\` files to compatible browsers, falling back to Gzip for older ones.`
};
const data = JSON.parse(fs.readFileSync('./scratch/frontend_100.json', 'utf8'));
let c = 0;
data.forEach(q => { if (e[q.id]) { q.answer = e[q.id]; c++; } });
fs.writeFileSync('./scratch/frontend_100.json', JSON.stringify(data, null, 2));
console.log(`Enhanced ${c} questions (21-40)`);
