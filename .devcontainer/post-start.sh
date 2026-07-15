#!/usr/bin/env bash
set -euo pipefail

if [ ! -x ".venv/bin/python" ]; then
  python -m venv .venv
fi

. .venv/bin/activate

if [ ! -f ".venv/.harmonygen-installed" ] || [ "pyproject.toml" -nt ".venv/.harmonygen-installed" ]; then
  python -m pip install --upgrade pip setuptools wheel
  python -m pip install -e ".[dev]"
  touch .venv/.harmonygen-installed
fi
