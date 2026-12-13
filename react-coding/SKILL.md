---
name: react-coding
description: React-specific conventions for component design, hooks, comments and tests. Use when designing a React UI or writing, changing, or reviewing React components, hooks or their tests (`*.jsx`, `*.tsx`). Do not use for non-React files that merely contain React snippets.
---

# React Coding

Also follow the `coding-guidelines` skill. This skill adds only React-specific conventions.

## Components

- Split the UI by user-visible features; each component owns one feature end to end.
- Prefer deep components: little API (props), much user-visible behavior. A component with many
  props or much state but a small body or little behavior is too shallow; merge it into its parent
  or move more of the feature into it.
- More than 3-4 state or lifecycle hooks (`useState`, `useReducer`, `useEffect`, ...) or a large
  body means the component is too complex. Fix it by:
  - combining related state into one state type, `useReducer`, or a custom hook that owns the whole
    behavior;
  - splitting the component along user-visible features.

## Comments

- Each component: what the user can see or do with it, and where it sits in the UI.
- Each state and hook: which UI behavior it drives.
- Each edge-case branch (loading, empty, error, disabled, early return): what the user sees and why.

## Tests

- Test only the public API: render with props, act as a user would (roles, labels, text, clicks,
  typing), assert on what is rendered or on callbacks. Never inspect internal state, hooks or child
  props.
- Start each test case with a comment on the user-visible scenario it exercises.
