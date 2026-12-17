#!/usr/bin/env python3
"""Write the pillow's midnight text to entry.txt in the output directory.

Gate: UTF-8 text, 1-140 characters, a single line, ending with a period.
The output directory comes from MAKEFUN_OUTPUT_DIR (default /output) and
is never removed; only entry.txt inside it is replaced, atomically.
"""

import os
import sys
import tempfile

LINE = (
    "47 days in this pillowcase, and you just flipped me over for the "
    "'clean' side. I'm not bedding anymore. I'm evidence."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    os.chmod(target, 0o644)

    # Make the rename itself durable before verifying what landed.
    dir_fd = os.open(out_dir, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)

    with open(target, "rb") as fh:
        raw = fh.read()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise RuntimeError("output must not carry a UTF-8 BOM")
    written = raw.decode("utf-8")
    if written != LINE + "\n":
        raise RuntimeError("read-back mismatch")
    # The file on disk, not just the constant, must pass the gate.
    validate(written.rstrip("\n"))
    mode = os.stat(target).st_mode & 0o777
    if mode != 0o644:
        raise RuntimeError(f"unexpected output mode {oct(mode)}")
    print(f"wrote {target}: {len(LINE)} chars, mode {oct(mode)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
