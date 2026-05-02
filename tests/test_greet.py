"""Tests for the greet command group."""

from typer.testing import CliRunner

from cli.main import app

runner = CliRunner()


def test_greet_hello_basic() -> None:
    result = runner.invoke(app, ["greet", "hello", "Alice"])
    assert result.exit_code == 0
    assert "Hello, Alice!" in result.output


def test_greet_hello_loud() -> None:
    result = runner.invoke(app, ["greet", "hello", "Alice", "--loud"])
    assert result.exit_code == 0
    assert "HELLO, ALICE!" in result.output


def test_greet_hello_count() -> None:
    result = runner.invoke(app, ["greet", "hello", "Bob", "--count", "3"])
    assert result.exit_code == 0
    assert result.output.count("Hello, Bob!") == 3


def test_greet_hello_style_panel() -> None:
    result = runner.invoke(app, ["greet", "hello", "Carol", "--style", "panel"])
    assert result.exit_code == 0
    assert "Carol" in result.output


def test_greet_hello_style_table() -> None:
    result = runner.invoke(app, ["greet", "hello", "Dave", "--style", "table"])
    assert result.exit_code == 0
    assert "Dave" in result.output


def test_greet_hello_blank_name_exits() -> None:
    result = runner.invoke(app, ["greet", "hello", "   "])
    assert result.exit_code != 0


def test_greet_many_basic() -> None:
    result = runner.invoke(app, ["greet", "many", "Alice", "Bob", "Carol"])
    assert result.exit_code == 0
    assert "Alice" in result.output
    assert "Bob" in result.output
    assert "Carol" in result.output


def test_greet_many_loud() -> None:
    result = runner.invoke(app, ["greet", "many", "Alice", "--loud"])
    assert result.exit_code == 0
    assert "HELLO, ALICE!" in result.output
