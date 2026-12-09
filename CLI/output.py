# renders the startup banner and results

from rich.console import Console
from rich.panel import Panel
from rich.text import Text


def print_banner(console: Console) -> None:
    console.clear()
    console.print(Panel("PLACEHOLDER", border_style="bold green"))


def print_first_result(console: Console, text: str) -> None:
    console.print(Panel(Text(text), title="first result", border_style="bold green"))


def print_second_result(console: Console, text: str) -> None:
    console.print(Panel(Text(text), title="second result", border_style="bold green"))
