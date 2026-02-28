from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json
import os
from pathlib import Path
from typing import Any, Callable

from braze_export.inventory import BrazeObject, ObjectTypeSpec
from braze_export.utils import format_exception_details, safe_filename


ProgressCallback = Callable[[int, int, str], None]
DetailFetcher = Callable[[str], dict[str, Any]]

PAGE_HISTORY_FILE = "history.jsonl"
EXPORT_FILE_SUFFIX = "_export.json"
EXPORT_FILE_STEM_SUFFIX = "_export"
CHECKPOINT_FILE_SUFFIX = "_checkpoint.json"
DETAILS_DIR_SUFFIX = "_details"


@dataclass(frozen=True)
class ExportResult:
    total: int
    exported: int
    failed: int
    reused: int
    output_path: Path


@dataclass(frozen=True)
class TypeExportSnapshot:
    type_key: str
    total: int
    exported: int
    failed: int
    output_path: Path


def _coerce_int(value: object, default: int = 0) -> int:
    if isinstance(value, bool):
        return default
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    if isinstance(value, str):
        text = value.strip()
        if text.isdigit():
            return int(text)
    return default


def _export_file_path(export_root: Path, type_key: str) -> Path:
    return export_root / f"{type_key}{EXPORT_FILE_SUFFIX}"


def _checkpoint_file_path(export_root: Path, type_key: str) -> Path:
    return export_root / f"{type_key}{CHECKPOINT_FILE_SUFFIX}"


def _details_dir_path(export_root: Path, type_key: str) -> Path:
    return export_root / f"{type_key}{DETAILS_DIR_SUFFIX}"


def _detail_file_path(details_dir: Path, object_id: str) -> Path:
    return details_dir / f"{safe_filename(object_id)}.json"


def _type_key_from_suffix(stem: str, suffix: str) -> str:
    if stem.endswith(suffix):
        return stem[: -len(suffix)]
    return stem


def _write_json_atomic(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_suffix(path.suffix + ".tmp")
    with open(temp_path, "w", encoding="utf-8") as output_file:
        json.dump(payload, output_file, indent=2, sort_keys=True)
        output_file.write("\n")
    os.replace(temp_path, path)


def _load_checkpoint_objects(checkpoint_path: Path) -> dict[str, dict[str, Any]]:
    if not checkpoint_path.exists():
        return {}

    try:
        with open(checkpoint_path, "r", encoding="utf-8") as checkpoint_file:
            payload = json.load(checkpoint_file)
    except (OSError, json.JSONDecodeError):
        return {}

    if not isinstance(payload, dict):
        return {}

    objects = payload.get("objects")
    if not isinstance(objects, dict):
        return {}

    parsed: dict[str, dict[str, Any]] = {}
    for object_id, object_state in objects.items():
        if not isinstance(object_id, str) or not object_id:
            continue
        if not isinstance(object_state, dict):
            continue
        parsed[object_id] = object_state
    return parsed


def _load_export_objects_by_id(
    output_path: Path,
    details_dir: Path,
) -> dict[str, dict[str, Any]]:
    if not output_path.exists():
        return {}

    try:
        with open(output_path, "r", encoding="utf-8") as export_file:
            payload = json.load(export_file)
    except (OSError, json.JSONDecodeError):
        return {}

    if not isinstance(payload, dict):
        return {}

    raw_objects = payload.get("objects", [])
    if not isinstance(raw_objects, list):
        return {}

    existing: dict[str, dict[str, Any]] = {}
    for item in raw_objects:
        if not isinstance(item, dict):
            continue
        object_id = item.get("id")
        if not isinstance(object_id, str) or not object_id:
            continue

        detail_path = _detail_file_path(details_dir, object_id)
        detail_file_value = item.get("detail_file")
        if isinstance(detail_file_value, str) and detail_file_value:
            candidate = Path(detail_file_value)
            if candidate.exists():
                detail_path = candidate

        existing[object_id] = {
            "updated": item.get("updated"),
            "status": "ok" if detail_path.exists() else "failed",
            "detail_file": str(detail_path),
        }
    return existing


def load_latest_type_export_snapshots(export_root: Path) -> dict[str, TypeExportSnapshot]:
    snapshots: dict[str, TypeExportSnapshot] = {}
    if not export_root.exists() or not export_root.is_dir():
        return snapshots

    for checkpoint_path in export_root.glob(f"*{CHECKPOINT_FILE_SUFFIX}"):
        try:
            with open(checkpoint_path, "r", encoding="utf-8") as checkpoint_file:
                payload = json.load(checkpoint_file)
        except (OSError, json.JSONDecodeError):
            continue

        if not isinstance(payload, dict):
            continue

        type_key = payload.get("type_key")
        if not isinstance(type_key, str) or not type_key:
            type_key = _type_key_from_suffix(checkpoint_path.stem, "_checkpoint")

        snapshots[type_key] = TypeExportSnapshot(
            type_key=type_key,
            total=_coerce_int(payload.get("cloud_total"), default=0),
            exported=_coerce_int(payload.get("exported_total"), default=0),
            failed=_coerce_int(payload.get("failed_total"), default=0),
            output_path=_export_file_path(export_root, type_key),
        )

    for output_path in export_root.glob(f"*{EXPORT_FILE_SUFFIX}"):
        try:
            with open(output_path, "r", encoding="utf-8") as export_file:
                payload = json.load(export_file)
        except (OSError, json.JSONDecodeError):
            continue

        if not isinstance(payload, dict):
            continue

        type_key = payload.get("type_key")
        if not isinstance(type_key, str) or not type_key:
            type_key = _type_key_from_suffix(output_path.stem, EXPORT_FILE_STEM_SUFFIX)

        if type_key in snapshots:
            continue

        objects = payload.get("objects", [])
        object_count = len(objects) if isinstance(objects, list) else 0
        exported_total = _coerce_int(payload.get("exported_total"), default=-1)
        if exported_total < 0:
            exported_total = 0
            if isinstance(objects, list):
                for item in objects:
                    if isinstance(item, dict) and item.get("detail") is not None:
                        exported_total += 1
        snapshot = TypeExportSnapshot(
            type_key=type_key,
            total=_coerce_int(payload.get("cloud_total"), default=object_count),
            exported=exported_total,
            failed=_coerce_int(payload.get("failed_total"), default=0),
            output_path=output_path,
        )
        snapshots[type_key] = snapshot

    return snapshots


def append_export_history(export_root: Path, event: dict) -> None:
    export_root.mkdir(parents=True, exist_ok=True)
    record = {"ts": datetime.now(timezone.utc).isoformat(), **event}
    history_path = export_root / PAGE_HISTORY_FILE
    with open(history_path, "a", encoding="utf-8") as history_file:
        history_file.write(json.dumps(record, sort_keys=True) + "\n")


def write_json(path: Path, payload: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as output_file:
        json.dump(payload, output_file, indent=2, sort_keys=True)
        output_file.write("\n")


def export_object_collection(
    export_root: Path,
    spec: ObjectTypeSpec,
    objects: list[BrazeObject],
    detail_fetcher: DetailFetcher | None = None,
    progress_callback: ProgressCallback | None = None,
) -> ExportResult:
    export_root.mkdir(parents=True, exist_ok=True)
    output_path = _export_file_path(export_root, spec.key)
    checkpoint_path = _checkpoint_file_path(export_root, spec.key)
    details_dir = _details_dir_path(export_root, spec.key)
    details_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_objects = _load_checkpoint_objects(checkpoint_path)
    export_objects = _load_export_objects_by_id(output_path, details_dir)

    failed = 0
    reused = 0
    exported = 0
    total = len(objects)
    next_checkpoint_objects: dict[str, dict[str, Any]] = {}

    with open(output_path, "w", encoding="utf-8") as output_file:
        output_file.write("{\n")
        output_file.write(f'  "type_key": {json.dumps(spec.key)},\n')
        output_file.write(f'  "type_label": {json.dumps(spec.label)},\n')
        output_file.write(f'  "updated_at": {json.dumps(datetime.now(timezone.utc).isoformat())},\n')
        output_file.write('  "objects": [\n')

        first_record = True
        for index, obj in enumerate(objects, start=1):
            detail_path = _detail_file_path(details_dir, obj.object_id)
            previous_state = checkpoint_objects.get(obj.object_id)
            if previous_state is None:
                previous_state = export_objects.get(obj.object_id, {})

            previous_updated = previous_state.get("updated")
            previous_status = previous_state.get("status")
            can_reuse = (
                isinstance(previous_updated, str)
                and previous_updated == obj.updated
                and previous_status == "ok"
                and detail_path.exists()
            )

            error_details: str | None = None
            detail_available = False

            if can_reuse:
                reused += 1
                detail_available = True
                message = f"Skipped existing {obj.object_id}: {obj.name}"
            else:
                try:
                    detail_payload = detail_fetcher(obj.object_id) if detail_fetcher else obj.raw
                    write_json(detail_path, detail_payload)
                    detail_available = True
                    append_export_history(
                        export_root,
                        {
                            "event": "object_exported",
                            "type_key": spec.key,
                            "type_label": spec.label,
                            "object_id": obj.object_id,
                            "object_name": obj.name,
                            "path": str(detail_path),
                        },
                    )
                    message = f"Exported {obj.object_id}: {obj.name}"
                except Exception as error:
                    failed += 1
                    error_details = format_exception_details(error)
                    detail_available = detail_path.exists()
                    append_export_history(
                        export_root,
                        {
                            "event": "object_export_error",
                            "type_key": spec.key,
                            "type_label": spec.label,
                            "object_id": obj.object_id,
                            "object_name": obj.name,
                            "error": error_details,
                        },
                    )
                    message = f"Failed {obj.object_id}: {obj.name}"

            if detail_available:
                exported += 1

            record: dict[str, Any] = {
                "id": obj.object_id,
                "name": obj.name,
                "updated": obj.updated,
                "status": obj.status,
                "summary": obj.raw,
            }
            if detail_available:
                record["detail_file"] = str(detail_path)
            if error_details is not None:
                record["error"] = error_details

            if not first_record:
                output_file.write(",\n")
            output_file.write("    ")
            output_file.write(json.dumps(record, sort_keys=True))
            output_file.flush()
            first_record = False

            next_checkpoint_objects[obj.object_id] = {
                "updated": obj.updated,
                "status": "ok" if detail_available and error_details is None else "failed",
                "detail_file": str(detail_path) if detail_available else None,
                "error": error_details,
            }

            checkpoint_payload: dict[str, Any] = {
                "type_key": spec.key,
                "type_label": spec.label,
                "updated_at": datetime.now(timezone.utc).isoformat(),
                "cloud_total": total,
                "processed_total": index,
                "exported_total": exported,
                "failed_total": failed,
                "reused_total": reused,
                "objects": next_checkpoint_objects,
            }
            _write_json_atomic(checkpoint_path, checkpoint_payload)

            if progress_callback is not None:
                progress_callback(index, total, message)

        output_file.write("\n  ],\n")
        output_file.write(f'  "cloud_total": {total},\n')
        output_file.write(f'  "exported_total": {exported},\n')
        output_file.write(f'  "failed_total": {failed},\n')
        output_file.write(f'  "reused_total": {reused}\n')
        output_file.write("}\n")

    _write_json_atomic(
        checkpoint_path,
        {
            "type_key": spec.key,
            "type_label": spec.label,
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "cloud_total": total,
            "processed_total": total,
            "exported_total": exported,
            "failed_total": failed,
            "reused_total": reused,
            "objects": next_checkpoint_objects,
        },
    )

    return ExportResult(
        total=total,
        exported=exported,
        failed=failed,
        reused=reused,
        output_path=output_path,
    )
