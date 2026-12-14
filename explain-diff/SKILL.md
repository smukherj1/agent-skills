---
name: explain-diff
description: Explains the staged git changes as a self-contained HTML report at one of three depths: summary (quick triage), teach-me (teaching walkthrough for someone new to the code), or expert (dense analysis with a review-focus map of likely bugs, regressions, and design problems). Use when the user asks to "explain the diff", "explain my staged changes", "what does this change do", or "walk me through these changes" before committing. Do NOT use for verified bug-hunting or review verdicts; hand off to a dedicated code-review pass for that.
disable-model-invocation: true
---

# Explain Diff

Build a genuine understanding of the **staged** changes, then explain them at the depth the reader
needs, as an HTML report. The explanation serves two audiences at once: a human trying to understand
what changed and why, and a reviewer deciding where to focus attention to catch bugs, regressions,
and design problems.

This skill **explains and directs attention**. It does not produce verified bug findings: when a
risk callout deserves confirmation, recommend a dedicated code-review pass as the follow-up.

## Step 0: Help

If the arguments are exactly `help`, `--help`, `-h`, or `?`, print the help block below verbatim and
stop. Do not read files, do not gather a diff.

```
explain-diff: explain your staged git changes as an HTML report

Usage: /explain-diff [mode]

Modes:
  summary   (default) Quick orientation: what changed, why, what behavior
            moved, and where the risk concentrates.
  teach-me  Teaching walkthrough for developers new to the codebase or
            domain: background, intuition with toy examples, a guided
            code tour, and a 5-question interactive quiz.
  expert    Dense expert analysis: intent and approach, invariants added
            and removed, cross-file impact, and a ranked review-focus map.

Only staged changes (`git diff --cached`) are explained. The report is
written to /tmp/YYYY-MM-DD-explanation-<slug>.html.
```

## Step 1: Parse arguments

If the first token is `summary`, `teach-me`, or `expert`, that is the mode. Otherwise default to
`summary`. Ignore any other arguments and say that only staged changes are supported.

## Step 2: Acquire the staged diff

Run `git diff --cached --stat` and `git diff --cached`. Only staged changes are in scope: do not
fold in unstaged or untracked changes, but if there are any, mention in one line that they were left
out.

If the staged diff is empty, say so (and mention any unstaged changes that could be staged) and
stop. Do not invent an explanation.

There is no commit message yet, so stated intent comes only from the conversation (what the user
said they were doing). Without that, all intent is inferred and must be marked as such.

## Step 3: Build understanding (all modes, before writing anything)

Do the investigation first; the writing is only as good as this step.

1. **Read every hunk, then the full enclosing function or class** for each hunk. Behavior often
   lives in the unchanged lines around a change. Read the staged version of a file
   (`git show :<path>`) when it differs from the working tree.
2. **Separate stated intent from inferred intent.**
3. **Explore the surrounding system**: the modules the change touches, callers of changed symbols,
   the tests that cover this area, and any config or schema the change depends on. For teach-me
   mode, go broader: you'll need to explain the neighborhood, not just the change.
4. **Run the analysis lenses** in [ANALYSIS-LENSES.md](./ANALYSIS-LENSES.md). These produce the raw
   material for the risk callouts in every mode.
5. **Group the hunks into themes**: a handful of narrative units ordered by importance, not by file
   path. A theme is something like "switch the cache key to include the tenant id," not "changes to
   cache.py."

Scale the depth to the diff: a 10-line change needs minutes of this, not an expedition. For very
large diffs (roughly 2,000+ changed lines), work theme-by-theme, say explicitly that you are
summarizing at theme level, and offer to zoom into any theme on request. Leave lockfiles and
generated or vendored files out of the narrative, and note that you did.

## Step 4: Write the HTML report

Read [REPORT-FORMAT.md](./REPORT-FORMAT.md) before writing: it owns the content of each mode and the
HTML spec. Write the report to `/tmp/YYYY-MM-DD-explanation-<slug>.html` with today's actual date
and a short kebab-case slug of the change title.

Then reply in the terminal with the file path and a few lines: the change title, one sentence of
what it does, and the top watch-out (or "Nothing notable to watch for"). Do not repeat the whole
report in the terminal.

## Honesty rules

- **Never present a suspicion as a confirmed bug.** Risk callouts are attention pointers. When one
  looks serious, say so and recommend a dedicated code-review pass to verify it.
- **Distinguish stated intent from inferred intent.** "You said…" vs "This appears to be…".
- **Don't invent content to fill sections.** Empty "Behavior changes" or "Watch out for" sections
  should say "None": a reader who learns to trust that will move faster.
- **Quote real code.** Every claim about what the code does should survive the reader opening the
  file at the cited line.
