# app templates

<p align="left">
  <img src="https://img.shields.io/badge/Rich-CLI-00D26A?style=flat-square" alt="rich" />
  <img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square" alt="license" />
</p>

a collection of python app templates. the CLI template uses rich for an interactive menu and result panels.

## quick start

from the project root, install rich and run the CLI template.

```bash
python -m pip install rich
python CLI/main.py
```

choose `first` and enter `hello` to see it in the `first result` panel. choose `quit` to exit.

## behavior

- `first` and `second` echo the entered text in their respective result panels.
- pressing enter at the action prompt selects `first`. after displaying a result, the template returns to the menu.

## AI calls

[`functions/ai_calls.py`](functions/ai_calls.py) provides Ollama and OpenAI calls that validate model JSON against `OutputSchema`. `temperature` is required for both calls.

install the dependencies and run either example from the project root.

```bash
python -m pip install -r requirements.txt
```

start Ollama and install the example model with `ollama pull qwen3.5:4b`.

```python
from functions.ai_calls import call_ollama

result = call_ollama(
    model_name="qwen3.5:4b",
    system_prompt='summarize the input as a JSON object with a "summary" string.',
    user_prompt="the CLI echoes the entered text.",
    temperature=0.4,
)
print(result.summary)
```

for OpenAI, set `OPENAI_API_KEY` and set `OPENAI_MODEL` to a model that supports JSON mode and `temperature`.

```python
from os import environ

from functions.ai_calls import call_openai

result = call_openai(
    provider_url="https://api.openai.com/v1",
    api_key=environ["OPENAI_API_KEY"],
    model_name=environ["OPENAI_MODEL"],
    system_prompt='summarize the input as a JSON object with a "summary" string.',
    user_prompt="the CLI echoes the entered text.",
    temperature=0.3,
)
print(result.summary)
```

when you change `OutputSchema`, update `system_prompt` to describe the same fields.

## structure

- [`CLI/main.py`](CLI/main.py) reads input and routes menu actions to their handlers.
- [`CLI/logic.py`](CLI/logic.py) contains `first_action` and `second_action`. replace their bodies with your app's processing rules.
- [`CLI/output.py`](CLI/output.py) renders the startup banner and result panels.
- [`CLI/data.py`](CLI/data.py) is reserved for shared constants and dictionaries.

## plans

- [ ] add a starter template for a web app in [`WEB/`](WEB/README.md).
- [ ] add a starter template for a telegram bot in [`telegram/`](telegram/README.md).

[MIT license](LICENSE)
