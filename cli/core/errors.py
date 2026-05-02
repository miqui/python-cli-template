"""Centralised error handling utilities."""

import typer
from rich.console import Console

_err_console = Console(stderr=True)


def abort(message: str, exit_code: int = 1) -> None:
    """Print a formatted error to stderr and exit.

    Args:
        message: Human-readable error description.
        exit_code: Process exit code (default 1).
    """
    _err_console.print(f"[bold red]Error:[/bold red] {message}")
    raise typer.Exit(code=exit_code)


def warn(message: str) -> None:
    """Print a formatted warning to stderr (does not exit).

    Args:
        message: Human-readable warning description.
    """
    _err_console.print(f"[bold yellow]Warning:[/bold yellow] {message}")
