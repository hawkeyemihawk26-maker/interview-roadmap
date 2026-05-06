# Developer Master Roadmap 2026 Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a premium, high-performance "Developer Master Roadmap 2026" web app that serves as a learning and interview preparation hub for modern engineering domains.

**Architecture:** 
- **Framework:** Next.js 16 App Router for optimized rendering and server-side logic.
- **Design:** Glassmorphic dark-theme UI with smooth Framer Motion transitions.
- **Content:** Data-driven architecture using local JSON for rapid filtering and high-speed search.
- **2026 Context:** Integration of trends like Agentic Workflows, Rust Backend, and AWS Bedrock/Nova.

**Tech Stack:** 
- Next.js 16 (Turbopack, RSC, 'use cache')
- Tailwind CSS
- Framer Motion (Animations)
- Lucide React (Icons)
- TypeScript

---

### Task 1: Design Tokens & Global Styles

**Files:**
- Create: `src/styles/design-tokens.css`
- Modify: `src/app/globals.css`
- Modify: `tailwind.config.ts`

**Step 1: Define Glassmorphic Utility Classes**
```css
/* src/app/globals.css */
@layer components {
  .glass {
    @apply bg-white/5 backdrop-blur-md border border-white/10 shadow-xl;
  }
  .glass-card {
    @apply bg-white/5 backdrop-blur-lg border border-white/10 hover:border-white/20 transition-all duration-300;
  }
}
```

**Step 2: Update Tailwind Config for 2026 Aesthetics**
Add custom animations and sleek colors (Deep charcoal, Neon accents).

**Step 3: Commit**
```bash
git add .
git commit -m "feat: setup design tokens and glassmorphic styles"
```

---

### Task 2: Topic Content & Interview Data (The "Brain")

**Files:**
- Create: `src/data/roadmap-data.json`
- Create: `src/types/roadmap.ts`

**Step 1: Define TypeScript Interfaces**
```typescript
export interface Question {
  id: string;
  question: string;
  answer: string;
  difficulty: 'Easy' | 'Medium' | 'Hard';
  tags: string[];
}

export interface RoadmapSection {
  title: string;
  items: string[];
}

export interface DomainData {
  id: string;
  name: string;
  icon: string;
  foundation: RoadmapSection;
  advanced: RoadmapSection;
  interviewVault: Question[];
}
```

**Step 2: Generate Content for AI/ML, Frontend, Backend, AWS, MAANG**
Include 2026 trends (Agentic Workflows, Next.js 16, Rust Backend, Bedrock Nova).

**Step 3: Commit**
```bash
git add src/data/roadmap-data.json src/types/roadmap.ts
git commit -m "feat: generate 2026 content and data structure"
```

---

### Task 3: Core Layout & Navigation

**Files:**
- Modify: `src/app/layout.tsx`
- Create: `src/components/Navigation.tsx`

**Step 1: Implement Glassmorphic Navbar**
Include search bar and topic links.

**Step 2: Setup Root Layout**
Dark mode wrapper with smooth entrance animations.

**Step 3: Commit**
```bash
git add src/app/layout.tsx src/components/Navigation.tsx
git commit -m "feat: add core layout and glassmorphic navigation"
```

---

### Task 4: Dashboard Home Page (Topic Selection)

**Files:**
- Modify: `src/app/page.tsx`
- Create: `src/components/TopicCard.tsx`

**Step 1: Create Animated Topic Grid**
Use Framer Motion for staggered entrance of topic cards.

**Step 2: TopicCard Component**
Glassmorphic design with neon hover effects.

**Step 3: Commit**
```bash
git add src/app/page.tsx src/components/TopicCard.tsx
git commit -m "feat: implement main dashboard grid"
```

---

### Task 5: Dynamic Domain Page Architecture

**Files:**
- Create: `src/app/domain/[slug]/page.tsx`
- Create: `src/components/RoadmapSection.tsx`

**Step 1: Implement Dynamic Routes**
Fetch data based on slug. Use `'use cache'` for roadmap sections.

**Step 2: Section A & B Components**
Visual roadmap with connecting nodes or clear hierarchy.

**Step 3: Commit**
```bash
git add src/app/domain/[slug]/page.tsx
git commit -m "feat: implement dynamic domain pages"
```

---

### Task 6: Section C: Interactive Interview Vault

**Files:**
- Create: `src/components/InterviewVault.tsx`
- Create: `src/components/QuestionCard.tsx`

**Step 1: Filterable List Logic**
High-speed filtering by difficulty and search query.

**Step 2: Accordion/Flashcard UI**
Framer Motion for smooth expanding/flipping interactions.

**Step 3: Commit**
```bash
git add src/components/InterviewVault.tsx
git commit -m "feat: add interactive interview vault"
```

---

### Task 7: Global Search & Final Polish

**Files:**
- Modify: `src/components/Navigation.tsx`
- Create: `src/components/GlobalSearch.tsx`

**Step 1: Implement Cross-Topic Search**
Search results that link directly to specific questions.

**Step 2: Responsive Check & Performance Audit**
Ensure smooth 60fps animations and perfect mobile scaling.

**Step 3: Commit**
```bash
git add .
git commit -m "feat: final polish and global search integration"
```
