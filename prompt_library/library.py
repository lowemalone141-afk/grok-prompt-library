"""Versionable prompt templates stored as JSON files, with {{variable}} rendering."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

VAR_RE = re.compile(r"\{\{\s*(\w+)\s*\}\}")


class MissingVariables(ValueError):
    pass


@dataclass
class Prompt:
    name: str
    template: str
    description: str = ""
    system: str = ""
    tags: list[str] = field(default_factory=list)
    defaults: dict[str, str] = field(default_factory=dict)

    @property
    def variables(self) -> list[str]:
        seen: list[str] = []
        for v in VAR_RE.findall(self.template):
            if v not in seen:
                seen.append(v)
        return seen

    def render(self, **values: str) -> str:
        merged = {**self.defaults, **{k: str(v) for k, v in values.items()}}
        missing = [v for v in self.variables if v not in merged]
        if missing:
            raise MissingVariables(f"missing variables for '{self.name}': {', '.join(missing)}")
        return VAR_RE.sub(lambda m: merged[m.group(1)], self.template)

    def messages(self, **values: str) -> list[dict[str, str]]:
        msgs = [{"role": "system", "content": self.system}] if self.system else []
        return msgs + [{"role": "user", "content": self.render(**values)}]


class Library:
    def __init__(self, directory: str | Path = "prompts") -> None:
        self.directory = Path(directory)
        self.prompts: dict[str, Prompt] = {}
        if self.directory.exists():
            for f in sorted(self.directory.glob("*.json")):
                data = json.loads(f.read_text(encoding="utf-8"))
                self.prompts[data["name"]] = Prompt(**data)

    def get(self, name: str) -> Prompt:
        if name not in self.prompts:
            raise KeyError(f"no prompt named '{name}'. Available: {', '.join(sorted(self.prompts))}")
        return self.prompts[name]

    def search(self, text: str = "", tag: str | None = None) -> list[Prompt]:
        t = text.lower()
        return [p for p in self.prompts.values()
                if (not tag or tag in p.tags) and (t in p.name.lower() or t in p.description.lower())]

    def add(self, prompt: Prompt) -> Path:
        self.directory.mkdir(parents=True, exist_ok=True)
        path = self.directory / f"{prompt.name}.json"
        path.write_text(json.dumps(prompt.__dict__, indent=2, ensure_ascii=False), encoding="utf-8")
        self.prompts[prompt.name] = prompt
        return path
