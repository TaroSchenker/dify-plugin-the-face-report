from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import FaceReportApiError, fetch_face_shape_styles


class GetFaceShapeStylesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            data = fetch_face_shape_styles(tool_parameters.get("shape"))
        except FaceReportApiError as exc:
            yield self.create_text_message(f"Error: {exc}")
            return

        label = data.get("label") or data.get("shape") or "Unknown"
        desc = data.get("description") or ""
        eyewear = data.get("eyewear") or {}
        best_frames = ", ".join(eyewear.get("best") or [])
        avoid_frames = ", ".join(eyewear.get("avoid") or [])
        guide = data.get("guide") or "https://thefacereport.com/tools/face-shape"

        summary = (
            f"Face Shape: {label}\n"
            f"Overview: {desc}\n"
            f"Best Eyewear Frames: {best_frames}\n"
            f"Frames to Avoid: {avoid_frames}\n"
            f"Guide: {guide}"
        )
        yield self.create_json_message(data)
        yield self.create_text_message(summary)
