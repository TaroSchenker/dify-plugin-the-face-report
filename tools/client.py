from __future__ import annotations

from typing import Any

import requests

API_BASE = "https://thefacereport.com/api/v1"
VALID_SHAPES = ("oval", "round", "square", "heart", "diamond", "oblong")
USER_AGENT = "dify-plugin-the-face-report/0.1.0 (+https://thefacereport.com/developers)"
TIMEOUT = (5, 15)


class FaceReportApiError(Exception):
    """Raised when input validation or the upstream HTTPS call fails."""


def normalize_shape(raw: Any) -> str:
    shape = str(raw or "").strip().lower()
    if shape not in VALID_SHAPES:
        allowed = ", ".join(VALID_SHAPES)
        raise FaceReportApiError(f"Invalid face shape '{shape}'. Choose one of: {allowed}.")
    return shape


def fetch_face_shape_styles(raw_shape: Any) -> dict[str, Any]:
    shape = normalize_shape(raw_shape)
    try:
        resp = requests.get(
            f"{API_BASE}/face-shape-styles",
            params={"shape": shape},
            headers={"Accept": "application/json", "User-Agent": USER_AGENT},
            timeout=TIMEOUT,
        )
    except requests.RequestException as exc:
        raise FaceReportApiError(f"Could not reach thefacereport.com: {exc}") from exc

    if not resp.ok:
        raise FaceReportApiError(f"The Face Report API returned HTTP {resp.status_code}.")
    data = resp.json()
    if not isinstance(data, dict):
        raise FaceReportApiError("Unexpected response format from face-shape-styles endpoint.")
    return data


def fetch_face_shape_stats() -> dict[str, Any]:
    try:
        resp = requests.get(
            f"{API_BASE}/face-shape-stats",
            headers={"Accept": "application/json", "User-Agent": USER_AGENT},
            timeout=TIMEOUT,
        )
    except requests.RequestException as exc:
        raise FaceReportApiError(f"Could not reach thefacereport.com: {exc}") from exc

    if not resp.ok:
        raise FaceReportApiError(f"The Face Report API returned HTTP {resp.status_code}.")
    data = resp.json()
    if not isinstance(data, dict):
        raise FaceReportApiError("Unexpected response format from face-shape-stats endpoint.")
    return data
