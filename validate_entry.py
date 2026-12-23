"""Validate the sock excuse: one line, at most 160 characters."""

import os
import subprocess
import sys
import tempfile


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        run = subprocess.run([sys.executable, os.path.join(here, "main.py")],
                             env=env, capture_output=True, text=True)
        assert run.returncode == 0, run.stderr
        text = open(os.path.join(tmp, "entry.txt"), encoding="utf-8").read().strip()
    assert "\n" not in text, "must be one line"
    assert len(text) <= 160, f"{len(text)} chars exceeds 160"
    assert "sock" in text.lower()
    print(f"OK: one line, {len(text)}/160 chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
