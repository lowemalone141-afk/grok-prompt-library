"""CLI:
  python -m prompt_library list [--tag code]
  python -m prompt_library show explain-code
  python -m prompt_library run brainstorm topic="Mars base" n=5
  python -m prompt_library render launch-recap mission="Starship Flight 12" facts="..."
"""
from __future__ import annotations

import argparse
import sys

from .grok import GrokClient, GrokError
from .library import Library, MissingVariables


def parse_vars(items: list[str]) -> dict[str, str]:
    out = {}
    for it in items:
        if "=" not in it:
            raise SystemExit(f"variables must be key=value, got {it!r}")
        k, v = it.split("=", 1)
        out[k] = v
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="prompt-library")
    p.add_argument("--dir", default="prompts")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("list"); s.add_argument("--tag"); s.add_argument("query", nargs="?", default="")
    s = sub.add_parser("show"); s.add_argument("name")
    for c in ("render", "run"):
        s = sub.add_parser(c); s.add_argument("name"); s.add_argument("vars", nargs="*")
    a = p.parse_args(argv)
    lib = Library(a.dir)
    if a.cmd == "list":
        for pr in lib.search(a.query, a.tag):
            print(f"{pr.name:<16} {pr.description}  [{', '.join(pr.tags)}]  vars: {', '.join(pr.variables)}")
        return 0
    pr = lib.get(a.name)
    if a.cmd == "show":
        print(f"# {pr.name}\n{pr.description}\nsystem: {pr.system}\n\n{pr.template}")
        return 0
    try:
        values = parse_vars(a.vars)
        if a.cmd == "render":
            print(pr.render(**values)); return 0
        print(GrokClient().chat(pr.messages(**values)))
    except (MissingVariables, GrokError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
