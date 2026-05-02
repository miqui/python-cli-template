# syntax=docker/dockerfile:1

# ── builder stage ─────────────────────────────────────────────────────────────
FROM python:3.11.13-slim-bookworm AS builder

# UV_LINK_MODE=copy is required: uv defaults to hardlinks, which cannot cross
# filesystem boundaries when COPY --from transfers the venv to the runtime stage.
ENV PYTHONDONTWRITEBYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

# Pin uv version — floating :latest breaks reproducibility.
COPY --from=ghcr.io/astral-sh/uv:0.11.7 /uv /usr/local/bin/uv

# Copy only dependency manifests first to maximise layer cache hits.
# This layer only invalidates when deps change, not when source changes.
COPY pyproject.toml uv.lock ./

# Install into a virtual env inside the image.
# --compile-bytecode pre-compiles .pyc files at build time → faster cold starts.
RUN uv sync --frozen --no-dev --compile-bytecode

# ── runtime stage ─────────────────────────────────────────────────────────────
FROM python:3.11.13-slim-bookworm AS runtime

WORKDIR /app

# Harden: remove setuid/setgid bits from system binaries.
RUN find / -xdev \( -perm -4000 -o -perm -2000 \) -exec chmod ug-s {} + 2>/dev/null || true

# Harden: drop unused packages to shrink attack surface.
# DL3009 — cache cleared in same layer.
RUN apt-get update \
    && apt-get purge -y --auto-remove wget curl 2>/dev/null || true \
    && rm -rf /var/lib/apt/lists/*

# Explicit UID/GID avoids collisions with host UIDs and satisfies most scanners.
RUN addgroup --gid 1001 appgroup && \
    adduser --disabled-password --gecos "" --uid 1001 --gid 1001 appuser

# Copy venv and source; --chown so appuser owns both before USER is switched.
COPY --from=builder --chown=appuser:appgroup /app/.venv ./.venv
COPY --chown=appuser:appgroup cli/ ./cli/

# PYTHONUNBUFFERED=1 ensures output streams to Docker's log collector immediately.
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# OCI standard labels for registry traceability.
LABEL org.opencontainers.image.base.name="python:3.11.13-slim-bookworm" \
      org.opencontainers.image.source="https://github.com/miqui/python-cli-template" \
      org.opencontainers.image.title="python-cli-template" \
      org.opencontainers.image.description="Production-ready CLI template"

USER appuser

# CLI entrypoint — default shows help; override CMD at runtime for specific commands.
# Example: docker run --rm python-cli-template:latest greet hello World
ENTRYPOINT ["python", "-m", "cli.main"]
CMD ["--help"]
