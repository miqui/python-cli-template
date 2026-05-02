"""Config command group — inspect the current application configuration."""

import typer
from rich.console import Console
from rich.table import Table

from cli.core.config import get_settings

console = Console()
app = typer.Typer(help="Configuration commands.")


@app.command("show")
def config_show(
    secrets: bool = typer.Option(  # noqa: ARG001
        False, "--secrets", help="Reveal secret values (use with care)."
    ),
) -> None:
    """Display the current resolved configuration."""
    settings = get_settings()

    table = Table(title="Configuration", show_lines=True)
    table.add_column("Key", style="cyan", no_wrap=True)
    table.add_column("Value", style="green")
    table.add_column("Source", style="dim")

    rows = [
        ("APP_NAME", settings.app_name, ".env / default"),
        ("APP_VERSION", settings.app_version, ".env / default"),
        ("APP_LOG_LEVEL", settings.log_level, ".env / default"),
        ("APP_DEBUG", str(settings.debug), ".env / default"),
    ]

    for key, value, source in rows:
        table.add_row(key, value, source)

    console.print(table)
