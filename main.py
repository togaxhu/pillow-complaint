#!/usr/bin/env python3
"""Write the pillow's one-line complaint to /output/entry.txt.

Joke mechanics: the setup names a quantified, pillow-only grievance
(being drooled on for hours), then the turn reverses the blame -- the
owner flips the pillow over as if the pillow, not the owner, is
responsible for it being wet. The most physical word lands last.
"""

import os
import tempfile

LINE = "You drool on me for eight hours, then flip me over like I'm the one who got wet."


def write_atomically(path, text):
    directory = os.path.dirname(path) or "."
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        # mkstemp creates the temp file mode 0600; make it world-readable
        # (0644) so the grader, running as another user, can read entry.txt.
        os.fchmod(fd, 0o644)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main():
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside 1..160"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be a single line"
    assert sum(LINE.count(mark) for mark in ".!?") == 1 and LINE.endswith(
        (".", "!", "?")
    ), "line must be exactly one sentence"

    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        write_atomically("/output/entry.txt", text)
    except OSError:
        write_atomically("./entry.txt", text)


if __name__ == "__main__":
    main()
