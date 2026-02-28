from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from textwrap import dedent
from typing import Any

from rich.markup import escape
from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Container, Horizontal
from textual.screen import Screen
from textual.theme import Theme
from textual.widgets import (
    DataTable,
    Footer,
    Header,
    Label,
    ProgressBar,
    Static,
)

from braze_export.api import BrazeClient
from braze_export.exporter import (
    export_object_collection,
    load_latest_type_export_snapshots,
)
from braze_export.inventory import (
    BrazeObject,
    OBJECT_TYPE_SPECS,
    ObjectTypeSpec,
    normalize_objects,
)
from braze_export.utils import format_exception_details

LOADING_ASCII_ART = dedent(
    """
           @@@@@@@@@@@@@
        @@@@@@       @@@@@@
      @@@@  @@@@@@       @@@@
    @@@@       @@@         @@@@
   @@@@        @@@          @@@@
   @@@        @@@@@@@@@      @@@
   @@@        @@@    @@@     @@@
   @@@       @@@@    @@@     @@@
   @@@@     @@@@@   @@@@    @@@@
    @@@@@@@@@@ @@@@@@@     @@@@
   @@@@               @@@@
     @@@@@        @@@@@@
        @@@@@@@@@@@@@
"""
).strip("\n")

THEME_PREFS_FILENAME = ".textual_prefs.json"

BRAZE_EXPORT_RECOMMENDED_THEME = Theme(
    name="braze_export",
    primary="#7C4DFF",
    secondary="#9B6BFF",
    accent="#C792EA",
    foreground="#E9E2FF",
    background="#1A142E",
    surface="#221A3D",
    panel="#2B2150",
    success="#9AE6B4",
    warning="#F6E05E",
    error="#FC8181",
    dark=True,
    variables={
        "footer-key-foreground": "#C792EA",
        "block-cursor-background": "#7C4DFF",
    },
)


class LabeledProgress(Horizontal):
    DEFAULT_CSS = """
    LabeledProgress {
        width: 100%;
        height: auto;
    }
    LabeledProgress > .labeled_progress_message {
        width: 2fr;
        min-width: 18;
        margin-right: 1;
    }
    LabeledProgress > .labeled_progress_bar {
        width: 1fr;
    }
    """

    def __init__(
        self,
        message: str,
        *,
        total: int | None = 1,
        progress: int = 0,
        id: str | None = None,
    ) -> None:
        super().__init__(id=id)
        self._message = message
        self._total = total
        self._progress = progress

    def compose(self) -> ComposeResult:
        yield Label(self._message, classes="labeled_progress_message")
        yield ProgressBar(
            total=self._total,
            show_percentage=False,
            show_eta=False,
            classes="labeled_progress_bar",
        )

    def on_mount(self) -> None:
        self.set_progress(self._message, total=self._total, progress=self._progress)

    def set_progress(
        self, message: str, *, total: int | None = None, progress: int = 0
    ) -> None:
        self._message = message
        self._total = total
        self._progress = progress
        if not self.is_mounted:
            return
        self.query_one(".labeled_progress_message", Label).update(message)
        self.query_one(".labeled_progress_bar", ProgressBar).update(
            total=total, progress=progress
        )


class PreloadScreen(Screen[None]):
    CSS = """
    PreloadScreen {
        align: center middle;
        background: $surface;
    }
    #preload_panel {
        width: 100%;
        max-width: 100%;
        height: 100%;
        background: $surface;
        padding: 2 3;
    }
    #preload_columns {
        width: 100%;
        height: auto;
    }
    #preload_art_column {
        width: 2fr;
        height: auto;
        content-align: center middle;
        margin-right: 2;
    }
    #preload_modal_column {
        width: 3fr;
        min-width: 46;
        height: auto;
        content-align: center middle;
    }
    #preload_progress {
        width: 100%;
        margin-bottom: 0;
    }
    #preload_ascii {
        width: 100%;
        text-align: left;
        color: $primary;
        margin-top: 0;
    }
    """

    def __init__(self) -> None:
        super().__init__()
        self._preload_pending_text = "Loading workspace data"
        self._preload_pending_total: int | None = None
        self._preload_pending_progress = 0

    def compose(self) -> ComposeResult:
        with Container(id="preload_panel"):
            with Horizontal(id="preload_columns"):
                with Container(id="preload_art_column"):
                    yield Static(LOADING_ASCII_ART, id="preload_ascii")
                with Container(id="preload_modal_column"):
                    yield LabeledProgress(
                        "Loading workspace data",
                        total=None,
                        progress=0,
                        id="preload_progress",
                    )

    def on_mount(self) -> None:
        self.update_progress(
            self._preload_pending_text,
            total=self._preload_pending_total,
            progress=self._preload_pending_progress,
        )

    def update_progress(
        self, message: str, total: int | None = None, progress: int = 0
    ) -> None:
        self._preload_pending_text = message
        self._preload_pending_total = total
        self._preload_pending_progress = progress
        if not self.is_mounted:
            return
        self.query_one("#preload_progress", LabeledProgress).set_progress(
            message,
            total=total,
            progress=progress,
        )


class BrazeWorkspaceApp(App):
    CSS = """
    Screen {
        layout: vertical;
    }
    Header {
        display: none;
    }
    #body {
        height: 1fr;
        padding: 1 2;
        display: none;
        align: center middle;
    }
    #main_layout {
        width: auto;
        height: auto;
    }
    #export_section {
        width: auto;
        max-width: 100%;
        height: auto;
        border: round $panel;
        padding: 1;
    }
    #export_layout {
        width: auto;
        height: auto;
    }
    #export_runtime_status {
        width: 48;
        margin-bottom: 1;
        text-align: center;
    }
    #export_table_wrap {
        width: auto;
        height: auto;
        content-align: center top;
    }
    #export_queue_table {
        width: auto;
        height: auto;
    }
    """

    BINDINGS = [
        Binding("r", "refresh", "Refresh"),
        Binding("a", "export_all", "Export All"),
        Binding("m", "export_missing", "Export Missing"),
        Binding("f", "export_failed", "Retry Failed"),
        Binding("z", "zip_exports", "Zip Exports"),
        Binding("t", "recommended_theme", "Purple Theme"),
        Binding("ctrl+p", "command_palette", "Palette"),
        Binding("q", "exit_app", "Quit"),
    ]

    def __init__(self, client: BrazeClient, export_dir: Path) -> None:
        super().__init__()
        self.client = client
        self.export_dir = export_dir
        self.theme_prefs_path = self.export_dir / THEME_PREFS_FILENAME
        self.preload_screen = PreloadScreen()
        self.mode = "export"
        self.loading = False
        self.preloading = True
        self.type_rows: list[dict[str, Any]] = []
        self.object_cache: dict[str, list[BrazeObject]] = {}
        self.export_selected_type_key: str | None = None
        self.latest_status_message = "idle"
        self.latest_archive_path: Path | None = None
        self.last_data_refresh = "-"
        saved_theme = self._load_saved_theme_name()
        if saved_theme and saved_theme in self.available_themes:
            self.theme = saved_theme

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Container(id="body"):
            with Container(id="main_layout"):
                with Container(id="export_section"):
                    with Container(id="export_layout"):
                        yield Label("Status: idle", id="export_runtime_status")
                        with Container(id="export_table_wrap"):
                            yield DataTable(id="export_queue_table")
        yield Footer(show_command_palette=True)

    def on_mount(self) -> None:
        self.register_theme(BRAZE_EXPORT_RECOMMENDED_THEME)
        saved_theme = self._load_saved_theme_name()
        if saved_theme is None:
            self.theme = BRAZE_EXPORT_RECOMMENDED_THEME.name
        elif saved_theme == BRAZE_EXPORT_RECOMMENDED_THEME.name:
            self.theme = BRAZE_EXPORT_RECOMMENDED_THEME.name

        export_queue_table = self.query_one("#export_queue_table", DataTable)
        export_queue_table.cursor_type = "row"
        export_queue_table.zebra_stripes = True
        export_queue_table.add_column("Type", width=16)
        export_queue_table.add_column("Pages", width=7)
        export_queue_table.add_column("Exported", width=9)
        export_queue_table.add_column("Err", width=4)
        export_queue_table.add_column("Percent", width=7)
        export_section = self.query_one("#export_section", Container)
        export_section.border_title = "braze_export"
        export_section.styles.border_title_align = "center"
        self.query_one("#body", Container).display = False
        self.query_one(Header).display = False
        self.query_one(Footer).display = False
        self.push_screen(self.preload_screen)
        self._refresh_export_widgets()
        self._set_loading("Loading object counts...")
        self.run_worker(self._load_types_worker, thread=True, exclusive=True)

    def _set_loading(
        self, message: str, total: int | None = None, progress: int = 0
    ) -> None:
        self.loading = True
        if self.preloading:
            self.preload_screen.update_progress(message, total=total, progress=progress)
            return
        self.latest_status_message = message
        self.latest_archive_path = None
        try:
            self.query_one("#export_queue_table", DataTable).loading = True
            self._render_status_line()
        except Exception:
            pass
        self._refresh_export_widgets()

    def _set_ready(self) -> None:
        self.loading = False
        try:
            self.query_one("#export_queue_table", DataTable).loading = False
        except Exception:
            pass
        if self.preloading:
            self.preloading = False
            if self.screen is self.preload_screen:
                self.pop_screen()
            self.query_one("#body", Container).display = True
            self.query_one(Header).display = True
            self.query_one(Footer).display = True
        self._refresh_export_widgets()

    def _load_saved_theme_name(self) -> str | None:
        if not self.theme_prefs_path.exists():
            return None
        try:
            payload = json.loads(self.theme_prefs_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None
        if not isinstance(payload, dict):
            return None
        theme_name = payload.get("theme")
        if not isinstance(theme_name, str):
            return None
        cleaned = theme_name.strip()
        return cleaned or None

    def _save_theme_name(self, theme_name: str) -> None:
        if not theme_name:
            return
        payload: dict[str, object] = {
            "theme": theme_name,
            "updated_at": datetime.now().isoformat(),
        }
        try:
            if self.theme_prefs_path.exists():
                current = json.loads(self.theme_prefs_path.read_text(encoding="utf-8"))
                if isinstance(current, dict):
                    payload.update(current)
                    payload["theme"] = theme_name
                    payload["updated_at"] = datetime.now().isoformat()
        except (OSError, json.JSONDecodeError):
            pass
        try:
            self.theme_prefs_path.parent.mkdir(parents=True, exist_ok=True)
            self.theme_prefs_path.write_text(
                json.dumps(payload, indent=2), encoding="utf-8"
            )
        except OSError:
            return

    def _watch_theme(self, theme_name: str) -> None:
        super()._watch_theme(theme_name)
        self._save_theme_name(theme_name)

    def _row_for_type_key(self, type_key: str | None) -> dict[str, Any] | None:
        if type_key is None:
            return None
        for row in self.type_rows:
            spec = row["spec"]
            if spec.key == type_key:
                return row
        return None

    def _resolve_export_selected_key(self) -> str | None:
        if not self.type_rows:
            return None
        row_index = self.query_one(
            "#export_queue_table", DataTable
        ).cursor_coordinate.row
        if 0 <= row_index < len(self.type_rows):
            spec = self.type_rows[row_index]["spec"]
            return spec.key
        if self._row_for_type_key(self.export_selected_type_key) is not None:
            return self.export_selected_type_key
        first_spec = self.type_rows[0]["spec"]
        return first_spec.key

    def _selected_export_row(self) -> dict[str, Any] | None:
        selected_key = self._resolve_export_selected_key()
        if selected_key is None:
            return None
        return self._row_for_type_key(selected_key)

    def _refresh_export_widgets(self) -> None:
        self._render_status_line()

        selected_key = self._resolve_export_selected_key()
        self.export_selected_type_key = selected_key

        export_queue_table = self.query_one("#export_queue_table", DataTable)
        export_queue_table.clear()
        selected_row_index = 0
        for row_index, row in enumerate(self.type_rows):
            spec = row["spec"]
            pages_count = int(row.get("count", 0))
            exported_count = int(row.get("exported_count", 0))
            failed_count = int(row.get("failed_count", 0))
            if pages_count <= 0:
                percent = 100.0
            else:
                percent = (exported_count / pages_count) * 100.0

            percent_int = int(round(percent))

            if percent >= 100.0:
                percent_cell = Text(f"{percent_int}%", style="green")
            elif percent >= 51.0:
                percent_cell = Text(f"{percent_int}%", style="blue")
            else:
                percent_cell = Text(f"{percent_int}%", style="dim red")

            export_queue_table.add_row(
                spec.label,
                str(pages_count),
                str(exported_count),
                str(failed_count),
                percent_cell,
            )
            if spec.key == selected_key:
                selected_row_index = row_index

        if not self.type_rows:
            export_queue_table.add_row("-", "0", "0", "0", Text("0%", style="dim red"))
        else:
            export_queue_table.move_cursor(
                row=selected_row_index, column=0, animate=False
            )

    def _stamp_now(self) -> str:
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def _render_status_line(self) -> None:
        if (
            self.latest_archive_path is not None
            and self.latest_status_message.strip().lower() == "zip ready"
        ):
            path_label = escape(str(self.latest_archive_path))
            status_value = (
                "zip ready " f"[@click=app.open_latest_archive_folder]{path_label}[/]"
            )
        else:
            status_value = escape(self.latest_status_message)
        self.query_one("#export_runtime_status", Label).update(
            f"Status: {status_value}"
        )

    def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
        if event.data_table.id != "export_queue_table":
            return
        if event.cursor_row < 0 or event.cursor_row >= len(self.type_rows):
            return
        spec = self.type_rows[event.cursor_row]["spec"]
        self.export_selected_type_key = spec.key
        self._refresh_export_widgets()

    def _update_export_runtime_status(
        self,
        message: str,
        *,
        archive_path: Path | None = None,
    ) -> None:
        self.latest_status_message = message
        self.latest_archive_path = archive_path
        try:
            self._render_status_line()
        except Exception:
            return

    def action_open_latest_archive_folder(self) -> None:
        if self.latest_archive_path is None:
            self._update_export_runtime_status("no zip archive available")
            return
        archive_folder = self.latest_archive_path.parent
        try:
            if sys.platform == "darwin":
                subprocess.Popen(["open", str(archive_folder)])
            elif os.name == "nt":
                os.startfile(str(archive_folder))
            else:
                subprocess.Popen(["xdg-open", str(archive_folder)])
        except Exception as error:
            self._update_export_runtime_status(
                f"open folder failed {format_exception_details(error)}"
            )
            return
        self._update_export_runtime_status(f"opened folder {archive_folder}")

    def _zip_exports_worker(self) -> None:
        try:
            self.export_dir.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            archive_base = (
                self.export_dir.parent / f"{self.export_dir.name}_{timestamp}"
            )
            archive_path = shutil.make_archive(
                base_name=str(archive_base),
                format="zip",
                root_dir=str(self.export_dir),
            )
        except Exception as error:
            if self.app is not None:
                self.call_from_thread(self._show_error, format_exception_details(error))
            return
        if self.app is not None:
            self.call_from_thread(self._finish_zip_exports, archive_path)

    def _finish_zip_exports(self, archive_path: str) -> None:
        self._set_ready()
        self._update_export_runtime_status("zip ready", archive_path=Path(archive_path))

    def _start_export_batch(self, strategy: str) -> None:
        if self.loading or not self.type_rows:
            return
        normalized = strategy.strip().lower()
        if normalized not in {"all", "missing", "failed"}:
            return

        ordered_rows = sorted(
            self.type_rows, key=lambda item: item["spec"].label.lower()
        )
        if normalized == "all":
            selected_specs = [row["spec"] for row in ordered_rows]
            loading_label = "Exporting all objects..."
        elif normalized == "missing":
            selected_specs = [
                row["spec"]
                for row in ordered_rows
                if int(row.get("exported_count", 0)) < int(row.get("count", 0))
            ]
            loading_label = "Exporting missing objects..."
        else:
            selected_specs = [
                row["spec"]
                for row in ordered_rows
                if int(row.get("failed_count", 0)) > 0
            ]
            loading_label = "Retrying failed exports..."

        if not selected_specs:
            message = {
                "all": "No object types available for export",
                "missing": "No missing objects detected",
                "failed": "No failed exports to retry",
            }[normalized]
            self._update_export_runtime_status(message)
            self._refresh_export_widgets()
            return

        self._set_loading(f"{loading_label} {len(selected_specs)} type(s)")
        self.run_worker(
            lambda: self._run_export_batch_worker(normalized, selected_specs),
            thread=True,
            exclusive=True,
        )

    def _clear_type_export_artifacts(self, type_key: str) -> None:
        (self.export_dir / f"{type_key}_export.json").unlink(missing_ok=True)
        (self.export_dir / f"{type_key}_checkpoint.json").unlink(missing_ok=True)
        details_dir = self.export_dir / f"{type_key}_details"
        if details_dir.exists():
            shutil.rmtree(details_dir, ignore_errors=True)

    def _run_export_batch_worker(
        self, strategy: str, specs: list[ObjectTypeSpec]
    ) -> None:
        exported_total = 0
        failed_total = 0
        reused_total = 0
        total_types = len(specs)
        completed_types = 0

        for spec in specs:
            objects: list[BrazeObject] = []
            try:
                objects = self._fetch_objects_for_spec(spec)
                if strategy == "all":
                    self._clear_type_export_artifacts(spec.key)
                detail_fetcher = None
                if spec.detail_method:
                    detail_method = getattr(self.client, spec.detail_method)
                    detail_fetcher = (
                        lambda object_id, detail_method=detail_method: detail_method(
                            object_id
                        )
                    )

                result = export_object_collection(
                    export_root=self.export_dir,
                    spec=spec,
                    objects=objects,
                    detail_fetcher=detail_fetcher,
                    progress_callback=lambda index, total, message, spec=spec: self.call_from_thread(
                        self._update_export_runtime_status,
                        f"{spec.label} {message}",
                    ),
                )
            except Exception as error:
                failed_total += len(objects) if objects else 1
                self.call_from_thread(
                    self._update_export_runtime_status,
                    f"{spec.label} failed {format_exception_details(error)}",
                )
            else:
                exported_total += result.exported
                failed_total += result.failed
                reused_total += result.reused

            completed_types += 1
            self.call_from_thread(
                self._update_export_runtime_status,
                f"{strategy} progress {completed_types}/{total_types}",
            )

        self.call_from_thread(
            self._finish_export_batch,
            strategy,
            completed_types,
            total_types,
            exported_total,
            reused_total,
            failed_total,
        )

    def _finish_export_batch(
        self,
        strategy: str,
        completed_types: int,
        total_types: int,
        exported_total: int,
        reused_total: int,
        failed_total: int,
    ) -> None:
        self.last_data_refresh = self._stamp_now()
        self._refresh_export_tracking()
        self._set_ready()
        label = {
            "all": "all objects",
            "missing": "missing objects",
            "failed": "retry failed",
        }.get(strategy, strategy)
        self._update_export_runtime_status(
            f"{label} complete types={completed_types}/{total_types} "
            f"exported={exported_total} reused={reused_total} failed={failed_total}"
        )

    def action_refresh(self) -> None:
        if self.loading:
            return
        self._set_loading("Loading object counts...")
        self.run_worker(self._load_types_worker, thread=True, exclusive=True)

    def action_export_all(self) -> None:
        self._start_export_batch("all")

    def action_export_missing(self) -> None:
        self._start_export_batch("missing")

    def action_export_failed(self) -> None:
        self._start_export_batch("failed")

    def action_zip_exports(self) -> None:
        if self.loading:
            return
        self._set_loading("Creating zip archive from exports folder...")
        self.run_worker(self._zip_exports_worker, thread=True, exclusive=True)

    def action_recommended_theme(self) -> None:
        self.theme = BRAZE_EXPORT_RECOMMENDED_THEME.name
        self._update_export_runtime_status("theme set braze_export")

    def _fetch_objects_for_spec(self, spec: ObjectTypeSpec) -> list[BrazeObject]:
        list_method = getattr(self.client, spec.list_method)
        raw_items = list_method()
        if not isinstance(raw_items, list):
            raise RuntimeError(f"{spec.label} list endpoint returned non-list payload")
        return normalize_objects(spec, raw_items)

    def _load_types_worker(self) -> None:
        try:
            rows: list[dict[str, Any]] = []
            cache: dict[str, list[BrazeObject]] = {}
            snapshots = load_latest_type_export_snapshots(self.export_dir)
            total = len(OBJECT_TYPE_SPECS)
            self.call_from_thread(
                self._set_loading,
                f"Loading object counts 0/{total}...",
                total,
                0,
            )

            for index, spec in enumerate(OBJECT_TYPE_SPECS, start=1):
                objects = self._fetch_objects_for_spec(spec)
                cache[spec.key] = objects
                snapshot = snapshots.get(spec.key)
                rows.append(
                    {
                        "spec": spec,
                        "count": len(objects),
                        "exported_count": (
                            snapshot.exported if snapshot is not None else 0
                        ),
                        "failed_count": snapshot.failed if snapshot is not None else 0,
                    }
                )
                self.call_from_thread(
                    self._update_type_count_progress,
                    index,
                    total,
                    spec.label,
                    len(objects),
                )
        except Exception as error:
            self.call_from_thread(self._show_error, format_exception_details(error))
            return

        self.call_from_thread(self._finish_type_load, rows, cache)

    def _update_type_count_progress(
        self,
        index: int,
        total: int,
        label: str,
        count: int,
    ) -> None:
        message = f"Loading object counts {index}/{total}: {label} ({count})"
        if self.preloading:
            self.preload_screen.update_progress(message, total=total, progress=index)
            return
        self._update_export_runtime_status(message)

    def _finish_type_load(
        self,
        rows: list[dict[str, Any]],
        cache: dict[str, list[BrazeObject]],
    ) -> None:
        self.mode = "export"
        self.type_rows = sorted(rows, key=lambda item: item["spec"].label.lower())
        self.object_cache = cache
        if self._row_for_type_key(self.export_selected_type_key) is None:
            self.export_selected_type_key = (
                self.type_rows[0]["spec"].key if self.type_rows else None
            )
        self.last_data_refresh = self._stamp_now()
        self._set_ready()
        self._refresh_export_widgets()

    def _refresh_export_tracking(self) -> None:
        snapshots = load_latest_type_export_snapshots(self.export_dir)
        for row in self.type_rows:
            spec = row["spec"]
            snapshot = snapshots.get(spec.key)
            row["exported_count"] = snapshot.exported if snapshot is not None else 0
            row["failed_count"] = snapshot.failed if snapshot is not None else 0
        self._refresh_export_widgets()

    def action_exit_app(self) -> None:
        self.exit()

    def _show_error(self, message: str) -> None:
        self.loading = False
        if self.preloading:
            self.preloading = False
            if self.screen is self.preload_screen:
                self.pop_screen()
            self.query_one("#body", Container).display = True
            self.query_one(Header).display = True
            self.query_one(Footer).display = True
        try:
            self.query_one("#export_queue_table", DataTable).loading = False
        except Exception:
            pass
        self._update_export_runtime_status(f"failed {message}")
        self._refresh_export_widgets()
