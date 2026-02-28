from __future__ import annotations

from dataclasses import dataclass
import json
from typing import Any

import requests


@dataclass
class BrazeApiError(RuntimeError):
    message: str
    status_code: int | None = None
    url: str | None = None
    body_excerpt: str | None = None

    def __str__(self) -> str:
        parts = [self.message]
        if self.status_code is not None:
            parts.append(f"status={self.status_code}")
        if self.url:
            parts.append(f"url={self.url}")
        if self.body_excerpt:
            parts.append(f"body={self.body_excerpt}")
        return " | ".join(parts)


@dataclass(frozen=True)
class EndpointProbe:
    endpoint: str
    status_code: int | None
    message: str
    body_excerpt: str
    request_error: str | None = None


def _mask_api_key(api_key: str) -> str:
    if not api_key:
        return "<redacted>"
    if len(api_key) <= 8:
        return f"{api_key[:2]}...{api_key[-2:]}" if len(api_key) > 4 else "***"
    return f"{api_key[:4]}...{api_key[-4:]}"


def _redact_api_key(text: str, api_key: str) -> str:
    if not text or not api_key:
        return text
    return text.replace(api_key, _mask_api_key(api_key))


def _extract_message(response_text: str) -> str:
    try:
        payload = json.loads(response_text)
    except json.JSONDecodeError:
        return ""

    if isinstance(payload, dict):
        message = payload.get("message")
        if isinstance(message, str):
            return message
    return ""


def _probe_endpoint_auth(
    endpoint: str,
    api_key: str,
    timeout_seconds: int = 10,
) -> EndpointProbe:
    normalized_endpoint = endpoint.rstrip("/")
    url = f"{normalized_endpoint}/campaigns/list"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json",
    }
    params = {"page": 0}

    try:
        response = requests.get(url, params=params, headers=headers, timeout=timeout_seconds)
    except requests.RequestException as error:
        return EndpointProbe(
            endpoint=normalized_endpoint,
            status_code=None,
            message="",
            body_excerpt="",
            request_error=str(error),
        )

    body_excerpt = " ".join(response.text.split())[:600]
    message = _extract_message(response.text)
    return EndpointProbe(
        endpoint=normalized_endpoint,
        status_code=response.status_code,
        message=message,
        body_excerpt=body_excerpt,
    )


def validate_endpoint_and_api_key(
    rest_endpoint: str,
    api_key: str,
    timeout_seconds: int = 10,
) -> None:
    configured_probe = _probe_endpoint_auth(
        endpoint=rest_endpoint,
        api_key=api_key,
        timeout_seconds=timeout_seconds,
    )
    if configured_probe.request_error is not None:
        raise ValueError(
            "Unable to reach configured BRAZE_REST_ENDPOINT.\n"
            f"Endpoint: {configured_probe.endpoint}\n"
            f"Request error: {configured_probe.request_error}"
        )

    if configured_probe.status_code is not None and configured_probe.status_code < 400:
        return

    configured_message = configured_probe.message or configured_probe.body_excerpt
    configured_message = _redact_api_key(configured_message, api_key)
    raise ValueError(
        "Unauthorized REST endpoint.\n"
        f"REST endpoint: {configured_probe.endpoint}\n"
        f"API response: {configured_probe.status_code} {configured_message}"
    )


class BrazeClient:
    def __init__(self, rest_endpoint: str, api_key: str, timeout_seconds: int = 30) -> None:
        self.rest_endpoint = rest_endpoint.rstrip("/")
        self.api_key = api_key
        self.timeout_seconds = timeout_seconds
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )

    def _get_json(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self.rest_endpoint}{path}"
        try:
            response = self.session.get(url, params=params, timeout=self.timeout_seconds)
        except requests.RequestException as error:
            raise BrazeApiError("Braze request failed", url=url) from error

        body_excerpt = _redact_api_key(" ".join(response.text.split())[:600], self.api_key)
        if response.status_code >= 400:
            raise BrazeApiError(
                "Braze API returned an error",
                status_code=response.status_code,
                url=response.url,
                body_excerpt=body_excerpt,
            )

        try:
            payload = response.json()
        except json.JSONDecodeError as error:
            raise BrazeApiError(
                "Braze API did not return JSON",
                status_code=response.status_code,
                url=response.url,
                body_excerpt=body_excerpt,
            ) from error

        if isinstance(payload, dict):
            errors = payload.get("errors")
            if errors:
                raise BrazeApiError(
                    "Braze API reported errors",
                    status_code=response.status_code,
                    url=response.url,
                    body_excerpt=_redact_api_key(str(errors)[:600], self.api_key),
                )

            message = str(payload.get("message", "")).lower()
            if message and "success" not in message:
                raw_api_message = str(payload.get("message"))
                raise BrazeApiError(
                    f"Braze API message: {_redact_api_key(raw_api_message, self.api_key)}",
                    status_code=response.status_code,
                    url=response.url,
                    body_excerpt=body_excerpt,
                )
            return payload

        raise BrazeApiError(
            "Braze API returned an unexpected payload type",
            status_code=response.status_code,
            url=response.url,
            body_excerpt=body_excerpt,
        )

    def _list_page_number(
        self,
        path: str,
        result_key: str,
        page_size_hint: int = 100,
        extra_params: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]:
        page = 0
        items: list[dict[str, Any]] = []
        while True:
            params: dict[str, Any] = {"page": page}
            if extra_params:
                params.update(extra_params)
            payload = self._get_json(path, params=params)
            batch = payload.get(result_key, [])
            if not isinstance(batch, list):
                raise BrazeApiError(f"Expected list in response key '{result_key}'")
            if not batch:
                break
            items.extend(batch)
            if len(batch) < page_size_hint:
                break
            page += 1
        return items

    def _list_offset(
        self,
        path: str,
        result_key: str,
        limit: int = 100,
        start_offset: int = 0,
    ) -> list[dict[str, Any]]:
        offset = start_offset
        items: list[dict[str, Any]] = []
        while True:
            payload = self._get_json(path, params={"limit": limit, "offset": offset})
            batch = payload.get(result_key, [])
            if not isinstance(batch, list):
                raise BrazeApiError(f"Expected list in response key '{result_key}'")
            if not batch:
                break
            items.extend(batch)
            if len(batch) < limit:
                break
            offset += len(batch)
        return items

    def list_campaigns(self) -> list[dict[str, Any]]:
        return self._list_page_number(
            "/campaigns/list",
            "campaigns",
            extra_params={"include_archived": "true"},
        )

    def get_campaign_details(self, campaign_id: str) -> dict[str, Any]:
        return self._get_json("/campaigns/details", params={"campaign_id": campaign_id})

    def list_canvases(self) -> list[dict[str, Any]]:
        return self._list_page_number(
            "/canvas/list",
            "canvases",
            extra_params={"include_archived": "true"},
        )

    def get_canvas_details(self, canvas_id: str) -> dict[str, Any]:
        return self._get_json("/canvas/details", params={"canvas_id": canvas_id})

    def list_segments(self) -> list[dict[str, Any]]:
        return self._list_page_number("/segments/list", "segments")

    def get_segment_details(self, segment_id: str) -> dict[str, Any]:
        return self._get_json("/segments/details", params={"segment_id": segment_id})

    def list_email_templates(self) -> list[dict[str, Any]]:
        return self._list_offset(
            "/templates/email/list",
            "templates",
            start_offset=1,
        )

    def get_email_template_details(self, template_id: str) -> dict[str, Any]:
        return self._get_json(
            "/templates/email/info",
            params={"email_template_id": template_id},
        )

    def list_content_blocks(self) -> list[dict[str, Any]]:
        return self._list_offset(
            "/content_blocks/list",
            "content_blocks",
            start_offset=1,
        )

    def get_content_block_details(self, content_block_id: str) -> dict[str, Any]:
        return self._get_json(
            "/content_blocks/info",
            params={"content_block_id": content_block_id},
        )

    def list_catalogs(self) -> list[dict[str, Any]]:
        payload = self._get_json("/catalogs")
        catalogs = payload.get("catalogs", [])
        if not isinstance(catalogs, list):
            raise BrazeApiError("Expected list in response key 'catalogs'")
        return catalogs
