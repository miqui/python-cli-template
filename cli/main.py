"""Entry point for the python-cli-template CLI."""

from typing import Annotated

import typer
from rich.console import Console

from cli.commands import config, greet
from cli.core.config import get_settings
from cli.core.logging import configure_logging

console = Console()

app = typer.Typer(
    name="python-cli-template",
    help="A production-ready CLI template — replace with your app description.",
    add_completion=True,
    no_args_is_help=True,
    pretty_exceptions_enable=True,
    pretty_exceptions_show_locals=False,
)

# Register sub-command groups
app.add_typer(greet.app, name="greet")
app.add_typer(config.app, name="config")


def _version_callback(value: bool) -> None:
    if value:
        settings = get_settings()
        ver = settings.app_version
        console.print(f"[bold]{settings.app_name}[/bold] version [green]{ver}[/green]")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool | None,
        typer.Option(
            "--version",
            "-V",
            callback=_version_callback,
            is_eager=True,
            help="Show version and exit.",
        ),
    ] = None,
    log_level: Annotated[
        str,
        typer.Option(
            "--log-level",
            envvar="APP_LOG_LEVEL",
            help="Override log level (DEBUG|INFO|WARNING|ERROR).",
        ),
    ] = "INFO",
    json_logs: Annotated[
        bool,
        typer.Option(
            "--json-logs",
            envvar="APP_JSON_LOGS",
            help="Emit logs as JSON (useful in CI / log aggregators).",
        ),
    ] = False,
) -> None:
    """python-cli-template — global flags available on every sub-command."""
    configure_logging(level=log_level, json=json_logs)
