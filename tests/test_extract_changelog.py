import shutil
import subprocess

from pathlib import Path

import pytest


@pytest.fixture
def script(tmp_path: Path) -> Path:
    support = tmp_path / "workflow-support"
    support.mkdir()
    script = support / "extract_changelog.pl"
    shutil.copy(Path(__file__).resolve().parents[1] / "workflow-support" / script.name, script)
    (tmp_path / "CHANGELOG.md").write_text(
        "# Changelog\n\n"
        "## [1.20.0](url) - date\n\n### Changes\n\nFirst release.\n\n"
        "## [1.2.0](url) - date\n\n### Fixes\n\nSecond release.\n\n"
        "## [1.0.0](url) - date\n\nLast release.\n"
    )
    return script


@pytest.mark.parametrize(
    ("version", "expected"),
    [
        ("1.20.0", "## [1.20.0](url) - date\n\n### Changes\n\nFirst release.\n\n"),
        ("1.2.0", "## [1.2.0](url) - date\n\n### Fixes\n\nSecond release.\n\n"),
        ("1.0.0", "## [1.0.0](url) - date\n\nLast release.\n"),
    ],
)
def test_extract_release(script: Path, version: str, expected: str) -> None:
    result = subprocess.run(  # noqa: S603
        [str(script), version], cwd="/", capture_output=True, text=True, check=True
    )
    assert result.stdout == expected


@pytest.mark.parametrize("args", [[], ["1.2"], ["1x2x0"], ["1.2.0", "extra"]])
def test_invalid_or_missing_version(script: Path, args: list[str]) -> None:
    result = subprocess.run(  # noqa: S603
        [str(script), *args], capture_output=True, text=True, check=False
    )
    assert result.returncode != 0
    assert not result.stdout
    assert result.stderr
