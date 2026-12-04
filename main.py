from pathlib import Path
import os

APOLOGY = "My thumb read all three paragraphs, panicked, and outsourced the reply to the smallest letter it could find."


def send() -> str:
    cleaned = " ".join(APOLOGY.strip().split())
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(cleaned + "\n", encoding="utf-8")
    return cleaned


if __name__ == "__main__":
    print(send())
