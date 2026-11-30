# 🔐 b64url

[![CI](https://github.com/synt2x/b64url/actions/workflows/ci.yml/badge.svg)](https://github.com/synt2x/b64url/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**English** · [Русский](README.ru.md)

🔐 A tiny CLI that encodes and decodes **URL-safe Base64** (RFC 4648 §5). Two commands, no dependencies, no network, no surprises.

```
$ b64url "hello"
aGVsbG8=

$ b64unurl aGVsbG8=
hello
```

## 🚀 Install

Python 3.10+ and nothing else.

With pipx, from a clone of this repository:

```bash
git clone https://github.com/synt2x/b64url.git
cd b64url
pipx install .
b64url --version
```

Without pipx, copy the script into a directory on your `PATH`:

```bash
chmod +x b64url.py
mkdir -p ~/.local/bin
cp b64url.py ~/.local/bin/b64url
ln -sf b64url ~/.local/bin/b64unurl
b64url --version
```

Or run it in place: `python3 b64url.py --help`.

## 🧪 Commands

| Command | What it does |
| --- | --- |
| `b64url [TEXT] [--no-pad]` | encode text as URL-safe Base64 |
| `b64unurl [TEXT] [--no-pad]` | decode URL-safe Base64 back to text |

When `TEXT` is omitted, the whole of stdin is read. One trailing line ending (`\n` or `\r\n`) is removed from stdin, so `echo hello | b64url` encodes `hello` and not the newline. Arguments are used exactly as given. Output never gets an extra newline.

In a checkout you can also use subcommands:

```bash
python3 b64url.py encode "hello"
python3 b64url.py decode aGVsbG8=
```

### 🔧 Padding

`--no-pad` has two jobs:

- when encoding, it strips `=` from the output;
- when decoding, it adds `=` back before decoding.

## 💡 Examples

```bash
# 1. Plain encode with padding
b64url "hello"
# aGVsbG8=

# 2. Encode without padding (handy for JWT-like strings)
b64url --no-pad "hello"
# aGVsbG8

# 3. Decode unpadded input, or stream a file through it
b64unurl --no-pad aGVsbG8
# hello
printf 'hello\n' | b64url
# aGVsbG8=
```

More:

```bash
b64url "Привет, мир!"              # 0J_RgNC40LLQtdGCLCDQvNC40YAh
b64unurl "0J_RgNC40LLQtdGCLCDQvNC40YAh"   # Привет, мир!
b64url ""                          # (empty output)
```

## 🚦 Exit codes

| Code | Meaning |
| --- | --- |
| `0` | success |
| `1` | input/output error |
| `2` | invalid Base64 input, non-UTF-8 decoded bytes, or a bad invocation |

Invalid input is reported on stderr and never printed to stdout.

## 🧰 Development

```bash
python -m pytest -q     # or: make test
```

Tests live in `tests/` and cover the happy path, missing padding, invalid characters, non-UTF-8 bytes, empty input and stdin handling.

## 📄 License

MIT. See [LICENSE](LICENSE).
