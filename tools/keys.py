"""Load API keys without ever printing them. Sources: environment, then project .env."""
import os, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_SOURCES = [ROOT / ".env"]


def get(name: str) -> str:
    if os.environ.get(name):
        return os.environ[name]
    pat = re.compile(rf"^\s*(?:export\s+)?{re.escape(name)}\s*=\s*['\"]?([^'\"\s#]+)")
    for src in _SOURCES:
        if src.exists():
            for line in src.read_text(errors="ignore").splitlines():
                m = pat.match(line)
                if m:
                    return m.group(1)
    raise KeyError(f"{name} not found (env, .env)")


if __name__ == "__main__":
    for k in ["OPENROUTER_API_KEY", "TYPESAFE_AI_API_KEY", "SUBQ_AI_API_KEY"]:
        try:
            get(k); print(k, "set")
        except KeyError:
            print(k, "MISSING")
