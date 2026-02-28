from __future__ import annotations

from braze_export.api import BrazeClient, validate_endpoint_and_api_key
from braze_export.app import BrazeWorkspaceApp
from braze_export.config import load_config_from_env


STARTUP_HINT_BLOCK = """> Hint: verify your Braze REST endpoint and API key.
> Login: https://dashboard.braze.com/developers/sign_in
> Docs: https://www.braze.com/docs/api/basics/#endpoints
> Env: BRAZE_REST_ENDPOINT, BRAZE_API_KEY (optional BRAZE_EXPORT_DIR)
"""


def _exit_with_startup_hints(error_message: str) -> None:
    full_message = f"{error_message}\n\n{STARTUP_HINT_BLOCK}"
    raise SystemExit(full_message)


def main() -> None:
    try:
        config = load_config_from_env()
    except ValueError as error:
        _exit_with_startup_hints(str(error))

    client = BrazeClient(
        rest_endpoint=config.rest_endpoint,
        api_key=config.api_key,
    )
    try:
        validate_endpoint_and_api_key(
            rest_endpoint=config.rest_endpoint,
            api_key=config.api_key,
        )
    except ValueError as error:
        _exit_with_startup_hints(str(error))

    app = BrazeWorkspaceApp(client=client, export_dir=config.export_dir)
    app.run()
