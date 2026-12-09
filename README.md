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

## structure

- [`CLI/main.py`](CLI/main.py) reads input and routes menu actions to their handlers.
- [`CLI/logic.py`](CLI/logic.py) contains `first_action` and `second_action`. replace their bodies with your app's processing rules.
- [`CLI/output.py`](CLI/output.py) renders the startup banner and result panels.
- [`CLI/data.py`](CLI/data.py) is reserved for shared constants and dictionaries.

## plans

- [ ] add a starter template for a web app in [`WEB/`](WEB/README.md).
- [ ] add a starter template for a telegram bot in [`telegram/`](telegram/README.md).

[MIT license](LICENSE)
