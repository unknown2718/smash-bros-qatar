"""Restore each tracked file's mtime to its latest Git commit timestamp.

GitHub Actions checkouts set every file's modification time to checkout time,
which would cause `rclone copy --update` to treat GitHub files as newer than
Google Drive files. Restoring the commit mtime ensures `--update` only syncs
files that genuinely changed more recently.
"""

import os
import subprocess
import sys


def restore_git_mtimes(repo_root: str) -> int:
    """Set each existing file's mtime to its most recent Git commit timestamp."""
    result = subprocess.run(
        ["git", "-c", "core.quotepath=false", "log", "--format=%nCOMMIT:%ct", "--name-only"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="strict",
        check=True,
    )

    latest_mtimes: dict[str, int] = {}
    current_ts: int | None = None

    for raw_line in result.stdout.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("COMMIT:"):
            current_ts = int(line.split(":", 1)[1])
            continue
        if current_ts is not None and line not in latest_mtimes:
            latest_mtimes[line] = current_ts

    restored = 0
    for rel_path, ts in latest_mtimes.items():
        full_path = os.path.join(repo_root, rel_path)
        if os.path.isfile(full_path):
            os.utime(full_path, (ts, ts))
            restored += 1

    return restored


def main() -> int:
    repo_root = os.getcwd()
    try:
        count = restore_git_mtimes(repo_root)
    except Exception as exc:
        print(f"Failed to restore Git commit mtimes: {exc}", file=sys.stderr)
        return 1
    print(f"Restored Git commit mtime for {count} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
