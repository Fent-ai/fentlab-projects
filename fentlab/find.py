"""Search local module contracts and native project guides without a network."""

from importlib import import_module
from pathlib import Path

from .verify import discover

SIDECAR = "https://github.com/Fent-ai/Fent"


def index():
    """Yield a title, location and description for each searchable project."""
    for key in discover():
        module = import_module("fentlab." + key)
        contract = " ".join((module.__doc__ or "").split(">>>")[0].split())
        yield key, "fentlab/" + key.replace(".", "/") + ".py", contract

    root = Path(__file__).resolve().parents[1]
    for guide in sorted((root / "native").glob("*/README.md")):
        text = guide.read_text(encoding="utf8")
        title = text.splitlines()[0].lstrip("# ")
        yield title, guide.relative_to(root).as_posix(), text

    yield (
        "ECU Manager Sidecar",
        SIDECAR,
        "C# Haltech live sensor capture and CSV recording",
    )


def find(words: list[str]) -> int:
    matches = 0
    for name, path, details in index():
        text = f"{name} {path} {details}".casefold()
        if not all(word.casefold() in text for word in words):
            continue
        matches += 1
        print(f"{name}  {path}")
        if path.endswith(".py"):
            print(f"  from fentlab.{name} import solve")
            print(f"  {details}")
    if not matches:
        print("No matching project. Try a shorter search or run without keywords.")
    return int(not matches)
