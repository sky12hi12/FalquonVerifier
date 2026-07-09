import os
from pathlib import Path


_DOTENV_LOADED = False


def _parse_dotenv_line(line):
    stripped = line.strip()
    if not stripped or stripped.startswith("#") or "=" not in stripped:
        return None, None

    key, value = stripped.split("=", 1)
    key = key.strip()
    value = value.strip()

    if not key:
        return None, None

    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        value = value[1:-1]

    return key, value


def _load_dotenv_file(dotenv_path):
    if not dotenv_path.is_file():
        return

    with dotenv_path.open() as handle:
        for line in handle:
            key, value = _parse_dotenv_line(line)
            if key and key not in os.environ:
                os.environ[key] = value


def _load_dotenv_once():
    global _DOTENV_LOADED
    if _DOTENV_LOADED:
        return

    current_dir = Path(__file__).resolve().parent
    for candidate in [current_dir / ".env", current_dir.parent / ".env"]:
        _load_dotenv_file(candidate)

    _DOTENV_LOADED = True


def require_token(env_var_name):
    _load_dotenv_once()
    token = os.getenv(env_var_name)
    if not token:
        raise RuntimeError(f"Missing required environment variable or .env entry: {env_var_name}")
    return token