"""Exec uvicorn with the env-configured port and worker count.

Distroless has no shell, so the old `sh -c ... ${STIRLING_ENGINE_PORT}` command
cannot expand. This launcher preserves the STIRLING_ENGINE_PORT /
STIRLING_ENGINE_WORKERS contract and then replaces itself with the venv's
uvicorn entrypoint.
"""

import os
import sys

UVICORN = "/app/engine/.venv/bin/uvicorn"
ARGS = [
    UVICORN,
    "stirling.api.app:app",
    "--host",
    "0.0.0.0",
    "--port",
    os.environ.get("STIRLING_ENGINE_PORT", "5001"),
    "--workers",
    os.environ.get("STIRLING_ENGINE_WORKERS", "4"),
]

if __name__ == "__main__":
    os.execv(UVICORN, ARGS)
