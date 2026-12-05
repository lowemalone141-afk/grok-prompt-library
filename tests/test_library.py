from pathlib import Path

import pytest

from prompt_library.__main__ import main
from prompt_library.library import Library, MissingVariables, Prompt

ROOT = Path(__file__).resolve().parents[1]


def test_variables_order_unique():
    p = Prompt("x", "{{a}} {{b}} {{a}}")
    assert p.variables == ["a", "b"]


def test_render_with_defaults():
    p = Prompt("x", "Hi {{name}}, level {{level}}", defaults={"level": "pro"})
    assert p.render(name="Lowe") == "Hi Lowe, level pro"


def test_missing_variable():
    with pytest.raises(MissingVariables):
        Prompt("x", "{{a}}").render()


def test_messages_have_system():
    msgs = Prompt("x", "{{a}}", system="sys").messages(a="1")
    assert msgs[0] == {"role": "system", "content": "sys"}


def test_bundled_library_loads():
    lib = Library(ROOT / "prompts")
    assert {"explain-code", "launch-recap", "email-polish", "brainstorm"} <= set(lib.prompts)
    assert lib.search(tag="space")[0].name == "launch-recap"


def test_add_and_reload(tmp_path):
    lib = Library(tmp_path)
    lib.add(Prompt("haiku", "Write a haiku about {{topic}}", tags=["fun"]))
    assert Library(tmp_path).get("haiku").variables == ["topic"]


def test_cli_render(capsys):
    assert main(["--dir", str(ROOT / "prompts"), "render", "brainstorm", "topic=Mars"]) == 0
    assert "10 original" in capsys.readouterr().out
