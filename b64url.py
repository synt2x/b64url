#!/usr/bin/env python3
"""b64url / b64unurl - URL-safe Base64 encode and decode.

Standard library only. See README.md for usage and examples.
"""

from __future__ import annotations

import argparse
import base64
import binascii
import re
import sys
from pathlib import Path
from typing import Sequence, TextIO

__version__ = "0.1.0"

_B64URL_RE = re.compile(r"[A-Za-z0-9_-]*={0,2}")
_INVALID = "invalid base64url input"


def encode_text(text: str, *, no_pad: bool = False) -> str:
    """Encode UTF-8 text as URL-safe Base64."""
    data = text.encode("utf-8")
    encoded = base64.urlsafe_b64encode(data).decode("ascii")
    if no_pad:
        return encoded.rstrip("=")
    return encoded


def add_padding(text: str) -> str:
    """Append the '=' characters required by RFC 4648."""
    return text + "=" * (-len(text) % 4)


def decode_text(text: str, *, no_pad: bool = False) -> str:
    """Decode URL-safe Base64 into UTF-8 text or raise ValueError."""
    if no_pad:
        text = add_padding(text)
    if not _B64URL_RE.fullmatch(text):
        raise ValueError(_INVALID)
    if len(text) % 4 != 0:
        raise ValueError(_INVALID)

    try:
        data = base64.urlsafe_b64decode(text.encode("ascii"))
    except (binascii.Error, ValueError) as exc:
        raise ValueError(_INVALID) from exc

    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("decoded data is not valid UTF-8") from exc


def reconfigure_utf8(stream: TextIO) -> None:
    """Best-effort UTF-8 for stdin/stdout on platforms with a narrow locale."""
    reconfigure = getattr(stream, "reconfigure", None)
    if reconfigure is None:
        return
    try:
        reconfigure(encoding="utf-8")
    except (OSError, ValueError):
        pass


def read_input(argument: str | None) -> str:
    """Return the argument, or stdin without one trailing line ending."""
    if argument is not None:
        return argument
    data = sys.stdin.read()
    if data.endswith("\r\n"):
        return data[:-2]
    if data.endswith("\n"):
        return data[:-1]
    return data


def build_parser(prog: str, *, decode: bool) -> argparse.ArgumentParser:
    if decode:
        description = "Decode URL-safe Base64 from an argument or stdin."
        examples = (
            "examples:\n"
            "  b64unurl aGVsbG8=\n"
            "  b64unurl --no-pad aGVsbG8\n"
            "  echo aGVsbG8= | b64unurl\n"
        )
    else:
        description = "Encode text as URL-safe Base64 from an argument or stdin."
        examples = (
            "examples:\n"
            "  b64url 'hello'\n"
            "  b64url --no-pad 'hello'\n"
            "  echo 'hello' | b64url\n"
        )

    parser = argparse.ArgumentParser(
        prog=prog,
        description=description,
        epilog=examples,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "text",
        nargs="?",
        metavar="TEXT",
        help="text to process; reads all of stdin when omitted",
    )
    if decode:
        parser.add_argument(
            "--no-pad",
            action="store_true",
            help="accept input without '=' padding",
        )
    else:
        parser.add_argument(
            "--no-pad",
            action="store_true",
            help="strip '=' padding from the output",
        )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def run(argv: Sequence[str] | None, *, decode: bool, prog: str) -> int:
    reconfigure_utf8(sys.stdin)
    reconfigure_utf8(sys.stdout)

    parser = build_parser(prog, decode=decode)
    args = parser.parse_args(argv)

    try:
        text = read_input(args.text)
    except (OSError, UnicodeError) as exc:
        print(f"{prog}: cannot read input: {exc}", file=sys.stderr)
        return 1

    try:
        if decode:
            result = decode_text(text, no_pad=args.no_pad)
        else:
            result = encode_text(text, no_pad=args.no_pad)
    except ValueError as exc:
        print(f"{prog}: {exc}", file=sys.stderr)
        return 2

    try:
        sys.stdout.write(result)
        sys.stdout.flush()
    except BrokenPipeError:
        return 0
    except (OSError, UnicodeError) as exc:
        print(f"{prog}: cannot write output: {exc}", file=sys.stderr)
        return 1

    return 0


def encode_main(argv: Sequence[str] | None = None) -> int:
    return run(argv, decode=False, prog="b64url")


def decode_main(argv: Sequence[str] | None = None) -> int:
    return run(argv, decode=True, prog="b64unurl")


def main(argv: Sequence[str] | None = None) -> int:
    """Dispatch by program name, with subcommands for `python b64url.py`."""
    args = list(sys.argv[1:] if argv is None else argv)
    name = Path(sys.argv[0]).name

    if name == "b64unurl":
        return decode_main(args)

    if name.endswith(".py") and args and args[0] in ("encode", "decode"):
        command = args.pop(0)
        if command == "decode":
            return decode_main(args)
        return encode_main(args)

    return encode_main(args)


if __name__ == "__main__":
    raise SystemExit(main())
