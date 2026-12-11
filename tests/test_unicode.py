import os
import subprocess
import sys

from pathlib import Path

from . import (
    FilePairFactory,
    render_env,
    render_file,
)


def test_json(make_file_pair: FilePairFactory) -> None:
    # I'm using Russian language for unicode :)
    files = make_file_pair(
        "Проверка {{ a }} связи!",
        '{"a": "широкополосной"}',
        "json",
    )
    assert "Проверка широкополосной связи!" == render_file(files, [])


def test_env(make_file_pair: FilePairFactory) -> None:
    files = make_file_pair("Hello {{name}}!", "", "env")
    # Test case from issue #17 (in j2cli repo): unicode environment variables
    assert "Hello Jürgen!" == render_env(files, [], env={"name": "Jürgen"})


def run_in_ascii_locale(*args: str) -> subprocess.CompletedProcess[bytes]:
    # The locale encoding is ASCII on Linux, the ANSI code page on Windows.
    code = "import sys; from jinjanator.cli import main; sys.exit(main(sys.argv))"
    env = dict(os.environ, LC_ALL="C", PYTHONUTF8="0", PYTHONCOERCECLOCALE="0")
    return subprocess.run(  # noqa: S603
        [sys.executable, "-c", code, *args],
        capture_output=True,
        env=env,
        check=False,
    )


def test_data_file_is_read_as_utf8(tmp_path: Path) -> None:
    template_file = tmp_path / "template.j2"
    template_file.write_bytes(b"{{ a | length }}")
    data_file = tmp_path / "data.json"
    data_file.write_bytes('{"a": "\u0161irok\u00e9 \U0001f680"}'.encode())
    result = run_in_ascii_locale(str(template_file), str(data_file))
    assert result.returncode == 0, result.stderr
    assert result.stdout == b"8"


def test_output_file_is_written_as_utf8(tmp_path: Path) -> None:
    # Like the template, which is read as UTF-8.
    template_file = tmp_path / "template.j2"
    template_file.write_bytes("\u041f\u0440\u0438\u0432\u0435\u0442 {{ a }} \U0001f680".encode())
    data_file = tmp_path / "data.json"
    data_file.write_bytes(b'{"a": 1}')
    out_file = tmp_path / "out.txt"
    result = run_in_ascii_locale(str(template_file), str(data_file), "-o", str(out_file))
    assert result.returncode == 0, result.stderr
    expected = "\u041f\u0440\u0438\u0432\u0435\u0442 1 \U0001f680"
    assert out_file.read_bytes() == expected.encode()
