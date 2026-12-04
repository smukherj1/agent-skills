---
name: create-implementation-plan
description: Write the implementation plan for a feature as a sequence of small sub-milestones, each with its API changes and tests. Use when the user asks to plan how to implement a feature, milestone or roadmap item before writing the code.
disable-model-invocation: true
argument-hint: <feature description, or a pointer to it, e.g. a roadmap milestone>
---

# Create an implementation plan

Write an implementation plan document for the feature the user gives, alongside the project's
existing plans and following their layout. Read whatever the user points to, then the design docs
for each component the feature touches.

## Sub-milestones

Split the plan into sub-milestones done in sequence. Each is a small increment: one functionality
added to one component, or one thin slice through several.

Write each sub-milestone tersely, with:

- **APIs:** each new or changed public API, per component, with its behavior if new or the change if
  changed. Shape them by the Public API rules of the `coding-guidelines` skill.
- **Tests:** the cases, each tagged unit, integration or e2e, picked by the rules below.

If the project has spec docs, the last sub-milestone updates them: list each spec doc the feature
changes and what changes in it, so the spec matches the implemented behavior.

## Test levels

- **Integration** is the default: exercise the component against its real dependencies, with
  failures injected through fakes or mocks.
- **Unit** for logic encapsulated in one component, or when the setup cost of real dependencies and
  seed data is too high.
- **E2E** for the happy path only. Cover unhappy paths at the integration or unit level.

What each case tests follows the Tests rules of the `coding-guidelines` skill. When the right level
for a case is unclear, list it as a question for the grilling session.

## Grilling

Before writing the plan, use the `grilling` skill to put every open decision (test levels you're
unsure of, API shapes, scope) to the user. The plan is ready to write when no question remains
open.
