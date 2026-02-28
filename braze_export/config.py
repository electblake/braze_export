from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
from urllib.parse import urlparse


BRAZE_API_KEY_ENV = "BRAZE_API_KEY"
BRAZE_REST_ENDPOINT_ENV = "BRAZE_REST_ENDPOINT"
BRAZE_EXPORT_DIR_ENV = "BRAZE_EXPORT_DIR"


@dataclass(frozen=True)
class BrazeConfig:
    rest_endpoint: str
    api_key: str
    export_dir: Path


def normalize_rest_endpoint(value: str) -> str:
    candidate = value.strip()
    if not candidate:
        raise ValueError("Braze REST endpoint is empty")

    if "://" not in candidate:
        candidate = f"https://{candidate}"

    parsed = urlparse(candidate)
    if not parsed.scheme or not parsed.netloc:
        raise ValueError(
            "BRAZE_REST_ENDPOINT is invalid. Expected a host like rest.iad-03.braze.com"
        )

    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"}:
        raise ValueError("BRAZE_REST_ENDPOINT must use http or https")

    normalized = f"{scheme}://{parsed.netloc}".rstrip("/")
    return normalized


def load_config_from_env() -> BrazeConfig:
    rest_endpoint = os.getenv(BRAZE_REST_ENDPOINT_ENV, "").strip()
    api_key = os.getenv(BRAZE_API_KEY_ENV, "").strip()
    export_dir_value = os.getenv(BRAZE_EXPORT_DIR_ENV, "exports").strip()

    missing: list[str] = []
    if not rest_endpoint:
        missing.append(BRAZE_REST_ENDPOINT_ENV)
    if not api_key:
        missing.append(BRAZE_API_KEY_ENV)

    if missing:
        missing_list = ", ".join(missing)
        raise ValueError(
            f"Missing required environment variables: {missing_list}\n"
            f"Set `{BRAZE_REST_ENDPOINT_ENV}` to your Braze REST endpoint "
            "(for example: https://rest.iad-03.braze.com) and set "
            f"`{BRAZE_API_KEY_ENV}` to a REST API key with read permissions."
        )

    return BrazeConfig(
        rest_endpoint=normalize_rest_endpoint(rest_endpoint),
        api_key=api_key,
        export_dir=Path(export_dir_value),
    )
