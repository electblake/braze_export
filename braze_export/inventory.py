from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha1
from typing import Any


@dataclass(frozen=True)
class ObjectTypeSpec:
    key: str
    label: str
    list_method: str
    detail_method: str | None
    id_fields: tuple[str, ...]
    name_fields: tuple[str, ...]
    updated_fields: tuple[str, ...]
    status_fields: tuple[str, ...]


@dataclass(frozen=True)
class BrazeObject:
    object_id: str
    name: str
    updated: str
    status: str
    raw: dict[str, Any]


OBJECT_TYPE_SPECS: list[ObjectTypeSpec] = [
    ObjectTypeSpec(
        key="campaigns",
        label="Campaigns",
        list_method="list_campaigns",
        detail_method="get_campaign_details",
        id_fields=("id", "campaign_id", "api_campaign_id"),
        name_fields=("name", "title"),
        updated_fields=("updated_at", "last_edited", "edited_at", "created_at"),
        status_fields=("status", "state", "draft"),
    ),
    ObjectTypeSpec(
        key="canvases",
        label="Canvases",
        list_method="list_canvases",
        detail_method="get_canvas_details",
        id_fields=("id", "canvas_id", "api_canvas_id"),
        name_fields=("name", "title"),
        updated_fields=("updated_at", "last_edited", "edited_at", "created_at"),
        status_fields=("status", "state", "draft"),
    ),
    ObjectTypeSpec(
        key="segments",
        label="Segments",
        list_method="list_segments",
        detail_method="get_segment_details",
        id_fields=("id", "segment_id"),
        name_fields=("name", "description"),
        updated_fields=("updated_at", "last_edited", "edited_at", "created_at"),
        status_fields=("status", "state"),
    ),
    ObjectTypeSpec(
        key="email_templates",
        label="Email Templates",
        list_method="list_email_templates",
        detail_method="get_email_template_details",
        id_fields=("id", "email_template_id", "template_id"),
        name_fields=("name", "template_name", "email_template_name", "subject"),
        updated_fields=("updated_at", "last_edited", "edited_at", "created_at"),
        status_fields=("status", "state"),
    ),
    ObjectTypeSpec(
        key="content_blocks",
        label="Content Blocks",
        list_method="list_content_blocks",
        detail_method="get_content_block_details",
        id_fields=("id", "content_block_id"),
        name_fields=("name", "content_block_name", "description"),
        updated_fields=("updated_at", "last_edited", "edited_at", "created_at"),
        status_fields=("status", "state"),
    ),
    ObjectTypeSpec(
        key="catalogs",
        label="Catalogs",
        list_method="list_catalogs",
        detail_method=None,
        id_fields=("id", "name", "catalog_name"),
        name_fields=("name", "catalog_name"),
        updated_fields=("updated_at", "last_edited", "edited_at", "created_at"),
        status_fields=("status", "state"),
    ),
]

OBJECT_TYPE_MAP = {spec.key: spec for spec in OBJECT_TYPE_SPECS}


def _first_string_value(data: dict[str, Any], keys: tuple[str, ...]) -> str | None:
    for key in keys:
        value = data.get(key)
        if value is None:
            continue
        if isinstance(value, str):
            stripped = value.strip()
            if stripped:
                return stripped
            continue
        if isinstance(value, bool):
            return "true" if value else "false"
        if isinstance(value, (int, float)):
            return str(value)
        if isinstance(value, list):
            if not value:
                continue
            return ", ".join(str(item) for item in value[:4])
        if isinstance(value, dict):
            if not value:
                continue
            return str(value)
        return str(value)
    return None


def normalize_objects(spec: ObjectTypeSpec, items: list[dict[str, Any]]) -> list[BrazeObject]:
    normalized: list[BrazeObject] = []
    for item in items:
        object_id = _first_string_value(item, spec.id_fields)
        if object_id is None:
            digest = sha1(str(item).encode("utf-8")).hexdigest()[:12]
            object_id = f"unknown-{digest}"

        name = _first_string_value(item, spec.name_fields) or "<unnamed>"
        updated = _first_string_value(item, spec.updated_fields) or "-"
        status = _first_string_value(item, spec.status_fields) or "-"

        normalized.append(
            BrazeObject(
                object_id=object_id,
                name=name,
                updated=updated,
                status=status,
                raw=item,
            )
        )

    return sorted(normalized, key=lambda obj: (obj.name.lower(), obj.object_id.lower()))
