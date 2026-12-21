"""Ghostscript (gs) binary distribution."""

from __future__ import annotations

import os
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

__all__ = ["gs_path", "run", "version"]


def gs_path() -> Path:
    """Return the absolute path to the bundled gs binary."""
    return Path(__file__).parent / "bin" / "gs"


def version() -> str:
    """Return the Ghostscript version string."""
    return subprocess.check_output([str(gs_path()), "--version"], text=True).strip()


def run(
    args: Sequence[str | os.PathLike[str]],
    *,
    check: bool = False,
    **kwargs: Any,
) -> subprocess.CompletedProcess[Any]:
    """Run gs with the given arguments.

    Accepts the same keyword arguments as subprocess.run.
    """
    return subprocess.run([str(gs_path()), *args], check=check, **kwargs)


def _main() -> None:
    """Console script entry point — replaces the process with gs."""
    os.execv(str(gs_path()), [str(gs_path()), *sys.argv[1:]])
