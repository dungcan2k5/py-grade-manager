import io
import os
import sys
from pathlib import Path

from dotenv import dotenv_values

DEFAULT_API_BASE_URL = "http://127.0.0.1:8000"
DEFAULT_API_TIMEOUT = 12.0


def _candidate_env_files() -> list[Path]:
    """Chỉ tìm .env của riêng client (hỗ trợ chạy từ source và đóng gói PyInstaller .exe)."""
    if getattr(sys, "frozen", False):
        paths = [Path(sys.executable).resolve().parent / ".env"]
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass:
            paths.append(Path(meipass) / ".env")
        return paths

    return [Path(__file__).resolve().parent / ".env"]


def _read_env_file(path: Path) -> dict[str, str]:
    """Đọc file .env an toàn trên Windows (hỗ trợ UTF-8, UTF-8 BOM và UTF-16 từ PowerShell)."""
    raw = path.read_bytes()
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8-sig", errors="replace")
    parsed = dotenv_values(stream=io.StringIO(text))
    return {
        k.strip(): (v or "").strip()
        for k, v in parsed.items()
        if k and k.strip()
    }


def _lookup_env(*keys: str) -> str:
    for key in keys:
        val = (os.getenv(key) or "").strip()
        if val:
            return val

    for env_path in _candidate_env_files():
        if not env_path.is_file():
            continue
        values = _read_env_file(env_path)
        for key in keys:
            val = values.get(key, "").strip()
            if val:
                return val
    return ""


def get_api_base_url() -> str:
    raw = _lookup_env("API_BASE_URL", "API_URL") or DEFAULT_API_BASE_URL
    url = raw.strip().rstrip("/")
    if url.lower().endswith("/api"):
        url = url[:-4].rstrip("/")
    return url


def get_api_timeout() -> float:
    raw = _lookup_env("API_TIMEOUT")
    if not raw:
        return DEFAULT_API_TIMEOUT
    try:
        return max(3.0, float(raw))
    except ValueError:
        return DEFAULT_API_TIMEOUT
