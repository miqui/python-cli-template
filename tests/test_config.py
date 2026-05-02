"""Tests for config commands and settings."""

from unittest.mock import patch

from typer.testing import CliRunner

from cli.core.config import Settings, get_settings
from cli.main import app

runner = CliRunner()


def _fake_settings() -> Settings:
    return Settings(
        app_name="test-app",
        app_version="9.9.9",
        log_level="DEBUG",
        debug=True,
    )


def test_config_show() -> None:
    with patch("cli.commands.config.get_settings", return_value=_fake_settings()):
        result = runner.invoke(app, ["config", "show"])
    assert result.exit_code == 0
    assert "test-app" in result.output
    assert "9.9.9" in result.output


def test_version_flag() -> None:
    with patch("cli.main.get_settings", return_value=_fake_settings()):
        result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "9.9.9" in result.output


def test_settings_defaults() -> None:
    settings = Settings()
    assert settings.app_name == "python-cli-template"
    assert settings.log_level == "INFO"
    assert settings.debug is False


def test_get_settings_returns_settings() -> None:
    get_settings.cache_clear()
    settings = get_settings()
    assert isinstance(settings, Settings)
