"""Shared utilities for the test-case automation pipeline.

Used by the agent chain (discover-agent, test-writer-agent,
test-runner-agent, report-agent) and by conftest.py so that ID
normalization, test case parsing, and artifact path resolution stay
consistent everywhere instead of being re-implemented per test case.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.DOTALL)
_SECTION_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)


def normalize_test_case_id(test_case_id: str) -> str:
    """Normalize a test case ID for use in file/artifact names.

    Lowercase, non-alphanumeric runs collapsed to a single underscore,
    leading/trailing underscores stripped. Stable and platform-safe on
    both Windows and Linux (no reserved characters).
    """
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", test_case_id).strip("_")
    return normalized.lower()


@dataclass
class TestCase:
    id: str
    title: str
    application: str
    base_url_env: str
    username_env: str | None
    password_env: str | None
    priority: str | None
    execution_type: str | None
    sections: dict[str, str] = field(default_factory=dict)
    raw_frontmatter: dict[str, Any] = field(default_factory=dict)
    source_path: Path | None = None

    @property
    def normalized_id(self) -> str:
        return normalize_test_case_id(self.id)

    @property
    def login_required(self) -> bool:
        return bool(self.username_env and self.password_env)

    def discovery_path(self) -> Path:
        return ROOT / "artifacts" / "discovery" / f"{self.id}-discovery.json"

    def test_data_path(self) -> Path:
        return ROOT / "test_data" / f"{self.id}.json"

    def execution_path(self) -> Path:
        return ROOT / "artifacts" / "execution" / f"{self.id}-execution.json"

    def report_path(self) -> Path:
        return ROOT / "reports" / f"{self.id}-report.md"

    def test_file_path(self) -> Path:
        return ROOT / "tests" / f"test_{self.normalized_id}.py"

    def resolved_base_url(self) -> str:
        return require_env(self.base_url_env)

    def resolved_credentials(self) -> tuple[str, str] | None:
        if not self.login_required:
            return None
        return require_env(self.username_env), require_env(self.password_env)


class TestCaseFormatError(ValueError):
    pass


class MissingEnvironmentVariable(RuntimeError):
    def __init__(self, var_name: str):
        super().__init__(
            f"Required environment variable {var_name!r} is not set. "
            f"Set it in .env (see .env.example) or the shell environment."
        )
        self.var_name = var_name


def require_env(var_name: str) -> str:
    value = os.environ.get(var_name)
    if not value:
        raise MissingEnvironmentVariable(var_name)
    return value


def _parse_frontmatter(text: str) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise TestCaseFormatError(f"Malformed frontmatter line: {line!r}")
        key, _, value = line.partition(":")
        result[key.strip()] = value.strip()
    return result


def _parse_sections(body: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    matches = list(_SECTION_RE.finditer(body))
    for idx, match in enumerate(matches):
        name = match.group(1).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        sections[name] = body[start:end].strip()
    return sections


def load_test_case(path: Path) -> TestCase:
    """Parse a test_cases/*.md file into a TestCase.

    Raises TestCaseFormatError if the frontmatter is missing/malformed or
    a required field (id, title, application, base_url_env) is absent.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Test case file not found: {path}")

    text = path.read_text(encoding="utf-8")
    match = _FRONTMATTER_RE.match(text)
    if not match:
        raise TestCaseFormatError(
            f"{path}: expected YAML-style frontmatter delimited by '---' at the top of the file"
        )

    frontmatter = _parse_frontmatter(match.group(1))
    body = match.group(2)
    sections = _parse_sections(body)

    required = ("id", "title", "application", "base_url_env")
    missing = [key for key in required if not frontmatter.get(key)]
    if missing:
        raise TestCaseFormatError(f"{path}: missing required frontmatter field(s): {', '.join(missing)}")

    return TestCase(
        id=frontmatter["id"],
        title=frontmatter["title"],
        application=frontmatter["application"],
        base_url_env=frontmatter["base_url_env"],
        username_env=frontmatter.get("username_env") or None,
        password_env=frontmatter.get("password_env") or None,
        priority=frontmatter.get("priority") or None,
        execution_type=frontmatter.get("execution_type") or None,
        sections=sections,
        raw_frontmatter=frontmatter,
        source_path=path,
    )
