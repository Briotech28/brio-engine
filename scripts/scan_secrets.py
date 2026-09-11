"""Lightweight local heuristic scan; report location/category, never values."""
from pathlib import Path
import re
import sys

try:
    from scripts.check_repository import ROOT, repository_files
except ModuleNotFoundError:
    from check_repository import ROOT, repository_files

PATTERNS = {
    "private-key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "github-token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})\b"),
    "aws-access-key": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "credential-url": re.compile(r"[a-zA-Z][a-zA-Z0-9+.-]*://[^\s/:@]+:[^\s/@]+@"),
    "signed-url": re.compile(r"[?&](?:X-Amz-Signature|X-Bz-Signature|access_token)=[A-Za-z0-9%_.-]{8,}", re.I),
    "literal-secret": re.compile(
        r'''(?i)["']?(?:password|passwd|api_key|api_secret|client_secret|access_token|refresh_token|POSTGRES_PASSWORD)["']?\s*[:=]\s*["']([^"'\r\n]{8,})["']'''
    ),
}


def findings(text):
    for line_number, line in enumerate(text.splitlines(), 1):
        for category, pattern in PATTERNS.items():
            if pattern.search(line):
                yield line_number, category


def scan_paths(paths, root=ROOT):
    issues = []
    for path in paths:
        relative = path.relative_to(root)
        if path.is_symlink():
            issues.append((relative, 0, "symlink-needs-review"))
            continue
        if (path.suffix.lower() in {".pem", ".key", ".p12", ".pfx"}
                or path.name in {".env", "secrets.env", "restream-oauth.json"}
                or (path.name.startswith(".env.") and path.name != ".env.example")):
            issues.append((relative, 0, "protected-file"))
        try:
            content = path.read_bytes()
            if b"\0" in content:
                raise UnicodeError("binary")
            text = content.decode("utf-8")
        except UnicodeError:
            issues.append((relative, 0, "nontext-needs-review"))
            continue
        issues.extend((relative, line, category) for line, category in findings(text))
    return issues


def main():
    paths = repository_files()
    issues = scan_paths(paths)
    for path, line, category in issues:
        print(f"{path}:{line}: {category}")
    print(f"{'FAIL' if issues else 'PASS'}: secret heuristics; {len(paths)} files; {len(issues)} findings")
    return bool(issues)


if __name__ == "__main__":
    sys.exit(main())
