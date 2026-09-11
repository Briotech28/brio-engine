"""Offline syntax, JSON and migration checks; never executes SQL."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PHASE0_SHA256 = "3d51d3d51a567f5d1c7009c8e8adcf3a10d324298857895a1f5359bd610be53b"


def repository_files(root=ROOT):
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root, check=True, stdout=subprocess.PIPE,
    )
    return [root / name for name in sorted(set(
        result.stdout.decode("utf-8").rstrip("\0").split("\0")
    )) if name]


def check_migrations(directory):
    files = sorted(directory.glob("*.sql"))
    if not files:
        raise ValueError("No migrations found")
    numbers = []
    for path in files:
        match = re.fullmatch(r"([0-9]{4})_[a-z][a-z0-9_]*\.sql", path.name)
        if not match:
            raise ValueError(f"Invalid migration name: {path.name}")
        numbers.append(int(match[1]))
    if numbers != list(range(1, len(numbers) + 1)):
        raise ValueError("Migration order must be unique and contiguous from 0001")
    phase0 = directory / "0001_phase0_core.sql"
    # Git checkout may translate LF to CRLF on Windows.
    content = phase0.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(content).hexdigest() != PHASE0_SHA256:
        raise ValueError("Preserved Phase-0 migration content changed")
    return len(files)


def main():
    count = 0
    for path in repository_files():
        if path.suffix == ".py":
            compile(path.read_bytes(), str(path.relative_to(ROOT)), "exec")
            count += 1
        elif path.suffix == ".json":
            json.loads(path.read_text(encoding="utf-8"))
    migrations = check_migrations(ROOT / "migrations")
    print(f"PASS: syntax ({count} Python files), JSON, migration order ({migrations}), Phase-0 digest")


if __name__ == "__main__":
    main()
