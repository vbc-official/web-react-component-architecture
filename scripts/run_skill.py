#!/usr/bin/env python3
"""Python runner and input validator for web-react-component-architecture."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
