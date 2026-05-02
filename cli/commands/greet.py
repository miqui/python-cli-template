"""Greet command group — demonstrates arguments, options, and rich output."""

from enum import StrEnum
from typing import Annotated

import structlog
import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from cli.core.errors import abort

logger = structlog.get_logger(__name__)
console = Console()

app = typer.Typer(help="Greeting commands.")


class Style(StrEnum):
    plain = "plain"
    panel = "panel"
    table = "table"


@app.command("hello")
def greet_hello(
    name: Annotated[str, typer.Argument(help="Name of the person to greet.")],
    count: Annotated[
        int,
        typer.Option("--count", "-c", min=1, max=100, help="How many times to greet."),
    ] = 1,
    loud: Annotated[
        bool,
        typer.Option("--loud", "-l", help="Shout the greeting."),
    ] = False,
    style: Annotated[
        Style,
        typer.Option("--style", "-s", help="Output style."),
    ] = Style.plain,
) -> None:
    """Greet a person by name."""
    if not name.strip():
        abort("Name cannot be blank.")

    message = f"Hello, {name}!"
    if loud:
        message = message.upper()

    logger.info("greeting", name=name, count=count, loud=loud, style=style.value)

    for i in range(count):
        if style == Style.panel:
            console.print(
                Panel(message, title=f"Greeting {i + 1}/{count}", expand=False)
            )
        elif style == Style.table:
            table = Table(show_header=False, box=None, padding=(0, 1))
            table.add_column("", style="bold cyan")
            table.add_column("")
            table.add_row("To:", name)
            table.add_row("Message:", message)
            console.print(table)
        else:
            console.print(message)


@app.command("many")
def greet_many(
    names: Annotated[list[str], typer.Argument(help="Names to greet.")],
    loud: Annotated[
        bool,
        typer.Option("--loud", "-l", help="Shout the greetings."),
    ] = False,
) -> None:
    """Greet multiple people at once."""
    if not names:
        abort("Provide at least one name.")

    logger.info("greeting_many", count=len(names))

    table = Table(title="Greetings", show_lines=True)
    table.add_column("#", style="dim", width=4)
    table.add_column("Name", style="cyan")
    table.add_column("Message", style="green")

    for i, name in enumerate(names, start=1):
        msg = f"Hello, {name}!"
        if loud:
            msg = msg.upper()
        table.add_row(str(i), name, msg)

    console.print(table)
