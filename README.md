# React Component Architecture and Composition Patterns (Kiến trúc Component React và Mẫu Composition)

> **Category / Danh mục:** Frontend & Web Engineering | **Repository:** `vbc-official/web-react-component-architecture` | **License:** MIT

- **EN:** Designs maintainable React component hierarchies using compound components, slot composition, render decoupling, and strict prop boundaries to prevent prop drilling and unnecessary re-renders.
- **VI:** **Kiến trúc Component React và Mẫu Composition** - Thiết kế hệ thống component React dễ bảo trì bằng compound components, slot composition, tách biệt render và ranh giới props chặt chẽ để tránh prop drilling và re-render thừa.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **React Component Architecture and Composition Patterns** (**Kiến trúc Component React và Mẫu Composition**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Refactoring monolithic React components that exceed 250 lines or mix data fetching, business rules, and presentation.
- Building reusable UI primitives such as modals, tabs, data grids, or multi-step wizards with flexible consumer customization.
- Resolving deep prop drilling across three or more component layers without introducing premature global state.
- Standardizing component APIs across a growing React codebase to enforce predictable composition and memoization boundaries.

**Sample Prompts (EN / VI):**
- *"Use `web-react-component-architecture` to execute React Component Architecture and Composition Patterns for my current project."*
- *"Áp dụng skill `web-react-component-architecture` (Kiến trúc Component React và Mẫu Composition) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for React Component Architecture and Composition Patterns."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Composition over configuration: prefer children, named slots, and compound subcomponents over boolean explosion props.
- Colocate state as close as possible to the consumers that read it; lift state only when sibling synchronization is required.
- Separate pure presentational components from stateful containers, custom hooks, and side-effect boundaries.
- Keep prop interfaces narrow, explicit, and discriminated when mutually exclusive variants exist.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Component or Feature** | File paths, component tree diagram, or feature specification describing the UI surface to architect. |
| **React & TypeScript Version** | Target React version (e.g., React 18 or 19) and whether Server Components or Client Components are used. |
| **State & Data Sources** | Where state originates (URL params, server cache, local UI state, or form state) and which components mutate it. |
| **Customization Requirements** | Known layout variants, theming hooks, accessibility roles, and extension points required by consumers. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Component or Feature": "<File paths, component tree diagram, or feature s>",
  "React & TypeScript Version": "<Target React version (e.g., React 18 or 19) and >",
  "State & Data Sources": "<Where state originates (URL params, server cache>",
  "Customization Requirements": "<Known layout variants, theming hooks, accessibil>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Audit Responsibilities and Re-render Boundaries
  - Map the existing or planned component tree and label each node as data-fetching, stateful orchestration, or pure presentation.
  - Identify boolean prop proliferation (e.g., isCompact, hasHeader, showFooter) and deep prop-drilling chains.

### Step 2: Define Discriminated Prop Contracts
  - Replace mutually exclusive optional props with TypeScript discriminated unions so invalid states fail at compile time.
  - Forward standard HTML attributes and refs cleanly using React.ComponentPropsWithoutRef or React 19 ref-as-prop patterns.

### Step 3: Apply Compound Component and Slot Patterns
  - Break complex widgets into a Root provider plus semantic subcomponents (e.g., Tabs.List, Tabs.Trigger, Tabs.Panel).
  - Use internal React Context with a strict custom hook guard that throws an actionable error if a subcomponent renders outside its Root.

### Step 4: Isolate Side Effects into Custom Hooks
  - Extract event subscriptions, timers, and derived state synchronization into named custom hooks with minimal return surfaces.
  - Ensure hooks return stable callbacks or state setters so child components can be memoized effectively when profiling warrants it.

### Step 5: Verify Render Isolation and Accessibility
  - Profile interactions with React DevTools Profiler to confirm high-frequency state updates do not re-render unrelated subtrees.
  - Verify keyboard navigation, focus management, and ARIA relationships across all composed subcomponents.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Prop Count Guardrail: if a component accepts more than 8-10 props or more than 3 boolean mode flags, evaluate slot or compound decomposition.
- Context Splitting Rule: split high-frequency changing values (e.g., activeIndex, hoverId) from stable dispatch callbacks into separate contexts.
- Children-as-Optimization: pass expensive static subtrees as `children` to stateful wrapper components so wrapper re-renders skip recreating child elements.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Creating components inside other components during render, which destroys DOM state and remounts subtrees on every tick.
- [!] Overusing React.memo and useCallback everywhere without profiling, adding memory overhead and stale-closure bugs.
- [!] Exposing raw internal state setters instead of domain-specific action handlers, leaking invariants to parent callers.

### Verification Checklist
- [ ] Refactored or newly designed component module hierarchy with clear file boundaries.
- [ ] Strict TypeScript prop interfaces and discriminated unions with JSDoc comments on public APIs.
- [ ] Unit and component tests covering compound subcomponent wiring, edge variants, and error guards.
- [ ] Verified zero unnecessary subtree re-renders on primary user interactions.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/web-react-component-architecture.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\web-react-component-architecture` (Windows) or `~/.gemini/config/plugins/web-react-component-architecture` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/web-react-component-architecture/` into `.agents/skills/web-react-component-architecture` or `.claude/skills/web-react-component-architecture`.

### Repository Layout / Cấu trúc tệp
```text
web-react-component-architecture/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/web-react-component-architecture/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
