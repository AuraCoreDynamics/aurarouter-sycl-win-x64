"""Hardware diagnostics for aurarouter-sycl-win-x64."""

import sys
from pathlib import Path
from typing import Any


def run_diagnostic() -> dict[str, Any]:
    """Report platform compatibility and binary availability."""
    bin_dir = Path(__file__).parent / "bin" / "win-x64"
    return {
        "available": sys.platform == "win32" and (bin_dir / "llama-server.exe").exists(),
        "platform": sys.platform,
    }

