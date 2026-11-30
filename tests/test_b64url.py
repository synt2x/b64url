"""Tests for b64url: encoding rules and CLI behaviour."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

import b64url

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "b64url.py"


def run_cli(*args: str, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        input=stdin,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def test_encode_hello() -> None:
    assert b64url.encode_text("hello") == "aGVsbG8="


def test_encode_hello_without_padding() -> None:
    assert b64url.encode_text("hello", no_pad=True) == "aGVsbG8"


def test_decode_hello() -> None:
    assert b64url.decode_text("aGVsbG8=") == "hello"


def test_decode_hello_without_padding() -> None:
    assert b64url.decode_text("aGVsbG8", no_pad=True) == "hello"


def test_unicode_roundtrip() -> None:
    text = "Привет, мир! 🚀"
    assert b64url.decode_text(b64url.encode_text(text)) == text


def test_empty_string() -> None:
    assert b64url.encode_text("") == ""
    assert b64url.decode_text("") == ""
    assert b64url.encode_text("", no_pad=True) == ""


def test_decode_rejects_invalid_characters() -> None:
    with pytest.raises(ValueError, match="invalid base64url"):
        b64url.decode_text("not base64!")


def test_decode_requires_padding_by_default() -> None:
    with pytest.raises(ValueError, match="invalid base64url"):
        b64url.decode_text("aGVsbG8")


def test_decode_rejects_non_utf8_bytes() -> None:
    with pytest.raises(ValueError, match="not valid UTF-8"):
        b64url.decode_text("_w==")


def test_cli_encodes_argument_without_newline() -> None:
    result = run_cli("hello")
    assert result.returncode == 0
    assert result.stdout == "aGVsbG8="
    assert result.stderr == ""


def test_cli_decodes_argument() -> None:
    result = run_cli("decode", "aGVsbG8=")
    assert result.returncode == 0
    assert result.stdout == "hello"


def test_cli_reads_whole_stdin_and_drops_one_newline() -> None:
    result = run_cli(stdin="hello\n")
    assert result.returncode == 0
    assert result.stdout == "aGVsbG8="


def test_cli_argument_wins_over_stdin() -> None:
    result = run_cli("hello", stdin="ignored")
    assert result.returncode == 0
    assert result.stdout == "aGVsbG8="


def test_cli_invalid_base64_exits_2() -> None:
    result = run_cli("decode", "not base64!")
    assert result.returncode == 2
    assert result.stdout == ""
    assert "invalid base64url" in result.stderr


def test_cli_version() -> None:
    result = run_cli("--version")
    assert result.returncode == 0
    assert b64url.__version__ in result.stdout


def test_cli_help_mentions_no_pad() -> None:
    result = run_cli("--help")
    assert result.returncode == 0
    assert "--no-pad" in result.stdout
