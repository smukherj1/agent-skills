---
name: go-coding
description: Go-specific conventions for error wrapping and tests. Use when writing, adding, modifying or reviewing Go source files (`*.go`), including `_test.go` files. Do not use when writing non-Go files (e.g. markdown docs) that merely contain Go snippets.
---

# Go Conventions

Also follow the `coding-guidelines` skill. This skill only adds the Go-specific details.

## Errors

Wrap errors with `fmt.Errorf` and `%w`. Write the context as a lowercase gerund phrase that
describes what the failed line was trying to do, without "error" or "failed to". Name the entity
involved when the caller's context doesn't already.

```go
if err := foo(); err != nil {
    return fmt.Errorf("starting foo: %w", err)
}

if err := validate(u); err != nil {
    return fmt.Errorf("validating user %s: %w", u.ID, err)
}
```

`%w` on a gRPC status keeps its code but puts `rpc error: code = ...` in the message clients see.
Build a new status from the original's code and message instead.

## Tests

- Strongly prefer tests named `Test<ExportedMethod>`, where `<ExportedMethod>` is the exported type
  and/or exported method (on the exported type or a standalone function) being tested, with
  table-driven cases within it. Cover error cases in the same table where possible; fall back to a
  dedicated `Test<ExportedMethod>_errors` for error cases that are more complex.

- Use standalone `Test<Scenario>` functions only for complex multi-step setup and edge case errors.
  Avoid these unless testing a really critical edge case, as they are difficult to follow.
