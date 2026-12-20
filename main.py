"""Orderly Panic Queue: one out-of-office auto-reply, checked against the cap."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 160


def load_reply() -> str:
    reply = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert reply and "\n" not in reply, "the auto-reply is a single line"
    assert len(reply) <= MAX_CHARS, f"reply over {MAX_CHARS} chars"
    assert "orderly queue" in reply, "the panic stays orderly"
    assert "houseplant" in reply, "the houseplant does the ignoring"
    assert reply.count("panic") == 1, "one panic, queued once"
    return reply


def run() -> None:
    reply = load_reply()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(reply + "\n", encoding="utf-8")
    print(reply)


if __name__ == "__main__":
    run()
