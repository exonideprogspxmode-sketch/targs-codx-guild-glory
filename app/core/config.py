import os
import secrets
import json
from urllib.request import urlopen

BRAND_NAME = os.environ.get("EXONIDE_BRAND_NAME", "EXONIDE CODEX")
BRAND_SHORT = os.environ.get("EXONIDE_BRAND_SHORT", "CODEX")
NICKNAME_PREFIX = os.environ.get("EXONIDE_NICKNAME_PREFIX", "CODEX-")

WEB_HOST = os.environ.get("WEB_HOST", "0.0.0.0")
WEB_PORT = int(os.environ.get("PORT", "8080"))

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")
SESSION_SECRET = os.environ.get("SESSION_SECRET") or secrets.token_urlsafe(48)

APP_ID = int(os.environ.get("EXONIDE_APP_ID", "100067"))
RELEASE_VERSION = os.environ.get("EXONIDE_RELEASE_VERSION", "OB55")
GAME_VERSION = os.environ.get("EXONIDE_GAME_VERSION", "1.132.21")
VERSION_CONFIG_URL = os.environ.get(
    "EXONIDE_VERSION_CONFIG_URL",
    "https://version.ggwhitehawk.com/live/ver.php",
)

DEFAULT_REGION = os.environ.get("EXONIDE_REGION", "BD")


def generate_nickname(sequence=None):
    if sequence is not None:
        suffix = str(sequence)
    else:
        suffix = secrets.token_hex(4).upper()
    return f"{NICKNAME_PREFIX}{suffix}"


def fetch_version_config(timeout=5):
    try:
        with urlopen(VERSION_CONFIG_URL, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
        release = str(data.get("release_version") or data.get("release") or RELEASE_VERSION)
        game = str(data.get("game_version") or data.get("version") or GAME_VERSION)
        return {"release_version": release, "game_version": game, "source": "remote"}
    except Exception:
        return {
            "release_version": RELEASE_VERSION,
            "game_version": GAME_VERSION,
            "source": "environment-fallback",
        }
