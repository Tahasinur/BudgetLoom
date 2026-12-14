"""Environment settings, with the pre-rename FINSIGHT_* names still honoured."""

from __future__ import annotations

import os


def env_setting(name: str) -> str:
    """BUDGETLOOM_<name>, else the legacy FINSIGHT_<name>, stripped; empty string when neither is set."""
    value = os.environ.get(f"BUDGETLOOM_{name}", "").strip()
    return value or os.environ.get(f"FINSIGHT_{name}", "").strip()
