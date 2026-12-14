# Agent Skills

A central repository of skills I use with agents like Claude Code, Codex,
Antigravity, OpenCode, Pi, etc.

## Layout

```
<skill-name>/      one directory per skill, with a SKILL.md at its root
licenses/          this repo's license and third-party licenses
scripts/
  main.py          installer: symlinks skills into each harness's skill directory
  install.sh       runs `main.py install` via uv
  uninstall.sh     runs `main.py uninstall` via uv
  md.sh            lints and formats Markdown files via rumdl (`--check` to verify only)
```

## Skill interface

Each skill directory holds:

- `SKILL.md`: the skill itself. Its frontmatter carries `name` and `description` (what any Agent
  Skills harness uses to list the skill and decide when to load it) and any harness-specific keys.
- `agents/openai.yaml`: Codex metadata. `interface.display_name` and `interface.short_description`
  label the skill in Codex's skill picker.
- Supporting files the skill links to, such as references and a `NOTICE.md` for adapted skills.

### Invocation

Every skill is either **model-invoked** (the agent may load it on its own when the description
matches, and you can still call it by name) or **user-invoked** (it runs only when you call it by
name). Model-invoked is the default.

A user-invoked skill sets both of these, and the two must stay in sync:

| Harness | Setting | Call it with |
| --- | --- | --- |
| Claude Code, Pi, OpenCode v2 | `disable-model-invocation: true` in `SKILL.md` frontmatter | `/<skill>` (Pi: `/skill:<skill>`) |
| Codex | `policy.allow_implicit_invocation: false` in `agents/openai.yaml` | `$<skill>` |

Other harnesses that don't know either key ignore it, so there the skill stays model-invoked.

## Skills

User-invoked skills are marked †.

| Skill | What it does |
| --- | --- |
| [grilling](./grilling) | Interviews you relentlessly about a plan, a round of questions at a time |
| [grill-with-docs](./grill-with-docs) † | Grilling plus domain modeling: writes the glossary and ADRs as you go |
| [domain-modeling](./domain-modeling) | Builds and sharpens a project's glossary and ADRs |
| [create-implementation-plan](./create-implementation-plan) † | Plans a feature as small, tested sub-milestones, grilling you on open decisions first |
| [coding-guidelines](./coding-guidelines) | Language-agnostic rules for API surface, structure, types, errors, docs and tests |
| [go-coding](./go-coding) | Go-specific error wrapping and test conventions, on top of coding-guidelines |
| [rust-coding](./rust-coding) | Rust-specific module layout, on top of coding-guidelines |
| [react-coding](./react-coding) | React component design, hook, comment and test conventions, on top of coding-guidelines |
| [explain-diff](./explain-diff) † | Explains your staged git changes as an HTML report, at summary, teach-me or expert depth |
| [commit-and-push](./commit-and-push) † | Stages all changes, commits them with a brief message and pushes to `origin main` |

## Install

```sh
scripts/install.sh                     # all skills
scripts/install.sh grilling            # just some
scripts/install.sh --force grilling    # replace an existing copy not from this repo
scripts/uninstall.sh                   # remove all (only symlinks into this repo)
```

The scripts need [uv](https://docs.astral.sh/uv/), which fetches the Python
version pinned in `.python-version` if it isn't already installed.

Skills are symlinked, so `git pull` updates them in place. By default they go
into `~/.claude/skills` (Claude Code) and `~/.agents/skills` (Codex, OpenCode,
Pi and other Agent Skills harnesses). Set `AGENT_SKILLS_DIRS` to a
colon-separated list of directories to change that. `licenses/` is linked
alongside them so each skill's `NOTICE.md` links keep working once installed;
it is removed when the last skill from this repo is uninstalled.

## License

[MIT](./LICENSE), Copyright (c) 2026 Suvanjan Mukherjee.

## Attribution

`grilling`, `grill-with-docs` and `domain-modeling` are adapted from
[mattpocock/skills](https://github.com/mattpocock/skills), starting from commit
[`bbadaa6`](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18),
Copyright (c) 2026 Matt Pocock, used under the
[MIT License](./licenses/mattpocock-skills.txt). Each of those skills has a
`NOTICE.md` that links to both licenses.

`explain-diff` is adapted from
[Chris-Graffagnino/explain-diff](https://github.com/Chris-Graffagnino/explain-diff), starting from
commit
[`fec8132`](https://github.com/Chris-Graffagnino/explain-diff/tree/fec813246040e43108d1c7206b97454ee4c4a201),
Copyright (c) 2026 Chris Graffagnino, used under the
[MIT License](./licenses/chris-graffagnino-explain-diff.txt). It has a `NOTICE.md` that links to
both licenses.
