---
name: rust-coding
description: Rust-specific coding conventions. Use when writing, adding, changing, or moving Rust code or modules (`*.rs`, `Cargo.toml`).
---

# Rust Coding

Also follow the `coding-guidelines` skill. This skill adds only Rust-specific conventions.

## Module files

Name a module's file `<name>.rs`, beside a `<name>/` directory that holds its submodules:

```
src/<name>.rs          mod <sub>;
src/<name>/<sub>.rs
```

A module with no submodules is a lone `<name>.rs` with no directory. When adding a submodule to it, create `<name>/` next to the existing file; the file stays where it is.
