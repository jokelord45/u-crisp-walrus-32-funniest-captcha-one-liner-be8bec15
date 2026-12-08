"""Write the one-line entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output)."""
import os
from pathlib import Path

# Revised: cropped-image complaints are well-worn, so the joke moves to
# the checkbox itself. The CAPTCHA is polite, drops the pretence of
# suspicion mid-line, and admits it enjoys its tiny bit of power over
# the species that built it -- the sting lands on the human, not robots.
ENTRY = (
    "Please tick 'I'm not a robot.' Not because I doubt you — I just like "
    "watching Earth's dominant species ask a checkbox for permission."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
