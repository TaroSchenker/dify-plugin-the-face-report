from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import FaceReportApiError, fetch_face_shape_stats


class GetFaceShapeStatsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            data = fetch_face_shape_stats()
        except FaceReportApiError as exc:
            yield self.create_text_message(f"Error: {exc}")
            return

        shapes = data.get("shapes") or []
        lines = ["The Face Report — Aggregate Face Shape Distribution:"]
        for row in shapes:
            lines.append(f"- {row.get('label', row.get('shape'))}: {row.get('percent')}% ({row.get('analyses'):,} analyses)")
        lines.append("Source: https://thefacereport.com/developers")
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
