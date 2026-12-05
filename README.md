# grok-prompt-library

A **prompt library you can version with git**. Prompts live as small JSON files with `{{variables}}`, defaults, tags and a system prompt. Render them locally or run them directly against xAI Grok from the CLI.

## Features

- JSON prompt files: `name`, `description`, `system`, `template`, `tags`, `defaults`
- `{{variable}}` rendering with defaults and clear "missing variable" errors
- Search by text or tag
- `render` (offline) and `run` (calls Grok) commands
- Ships with starter prompts: `explain-code`, `launch-recap`, `email-polish`, `brainstorm`

## Quick start

```bash
git clone https://github.com/lowemalone141-afk/grok-prompt-library
cd grok-prompt-library
python -m prompt_library list
python -m prompt_library render brainstorm topic="a Mars base" n=5
export XAI_API_KEY="your-key"
python -m prompt_library run launch-recap mission="Starship Flight 12" facts="booster caught; ship splashdown"
```

## Example

```text
$ python -m prompt_library list
brainstorm       Brainstorm N creative ideas about a topic  [ideas]  vars: n, topic
email-polish     Polish an email draft and keep its meaning  [writing]  vars: tone, draft
explain-code     Explain a piece of code step by step  [code]  vars: language, level, code
launch-recap     Write a hype but factual recap of a rocket launch  [space, writing]  vars: length, mission, facts
```

## Prompt file format

```json
{
  "name": "brainstorm",
  "description": "Brainstorm N creative ideas about a topic",
  "tags": ["ideas"],
  "system": "You are a creative product thinker.",
  "template": "Give me {{n}} original, concrete ideas about: {{topic}}. Number them.",
  "defaults": {"n": "10"}
}
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `XAI_API_KEY` | – | Your xAI API key from https://console.x.ai (required for Grok features) |
| `GROK_MODEL` | `grok-4` | Grok model to use |
| `XAI_BASE_URL` | `https://api.x.ai/v1` | API base URL |

## Tests

```bash
pip install -r requirements.txt
pytest
```

All network/API calls are mocked in the tests, so no API key is needed.

## Roadmap

- [ ] Prompt versions and A/B comparison
- [ ] Variables from files (`code=@main.py`)
- [ ] Export to a static HTML gallery

## License

MIT © 2026 Lowe Malone
