from __future__ import annotations

from typing import Any

from dify_plugin import ToolProvider


class TheFaceReportProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # Public read-only REST API; no credentials required.
        return None
