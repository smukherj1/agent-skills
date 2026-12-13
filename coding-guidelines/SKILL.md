---
name: coding-guidelines
description: Language-agnostic guidelines for writing maintainable code, covering public API surface, structure, types, errors, documentation, and tests. Use when writing, changing, or reviewing code. Do not use when writing code snippets within documents.
---

# Coding Guidelines

## Public API

- Keep functions, methods, types, variables and constants private unless another module needs them.
- Minimize the public API surface of a module to simplify dependencies.
- Maximize the depth of functionality, i.e., minimal API that provides a lot of functionality vs
  shallow and lots of API that each provide minimal functionality.

## Structure

### File Structure

- Put all file level constants and variables in a contiguous block at the top. Sequence: public
  constants, private constants, public variables, private variables.
- Keep one contiguous public API (types and functions) section at the top of each source file,
  followed by private implementation items; do not resume public declarations after private ones.
- Once an invariant has been verified in a public API, avoid re-verifying it in deeper helpers or
  later non-public methods unless these helpers are used in another public API code path that
  doesn't check the invariant.

### Functions

- Use comments to document functions as follows:
  - What the function does.
  - Each input argument, its type and the expected value / constraints.
  - The returned result(s) and what they contain. Explain how they relate to the input if
    applicable.
  - Any side effects.
  - Possible errors.
- Aim for a function to have a single responsibility. Delegate to helpers if a function does
  multiple things.
- Prefer returning early at the top of the function for edge conditions.
- Avoid nesting multiple levels of if/else or other control flow checks. Prefer returning or
  delegating the nested control flow to a function. Also avoid more than one level of nesting within
  a loop wherever possible.
- Similarly, audit functions longer than 50 lines and prefer breaking them into helper functions.
- Extract branches that form distinct workflows or obscure control flow.
- Avoid abstractions (types or helper functions) that are only used in a single place unless it's to
  shorten a function body, loop or conditional (if/else/switch) below 10s of lines.

## Types, Configuration, and Data

- Represent closed sets with enums or domain types, not strings.
- Minimize the number of public types, enums and constants.
- Document the purpose and members/variants of every type and enum.
- Document the purpose of every constant and module level variable.
- Name shared limits and defaults as module level constants with comments documenting their purpose.
- Validate configuration at construction; make invalid states unrepresentable when feasible.
- Prefer reusing types when introducing new ones. Consider if refactoring out common elements into a
  shared type is possible.

## Errors

- Audit every error propagation site (returned errors, throws, rejections). Always add context on
  what was being attempted.
- NEVER propagate an error without additional context.
- Construct formatted or allocated context lazily.
- Preserve structured errors; when converting errors, map them to identifier-bearing error types or
  variants rather than flattening them to strings.

## Documentation

- Comment _all_ methods, types, fields, RPC methods, database tables and columns, and requests.
- For functions, comments should include inputs, outputs, errors, preconditions, and side effects.
- Comment all edge cases and non-trivial logic like early returns in functions or branch conditions.
- Use plain language suitable for explaining to a junior engineer whose first language is not
  English.

## Tests

- Test behavior through the module's or type's public API, including boundary conditions and failure
  modes; do not couple tests to private call structure.
- Use integration tests across process, network, filesystem, or service boundaries.
- Use comments in every test to describe:
  - The setup, i.e., what components are initialized with what data or state such as open files,
    database connections, etc.
  - Whether we expect to succeed or error and why.
  - Which methods are called and which side effects or post-conditions are verified.
- Almost _always_ avoid probing internal state in tests. Probing internal state should be the
  exception, with a comment documenting why the condition being tested is critical enough to the
  overall system to warrant it.
