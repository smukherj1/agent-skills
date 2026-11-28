"""Install or uninstall skills by symlinking them into each harness's skill
directory, so a `git pull` keeps them up to date.

Usage:
  scripts/main.py install [--force] [skill ...]
  scripts/main.py uninstall [skill ...]

With no skill names, acts on every skill in the repo. The licenses/ directory
is always linked alongside the skills, because each skill's NOTICE.md links to
../licenses/; it is removed once no skill from this repo is left installed.

Skill directories default to ~/.claude/skills (Claude Code) and
~/.agents/skills (Codex, OpenCode, Pi and other Agent Skills harnesses).
"""

import argparse
import io
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LICENSES = "licenses"
DEFAULT_DESTS = ["~/.claude/skills", "~/.agents/skills"]


def destinations() -> list[Path]:
  return [Path(d).expanduser() for d in DEFAULT_DESTS if d]


def all_skills() -> list[str]:
  """Every top-level directory with a SKILL.md is a skill."""
  return sorted(p.parent.name for p in REPO.glob("*/SKILL.md"))


def select_skills(names: list[str]) -> list[str]:
  if not names:
    return all_skills()
  missing = [n for n in names if not (REPO / n / "SKILL.md").is_file()]
  if missing:
    sys.exit(
        f"error: no skill named {', '.join(map(repr, missing))} in {REPO}")
  return names


def is_our_link(target: Path, name: str) -> bool:
  """True when target is a symlink pointing at this repo's entry `name`."""
  return target.is_symlink() and target.resolve() == (REPO / name).resolve()


def exists(target: Path) -> bool:
  return target.exists() or target.is_symlink()


def remove(target: Path) -> None:
  if target.is_dir() and not target.is_symlink():
    shutil.rmtree(target)
  else:
    target.unlink()


def install(skills: list[str], force: bool) -> int:
  status = 0
  for dest in destinations():
    dest.mkdir(parents=True, exist_ok=True)
    for name in [LICENSES, *skills]:
      target = dest / name
      source = REPO / name
      if is_our_link(target, name):
        print(f"ok      {target}")
        continue
      if exists(target):
        if not force:
          print(
              f"skip    {target} (already exists; use --force to replace)",
              file=sys.stderr,
          )
          status = 1
          continue
        remove(target)
      target.symlink_to(source)
      print(f"linked  {target} -> {source}")
  return status


def uninstall(skills: list[str]) -> int:
  for dest in destinations():
    for name in skills:
      target = dest / name
      if is_our_link(target, name):
        target.unlink()
        print(f"removed {target}")
      elif exists(target):
        print(f"skip    {target} (not installed from this repo)",
              file=sys.stderr)

    # Remove the licenses link once no skill from this repo is left using it.
    still_installed = any(is_our_link(dest / n, n) for n in all_skills())
    licenses = dest / LICENSES
    if not still_installed and is_our_link(licenses, LICENSES):
      licenses.unlink()
      print(f"removed {licenses}")
  return 0


def main() -> int:
  # Keep stdout and stderr lines in order when output is piped.
  if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(line_buffering=True)
  parser = argparse.ArgumentParser(
      description=
      "Symlink this repo's skills into each harness's skill directory.")
  commands = parser.add_subparsers(dest="command", required=True)

  p_install = commands.add_parser("install", help="link skills (default: all)")
  p_install.add_argument(
      "--force",
      action="store_true",
      help="replace an existing entry that isn't a link into this repo",
  )
  p_install.add_argument("skills", nargs="*", metavar="skill")

  p_uninstall = commands.add_parser(
      "uninstall", help="remove links into this repo (default: all)")
  p_uninstall.add_argument("skills", nargs="*", metavar="skill")

  args = parser.parse_args()
  skills = select_skills(args.skills)
  if args.command == "install":
    return install(skills, args.force)
  return uninstall(skills)


if __name__ == "__main__":
  sys.exit(main())
