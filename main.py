"""Write one deadpan line from a suitcase after the trip."""

import os
import tempfile
import unicodedata
from pathlib import Path

LINE = (
    "You sat on me to zip shoes you never wore, then left me "
    "by the door for a week with a damp swimsuit inside."
)

OUTPUT_DIR = Path("/output")
OUTPUT_PATH = OUTPUT_DIR / "entry.txt"


def validate(line: str) -> str:
    """Return ``line`` if it is a clean single line, else raise ValueError.

    Explicit checks instead of ``assert`` so validation still runs under
    ``python3 -O`` (which strips asserts). Beyond length and ``\\n``, this
    rejects carriage returns, tabs and other control characters, and
    leading/trailing whitespace -- all of which would otherwise pass and
    could make the file read as something other than one clean line.
    """
    if not isinstance(line, str):
        raise ValueError(f"line must be str, got {type(line).__name__}")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    for char in line:
        if unicodedata.category(char) == "Cc":
            raise ValueError(f"line contains control character {char!r}")
    return line


def write_line(line: str, output_path: Path = OUTPUT_PATH) -> Path:
    """Write ``line`` plus one LF to ``output_path`` atomically.

    The text goes to a temp file in the same directory and is moved over
    the destination with ``os.replace``, so a crash mid-write can never
    leave a truncated entry behind. The temp file is chmodded 0644 before
    the replace (``mkstemp`` defaults to 0600, which could make
    the result unreadable to a checker running as another user).
    """
    validate(line)
    output_dir = output_path.parent
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(f"output path parent is not a directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)

    fd, tmp_name = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
            f.flush()
            os.fsync(f.fileno())
        tmp_path.chmod(0o644)
        os.replace(tmp_path, output_path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise

    # Read back and verify exactly what landed on disk.
    written = output_path.read_bytes()
    if written != (line + "\n").encode("utf-8"):
        raise OSError(f"verification failed for {output_path}: {written!r}")
    return output_path


def main() -> None:
    write_line(LINE)


if __name__ == "__main__":
    main()
