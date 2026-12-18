import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "001",
  "slug": "web-react-component-architecture",
  "title": "React Component Architecture and Composition Patterns",
  "description": "Designs maintainable React component hierarchies using compound components, slot composition, render decoupling, and strict prop boundaries to prevent prop drilling and unnecessary re-renders.",
  "category": "Frontend & Web Engineering",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Component or Feature",
      "detail": "File paths, component tree diagram, or feature specification describing the UI surface to architect."
    },
    {
      "field": "React & TypeScript Version",
      "detail": "Target React version (e.g., React 18 or 19) and whether Server Components or Client Components are used."
    },
    {
      "field": "State & Data Sources",
      "detail": "Where state originates (URL params, server cache, local UI state, or form state) and which components mutate it."
    },
    {
      "field": "Customization Requirements",
      "detail": "Known layout variants, theming hooks, accessibility roles, and extension points required by consumers."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit Responsibilities and Re-render Boundaries",
      "actions": [
        "Map the existing or planned component tree and label each node as data-fetching, stateful orchestration, or pure presentation.",
        "Identify boolean prop proliferation (e.g., isCompact, hasHeader, showFooter) and deep prop-drilling chains."
      ]
    },
    {
      "stepTitle": "Define Discriminated Prop Contracts",
      "actions": [
        "Replace mutually exclusive optional props with TypeScript discriminated unions so invalid states fail at compile time.",
        "Forward standard HTML attributes and refs cleanly using React.ComponentPropsWithoutRef or React 19 ref-as-prop patterns."
      ]
    },
    {
      "stepTitle": "Apply Compound Component and Slot Patterns",
      "actions": [
        "Break complex widgets into a Root provider plus semantic subcomponents (e.g., Tabs.List, Tabs.Trigger, Tabs.Panel).",
        "Use internal React Context with a strict custom hook guard that throws an actionable error if a subcomponent renders outside its Root."
      ]
    },
    {
      "stepTitle": "Isolate Side Effects into Custom Hooks",
      "actions": [
        "Extract event subscriptions, timers, and derived state synchronization into named custom hooks with minimal return surfaces.",
        "Ensure hooks return stable callbacks or state setters so child components can be memoized effectively when profiling warrants it."
      ]
    },
    {
      "stepTitle": "Verify Render Isolation and Accessibility",
      "actions": [
        "Profile interactions with React DevTools Profiler to confirm high-frequency state updates do not re-render unrelated subtrees.",
        "Verify keyboard navigation, focus management, and ARIA relationships across all composed subcomponents."
      ]
    }
  ],
  "rules": [
    "Prop Count Guardrail: if a component accepts more than 8-10 props or more than 3 boolean mode flags, evaluate slot or compound decomposition.",
    "Context Splitting Rule: split high-frequency changing values (e.g., activeIndex, hoverId) from stable dispatch callbacks into separate contexts.",
    "Children-as-Optimization: pass expensive static subtrees as `children` to stateful wrapper components so wrapper re-renders skip recreating child elements."
  ],
  "pitfalls": [
    "Creating components inside other components during render, which destroys DOM state and remounts subtrees on every tick.",
    "Overusing React.memo and useCallback everywhere without profiling, adding memory overhead and stale-closure bugs.",
    "Exposing raw internal state setters instead of domain-specific action handlers, leaking invariants to parent callers."
  ],
  "checklist": [
    "Refactored or newly designed component module hierarchy with clear file boundaries.",
    "Strict TypeScript prop interfaces and discriminated unions with JSDoc comments on public APIs.",
    "Unit and component tests covering compound subcomponent wiring, edge variants, and error guards.",
    "Verified zero unnecessary subtree re-renders on primary user interactions."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
