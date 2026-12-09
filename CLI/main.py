# reads input and routes each action to logic and output

from logic import first_action, second_action
from output import print_banner, print_first_result, print_second_result
from rich.console import Console
from rich.prompt import Prompt

console = Console()


def handle_first() -> None:
    text = Prompt.ask("text", console=console)
    result = first_action(text)
    print_first_result(console, result)


def handle_second() -> None:
    text = Prompt.ask("text", console=console)
    result = second_action(text)
    print_second_result(console, result)


def main() -> None:
    print_banner(console)
    actions = {
        "first": handle_first,
        "second": handle_second,
    }

    while True:
        action = Prompt.ask(
            "[bold green]choose action[/]",
            console=console,
            choices=[*actions, "quit"],
            default="first",
        )
        if action == "quit":
            console.print("[red]quit[/]")
            return

        try:
            actions[action]()
        except EOFError:
            raise
        except Exception as error:  # noqa: BLE001
            console.print(str(error), style="red", markup=False, highlight=False)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        console.print()
