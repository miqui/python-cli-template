# python-cli-template

A production-ready Python CLI template built with typer, rich, structlog, and pydantic-settings. Clone this to bootstrap new CLI projects with the full stack already wired up.

## Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) >= 0.11.7
- Docker (for image builds)

## Installation

```bash
uv sync
```

## Running locally

```bash
# Show help
uv run python -m cli.main --help

# Greet a single person
uv run python -m cli.main greet hello Alice

# Greet with options
uv run python -m cli.main greet hello Alice --loud --count 3 --style panel

# Greet multiple people
uv run python -m cli.main greet many Alice Bob Carol

# Show resolved config
uv run python -m cli.main config show

# Check version
uv run python -m cli.main --version
```

## Docker

```bash
# Build image
docker build -t python-cli-template:latest .

# Multi-platform build
docker buildx build --platform linux/amd64,linux/arm64 -t python-cli-template:latest .

# Run
docker run --rm python-cli-template:latest greet hello World
docker run --rm python-cli-template:latest --help
```

## Environment variables

| Variable         | Description              | Required | Default                  |
|------------------|--------------------------|----------|--------------------------|
| APP_NAME         | Application display name | No       | `python-cli-template`    |
| APP_VERSION      | Application version      | No       | `0.1.0`                  |
| APP_LOG_LEVEL    | Logging level            | No       | `INFO`                   |
| APP_DEBUG        | Enable debug mode        | No       | `false`                  |
| APP_JSON_LOGS    | Emit JSON structured logs| No       | `false`                  |

Copy `.env.example` to `.env` for local overrides.

## Project structure

```
python-cli-template/
  cli/
    main.py              Entry point; global flags (--version, --log-level)
    commands/
      greet.py           greet hello / greet many — demo commands
      config.py          config show — inspect resolved settings
    core/
      config.py          pydantic-settings Settings + get_settings()
      logging.py         structlog setup (console or JSON, always to stderr)
      errors.py          abort() / warn() helpers
  tests/
    test_greet.py        Unit tests for greet commands
    test_config.py       Unit tests for config + settings
  .github/
    workflows/
      ci.yml             Test → lint → type-check → build & push image
  Dockerfile             Multi-stage hardened build
  .dockerignore
  .env.example
  pyproject.toml
```

## Commands

```
python-cli-template --help
python-cli-template --version

python-cli-template greet hello NAME [--count N] [--loud] [--style plain|panel|table]
python-cli-template greet many  NAME [NAME ...]  [--loud]

python-cli-template config show [--secrets]
```

## Running tests

```bash
uvx pytest
uvx pytest -v              # verbose
uvx pytest --tb=short -q   # compact (CI style)
```

## CI/CD

GitHub Actions workflow at `.github/workflows/ci.yml`:

- Runs on every push and PR to `main`
- Matrix tests on Python 3.11 and 3.12
- Lints with ruff, type-checks with mypy
- Builds a multi-platform Docker image (`linux/amd64`, `linux/arm64`)
- Pushes to GHCR only on merges to `main`; PRs build but do not push
