const fs = require('fs');
const e = {
"frontend-1": `**React Compiler (React Forget)** fundamentally changes React by automatically generating memoization code during the build step, eliminating the need for manual \`useMemo\`, \`useCallback\`, and \`React.memo\`.

### Before vs After React Compiler

\`\`\`mermaid
graph TB
    subgraph "Before (Manual)"
        M1["Developer writes<br/>useMemo / useCallback"] --> M2["Developer manages<br/>dependency arrays"]
        M2 --> M3["Risk of stale closures<br/>or missing deps"]
    end
    subgraph "After (React Compiler)"
        C1["Developer writes<br/>plain React code"] --> C2["Compiler analyzes<br/>data flow & reactivity"]
        C2 --> C3["Compiler automatically<br/>caches values/components"]
    end
    style M1 fill:#ef4444,color:#fff
    style C1 fill:#10b981,color:#fff
\`\`\`

### How It Works
The compiler understands React's rules and JavaScript semantics. It determines exactly which values change and when, wrapping them in a \`useMemoCache\` hook internally.

**Impact:**
1. **Cleaner Code**: No more cognitive overhead trying to decide what to memoize.
2. **Fewer Bugs**: No stale closures or exhaustive-deps lint errors.
3. **Better Default Performance**: Everything that *can* be safely memoized *is* memoized.`,

"frontend-2": `**Tailwind CSS v4** introduced a massive rewrite of its core engine (Project Oxide), prioritizing performance, developer experience, and modern CSS features.

### Key Benefits

\`\`\`mermaid
graph LR
    T4[Tailwind v4] --> S["Speed<br/>Up to 10x faster"]
    T4 --> D["Zero Config<br/>No tailwind.config.js needed"]
    T4 --> C["CSS-first<br/>Variables & native CSS"]
    T4 --> M["Modern Web<br/>@layer, nesting, etc."]
    style T4 fill:#6366f1,color:#fff
    style S fill:#10b981,color:#fff
\`\`\`

### What Changed
- **Performance**: Written in Rust, it uses a unified engine that removes the dependency on PostCSS plugins for core functionality.
- **CSS-Driven Configuration**: Instead of a heavy JavaScript configuration file, v4 uses CSS variables for theming:
  \`\`\`css
  @theme {
    --color-primary: #3b82f6;
  }
  \`\`\`
- **Automatic Content Detection**: It statically analyzes the project graph to find utility classes without needing a \`content\` array in config.
- **Lightning Fast Builds**: Sub-millisecond rebuilds in watch mode.`,

"frontend-3": `**Partial Prerendering (PPR)** is an advanced Next.js feature that combines the benefits of static rendering (speed) and dynamic rendering (freshness) in the same route.

### How PPR Works

\`\`\`mermaid
graph TB
    subgraph "Server Response (PPR)"
        S["Static Shell<br/>(Navbar, Sidebar, Layout)"] -->|Served Instantly<br/>from CDN/Edge| C["Client"]
        D["Dynamic Content<br/>(Cart, User Profile)"] -->|Streamed later<br/>via React Suspense| C
    end
    style S fill:#10b981,color:#fff
    style D fill:#f59e0b,color:#fff
\`\`\`

### The Mechanism
1. **Build Time**: Next.js prerenders the static parts of the page, leaving "holes" where dynamic components (wrapped in \`<Suspense>\`) belong.
2. **Request Time**: The static shell is served instantly from the cache, providing an extremely fast initial payload.
3. **Streaming**: While the shell is rendering on the client, the server executes the dynamic components and streams the results into the "holes".

### Why It Matters
Historically, you had to choose between SSG (fast, stale) and SSR (slow, fresh) for an entire page. PPR gives you a fast Time to First Byte (TTFB) while still displaying highly personalized, dynamic data.`,

"frontend-4": `**React Server Components (RSC)** represent a paradigm shift where components render exclusively on the server, sending HTML and a proprietary UI description to the client instead of JavaScript bundles.

### RSC vs Client Components

| Feature | Server Components (\`default\`) | Client Components (\`"use client"\`) |
|---------|---------------------------------|--------------------------------------|
| Execution Environment | Server only | Server (SSR) AND Client (hydration) |
| Access to DB/Filesystem | ✅ Direct access allowed | ❌ API calls required |
| State/Lifecycle | ❌ No \`useState\` or \`useEffect\` | ✅ Full React hooks support |
| Event Listeners | ❌ No \`onClick\`, \`onChange\` | ✅ Full interactivity |
| Bundle Size Impact | **Zero** bytes sent to client | Adds JS to the bundle |

### The "use client" Directive
It creates a boundary between the server and the client. You can interleave them: a Server Component can import a Client Component, and a Client Component can accept a Server Component as a \`children\` prop.

### Benefits
- Smaller JavaScript bundles.
- Direct backend access without APIs.
- Better SEO and initial page load performance.`,

"frontend-5": `The **Next.js App Router** (introduced in v13) is a complete rewrite of the routing system compared to the older **Pages Router**, designed natively for React Server Components.

### Key Differences

\`\`\`mermaid
graph TB
    subgraph "Pages Router"
        P1["File = Route<br/>pages/about.js"]
        P2["Data Fetching<br/>getServerSideProps"]
        P3["Components<br/>All are Client by default"]
    end
    subgraph "App Router"
        A1["Folder = Route<br/>app/about/page.js"]
        A2["Data Fetching<br/>Async Server Components"]
        A3["Components<br/>Server by default"]
    end
    style P3 fill:#ef4444,color:#fff
    style A3 fill:#10b981,color:#fff
\`\`\`

### App Router Paradigms
1. **Nested Layouts**: Shared UI across routes that doesn't re-render on navigation (\`layout.tsx\`).
2. **Server-First**: Every component is a Server Component unless explicitly marked with \`"use client"\`.
3. **Data Fetching**: Native \`async/await\` in components instead of proprietary Next.js APIs.
4. **Special Files**: Built-in handling for loading states (\`loading.tsx\`), errors (\`error.tsx\`), and not found (\`not-found.tsx\`).`,

"frontend-6": `**Server Actions** are asynchronous functions executed on the server that can be called directly from Client Components or passed to forms in Server Components, eliminating the need to manually build API endpoints.

### How They Work

\`\`\`mermaid
graph LR
    C["Client Component<br/>(Button Click / Form Submit)"] -->|RPC Call<br/>(hidden fetch)| S["Server Action<br/>('use server')"]
    S --> DB["Database Mutation"]
    DB --> S
    S -->|Revalidate Path /<br/>Return Data| C
    style C fill:#6366f1,color:#fff
    style S fill:#10b981,color:#fff
\`\`\`

### Example
\`\`\`tsx
// actions.ts
'use server'
export async function createPost(formData: FormData) {
  const title = formData.get('title');
  await db.posts.insert({ title });
  revalidatePath('/posts'); // Automatically refresh the UI
}

// component.tsx
import { createPost } from './actions';
export default function Form() {
  return <form action={createPost}><input name="title" /><button>Submit</button></form>;
}
\`\`\`

### Benefits
- **Progressive Enhancement**: Forms work even before JavaScript loads on the client.
- **Type Safety**: End-to-end types without generating API contracts.
- **Less Boilerplate**: No need to write \`fetch\`, manage loading states manually, or create dedicated API route files.`,

"frontend-7": `**Hydration** is the process where React attaches event listeners and state to the static HTML rendered by the server (SSR), turning it into a fully interactive application.

### The Hydration Process

\`\`\`mermaid
graph TB
    S["Server"] -->|1. Renders HTML| B["Browser"]
    B -->|2. Displays Static HTML| UI["User sees page<br/>(Not interactive yet)"]
    S -->|3. Sends JS Bundle| B
    B -->|4. React Boots Up| H["Hydration Phase"]
    H -->|5. Attaches Event Listeners| UI2["User sees page<br/>(Fully interactive)"]
    style S fill:#6366f1,color:#fff
    style UI fill:#f59e0b,color:#fff
    style UI2 fill:#10b981,color:#fff
\`\`\`

### The Hydration Mismatch Error
A common error occurs when the initial HTML generated by the server differs from what the client tries to render on its first pass (e.g., using \`Date.now()\` or rendering different UI based on \`window.innerWidth\`).

### Solutions to Mismatch
1. Use \`useEffect\` to delay client-specific rendering.
2. Use \`suppressHydrationWarning\` for safe discrepancies (like timestamps).
3. Ensure server and client deterministic rendering.`,

"frontend-8": `**Streaming SSR** is a rendering strategy that allows a server to send parts of a web page to the browser as soon as they are ready, rather than waiting for the entire page's data to load.

### Traditional SSR vs Streaming

\`\`\`mermaid
graph TB
    subgraph "Traditional SSR"
        T1["Wait for ALL data"] --> T2["Render ALL HTML"]
        T2 --> T3["Send to Client"]
        T3 --> T4["User sees blank screen until end"]
    end
    subgraph "Streaming SSR (React Suspense)"
        S1["Send static shell HTML"] --> S2["User sees layout & spinners"]
        S2 --> S3["Data A ready -> Stream chunk"]
        S3 --> S4["Data B ready -> Stream chunk"]
    end
    style T4 fill:#ef4444,color:#fff
    style S2 fill:#10b981,color:#fff
\`\`\`

### How it Works in React
Using \`<Suspense>\` boundaries, React knows which components need to wait for asynchronous data.
1. The server renders everything outside of \`Suspense\` boundaries and sends it immediately.
2. The server keeps the HTTP connection open.
3. When a Suspense boundary's data resolves, the server streams the generated HTML chunk and an inline \`<script>\` tag to insert it into the correct place in the DOM.

### Benefits
- Drastically reduces Time To First Byte (TTFB) and First Contentful Paint (FCP).
- Prevents slow database queries from blocking the entire page render.`,

"frontend-9": `**Core Web Vitals** are a set of standardized metrics established by Google that measure real-world user experience regarding loading performance, interactivity, and visual stability.

### The Big Three (2026 Standards)

| Metric | Name | What it Measures | Good Target |
|--------|------|------------------|-------------|
| **LCP** | Largest Contentful Paint | **Loading**: How fast does the main content appear? | < 2.5s |
| **INP** | Interaction to Next Paint | **Interactivity**: How quickly does the page respond to clicks/taps? | < 200ms |
| **CLS** | Cumulative Layout Shift | **Visual Stability**: Does the UI jump around while loading? | < 0.1 |

### Why They Matter
1. **SEO Impact**: Google uses Core Web Vitals as an official ranking factor in search results.
2. **User Retention**: Sites meeting Web Vitals thresholds have significantly lower bounce rates.
3. **Conversion Rates**: Faster, more stable sites directly correlate with higher e-commerce conversion and engagement.

*(Note: INP replaced First Input Delay (FID) in March 2024 as the standard interactivity metric)*`,

"frontend-10": `**Largest Contentful Paint (LCP)** measures the time it takes for the largest image or text block within the user's viewport to become fully visible.

### Optimizing LCP

\`\`\`mermaid
graph LR
    LCP[LCP Optimization] --> R["Resource Load Time"]
    LCP --> T["TTFB (Server Speed)"]
    LCP --> RDT["Resource Render Time"]
    
    R --> R1["Preload hero images"]
    R --> R2["Optimize image formats (WebP/AVIF)"]
    
    T --> T1["CDN / Edge caching"]
    T --> T2["Streaming SSR"]
    
    RDT --> RDT1["Avoid client-side rendering for LCP element"]
    style LCP fill:#6366f1,color:#fff
    style R1 fill:#10b981,color:#fff
    style T1 fill:#10b981,color:#fff
\`\`\`

### Common LCP Elements
- Hero images or banners (\`<img>\`, \`<image>\`, \`video\`)
- Large text blocks (e.g., \`<h1>\` tags)
- Background images loaded via CSS \`url()\`

### LCP Anti-Patterns
- Relying on JavaScript to mount the hero image (Client-side rendering).
- Lazy loading the LCP image (The LCP element should *never* have \`loading="lazy"\`).
- Serving unoptimized, massive image files.`,

"frontend-11": `**Cumulative Layout Shift (CLS)** measures visual stability — how much the content on a page jumps around unpredictably as resources load.

### Causes of High CLS
1. **Images without dimensions**: If width/height aren't specified, the browser doesn't reserve space. When the image loads, it pushes content down.
2. **Web Fonts**: FOIT (Flash of Invisible Text) or FOUT (Flash of Unstyled Text) causing text to reflow.
3. **Ad banners or iframes**: Injecting content dynamically above existing content.

### Solutions

\`\`\`mermaid
graph TB
    P["Problem"] --> S["Solution"]
    P1["Images pushing text"] --> S1["Always use width/height attributes or CSS aspect-ratio"]
    P2["Font swapping shifts layout"] --> S2["Use size-adjust in CSS or font-display: optional"]
    P3["Dynamic ads"] --> S3["Reserve fixed min-height containers for ad slots"]
    style S1 fill:#10b981,color:#fff
    style S2 fill:#10b981,color:#fff
    style S3 fill:#10b981,color:#fff
\`\`\`

### Calculation
\`\`\`
Layout Shift Score = Impact Fraction × Distance Fraction
\`\`\`
If a 50% height element moves down by 25% of the viewport, the score is \`0.50 × 0.25 = 0.125\`. Target CLS is < 0.1.`,

"frontend-12": `**Interaction to Next Paint (INP)** assesses a page's overall responsiveness to user interactions (clicks, taps, keyboard inputs) by observing the latency of all interactions during a user's visit.

### INP vs The Old Metric (FID)
While First Input Delay (FID) only measured the *delay* of the *very first* interaction, INP measures the *entire latency* (delay + processing time + presentation delay) of *all* interactions, taking the worst (or near-worst) score.

### The Interaction Pipeline

\`\`\`mermaid
graph LR
    I["User Clicks"] --> D["Input Delay<br/>(Main thread blocked?)"]
    D --> P["Processing Time<br/>(Your JS executing)"]
    P --> PR["Presentation Delay<br/>(Browser rendering frame)"]
    PR --> F["Next Paint visible"]
    style I fill:#6366f1,color:#fff
    style F fill:#10b981,color:#fff
\`\`\`

### How to Improve INP
1. **Yield to the Main Thread**: Break up long, heavy JavaScript tasks using \`setTimeout\` or \`scheduler.yield()\`.
2. **Minimize DOM size**: Large DOMs take longer to recalculate styles and layout.
3. **Avoid framework overhead**: Reduce unnecessary re-renders in React/Vue.
4. **Optimistic UI**: Provide immediate visual feedback (e.g., a spinner or toggle state) before waiting for heavy network or processing tasks.`,

"frontend-13": `**TypeScript 5.x** brought significant improvements to compilation speed, strictness, and modern JavaScript syntax support.

### Key Features
1. **Decorators (Stage 3)**: Official support for ECMAScript decorators, replacing the legacy experimental decorators. Ideal for frameworks like Angular or dependency injection setups.
2. **\`const\` Type Parameters**: 
   \`\`\`typescript
   // Before: T inferred as string
   function get<T>(arg: T) { ... } 
   // After: T inferred as literal "hello"
   function get<const T>(arg: T) { ... }
   \`\`\`
3. **\`bundler\` Module Resolution**: A new \`moduleResolution: "bundler"\` setting that aligns TS with how modern bundlers (Vite, esbuild, Webpack) actually resolve imports, handling package.json \`exports\` correctly.
4. **Performance**: Massive optimizations in memory usage and parsing speed, making tsc significantly faster.

### Impact on Frontend
These updates mean less configuration boilerplate for modern Vite/Next.js projects, safer literal type inference, and faster IDE feedback.`,

"frontend-14": `**State Management in 2026** has heavily shifted away from massive global stores (like Redux) toward specialized, decentralized solutions.

### The Modern State Management Landscape

\`\`\`mermaid
graph TB
    SM[State Management] --> S[Server State]
    SM --> C[Client/UI State]
    SM --> F[Form State]
    SM --> U[URL State]
    
    S --> TQ["TanStack Query / Apollo / SWR<br/>Handles caching, refetching, deduping"]
    C --> Z["Zustand / Jotai / Signals<br/>Lightweight, atomic, no boilerplate"]
    F --> RHF["React Hook Form / Conform<br/>Uncontrolled, performant validation"]
    U --> NU["Nuqs / Next.js Routers<br/>Query params as truth"]
    
    style TQ fill:#10b981,color:#fff
    style Z fill:#6366f1,color:#fff
\`\`\`

### Key Trends
1. **Server State is Not UI State**: 80% of what used to go in Redux was just cached API data. That is now handled entirely by tools like TanStack Query or React Server Components.
2. **Atomic / Signal-based State**: Tools like Jotai, Preact Signals, and Zustand allow for granular updates without re-rendering the entire component tree.
3. **URL as State**: Storing filter, pagination, and modal states in the URL so links are shareable.`,

"frontend-15": `**React Query (TanStack Query)** is a powerful asynchronous state management tool primarily used for data fetching, caching, synchronization, and updating server state.

### Why It's Better Than \`useEffect\` + \`useState\`

| Feature | \`useEffect\` Data Fetching | React Query |
|---------|-----------------------------|-------------|
| **Caching** | ❌ Manual/None | ✅ Automatic, time-based |
| **Deduping** | ❌ Multiple requests | ✅ Combines identical requests |
| **Background Updates**| ❌ Manual | ✅ Stale-while-revalidate |
| **Loading/Error States**| ❌ Boilerplate needed | ✅ Built-in \`isLoading\`, \`isError\` |
| **Mutations** | ❌ Manual cache invalidation | ✅ Optimistic updates & auto-refetch |

### The "Stale-While-Revalidate" Concept
When a user requests data:
1. React Query instantly serves stale data from the cache (if available).
2. It silently fetches fresh data in the background.
3. It updates the UI with the fresh data when it arrives.

This provides an incredibly snappy user experience without sacrificing data accuracy.`,

"frontend-16": `**Zustand** is a small, fast, and scalable bearbones state-management solution that uses simplified Flux principles. It has largely replaced Redux for client-side state in modern React apps.

### Zustand vs Redux

\`\`\`mermaid
graph LR
    subgraph "Redux"
        R1["Actions"] --> R2["Dispatch"]
        R2 --> R3["Reducers"]
        R3 --> R4["Provider Wrapper"]
        R4 --> R5["Store"]
    end
    subgraph "Zustand"
        Z1["Hooks"] <--> Z2["Store"]
    end
    style R4 fill:#ef4444,color:#fff
    style Z1 fill:#10b981,color:#fff
\`\`\`

### Why Developers Prefer Zustand
1. **Zero Boilerplate**: No actions, reducers, or dispatchers required. You just define state and functions to mutate it.
2. **No Provider Wrapper**: Zustand stores are hooks (\`useStore\`) that can be used anywhere, avoiding "Provider Hell" in the root component.
3. **Performance**: It uses selector functions to subscribe components to *specific* pieces of state, avoiding unnecessary re-renders.
4. **Non-React environments**: The store can be accessed and mutated outside of React components (e.g., in utility files or websockets).`,

"frontend-17": `The **Compound Components** pattern is a React design pattern where multiple components work together to form a cohesive UI, sharing implicit state behind the scenes.

### Example: \`<Select>\` Component
Instead of passing a massive configuration object:
\`\`\`tsx
// ANTI-PATTERN: Giant props object
<Select options={[{label: 'A', value: 'a'}]} onChange={...} />
\`\`\`

Compound components provide an intuitive, declarative API:
\`\`\`tsx
// COMPOUND PATTERN
<Select>
  <Select.Trigger>Choose an option</Select.Trigger>
  <Select.List>
    <Select.Option value="a">Option A</Select.Option>
    <Select.Option value="b">Option B</Select.Option>
  </Select.List>
</Select>
\`\`\`

### How It Works
Usually implemented using React Context. The parent \`<Select>\` component creates a Context Provider. The children (\`<Select.Trigger>\`, \`<Select.Option>\`) consume this context to read/update the selected value and open/close state.

### Benefits
- Highly flexible: Users can change the DOM structure, add icons, or reorder elements without changing the library's code.
- Avoids "Prop Drilling".`,

"frontend-18": `**Render Props** is a React pattern where a component receives a function returning a React element as a prop, allowing it to share logic and state without dictating the UI.

### The Pattern
\`\`\`tsx
// The component handles logic (mouse tracking)
<MouseTracker render={(mousePosition) => (
  // The consumer defines the UI
  <div>The mouse is at {mousePosition.x}, {mousePosition.y}</div>
)} />
\`\`\`

### Is it still relevant?
**Mostly No, but sometimes Yes.**
Since the introduction of Custom Hooks, the need for Render Props to share *state logic* has almost disappeared. A custom hook is much cleaner:
\`\`\`tsx
const mousePosition = useMouseTracker();
return <div>The mouse is at {mousePosition.x}, {mousePosition.y}</div>;
\`\`\`

**Modern Use Cases:**
Render props are still highly useful for **Inversion of Control** in UI components. For example, a Virtualized List component that needs to render 1000 items, but allows you to define what each item looks like:
\`\`\`tsx
<VirtualList items={data}>
  {(item) => <MyCustomRow data={item} />}
</VirtualList>
\`\`\`
`,

"frontend-19": `**Higher-Order Components (HOCs)** are functions that take a component and return a new component with injected props or added logic. They were React's original composition pattern.

### The Pattern
\`\`\`tsx
// HOC Definition
function withAuth(WrappedComponent) {
  return function EnhancedComponent(props) {
    const isAuthenticated = checkAuth();
    if (!isAuthenticated) return <Redirect to="/login" />;
    return <WrappedComponent {...props} user={user} />;
  };
}

// Usage
const SecureProfile = withAuth(ProfileComponent);
\`\`\`

### Decline in Popularity
Like Render Props, HOCs have largely been replaced by Custom Hooks.
Problems with HOCs:
1. **Prop Collision**: If two HOCs inject a prop with the same name, they overwrite each other.
2. **Wrapper Hell**: Deeply nested trees in React DevTools.
3. **Static Typing**: Extremely difficult to type correctly with TypeScript.

### Modern Equivalents
Today, we handle cross-cutting concerns using Context, Custom Hooks, or Layouts (in Next.js/Remix), making HOCs a rare sight in modern codebases.`,

"frontend-20": `**React Portals** provide a first-class way to render children into a DOM node that exists outside the DOM hierarchy of the parent component.

### The Problem it Solves
\`\`\`mermaid
graph TB
    subgraph "The Problem (CSS Contexts)"
        A["<div overflow='hidden' z-index='1'>"] --> B["<Modal>"]
        B -.->|"Cut off by overflow!<br/>Trapped by z-index!"| X["Broken UI"]
    end
    subgraph "The Solution (Portals)"
        R["React Root"] --> C["Component Tree"]
        C --> D["<Modal> logic"]
        D ==>|createPortal| DB["document.body"]
        DB --> U["UI renders safely at end of body"]
    end
    style X fill:#ef4444,color:#fff
    style U fill:#10b981,color:#fff
\`\`\`

### Implementation
\`\`\`tsx
import { createPortal } from 'react-dom';

function Modal({ children }) {
  // Logic remains in the React tree (events still bubble up in React!)
  // But DOM renders in document.body
  return createPortal(
    <div className="modal-overlay">{children}</div>,
    document.body
  );
}
\`\`\`

### Common Use Cases
- Modals and Dialogs
- Tooltips and Popovers
- Toast notifications
- Dropdown menus
Portals guarantee these elements break out of any \`overflow: hidden\` or \`z-index\` trapping from their parent containers.`
};
const data = JSON.parse(fs.readFileSync('./scratch/frontend_100.json', 'utf8'));
let c = 0;
data.forEach(q => { if (e[q.id]) { q.answer = e[q.id]; c++; } });
fs.writeFileSync('./scratch/frontend_100.json', JSON.stringify(data, null, 2));
console.log(`Enhanced ${c} questions (1-20)`);
