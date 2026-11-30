# 🔐 b64url

[![CI](https://github.com/synt2x/b64url/actions/workflows/ci.yml/badge.svg)](https://github.com/synt2x/b64url/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[English](README.md) · **Русский**

🔐 Маленькая CLI-утилита для кодирования и декодирования **URL-safe Base64** (RFC 4648 §5). Две команды, без зависимостей, без сети, без сюрпризов.

```
$ b64url "hello"
aGVsbG8=

$ b64unurl aGVsbG8=
hello
```

## 🚀 Установка

Нужны Python 3.10+ и ничего больше.

Через pipx, из клона репозитория:

```bash
git clone https://github.com/synt2x/b64url.git
cd b64url
pipx install .
b64url --version
```

Без pipx — скопировать скрипт в папку из `PATH`:

```bash
chmod +x b64url.py
mkdir -p ~/.local/bin
cp b64url.py ~/.local/bin/b64url
ln -sf b64url ~/.local/bin/b64unurl
b64url --version
```

Или запускать на месте: `python3 b64url.py --help`.

## 🧪 Команды

| Команда | Что делает |
| --- | --- |
| `b64url [TEXT] [--no-pad]` | кодирует текст в URL-safe Base64 |
| `b64unurl [TEXT] [--no-pad]` | декодирует URL-safe Base64 обратно в текст |

Если `TEXT` не задан, читается весь stdin. Один завершающий перевод строки (`\n` или `\r\n`) срезается, поэтому `echo hello | b64url` кодирует `hello`, а не перевод строки. Аргументы используются ровно как переданы. На выходе лишний `\n` не добавляется.

В клоне можно пользоваться подкомандами:

```bash
python3 b64url.py encode "hello"
python3 b64url.py decode aGVsbG8=
```

### 🔧 Паддинг

У `--no-pad` две задачи:

- при кодировании убирает `=` из результата;
- при декодировании добавляет `=` обратно перед декодированием.

## 💡 Примеры

```bash
# 1. Обычное кодирование с паддингом
b64url "hello"
# aGVsbG8=

# 2. Кодирование без паддинга (удобно для JWT-подобных строк)
b64url --no-pad "hello"
# aGVsbG8

# 3. Декодирование без паддинга или потоковая обработка файла
b64unurl --no-pad aGVsbG8
# hello
printf 'hello\n' | b64url
# aGVsbG8=
```

Ещё:

```bash
b64url "Привет, мир!"              # 0J_RgNC40LLQtdGCLCDQvNC40YAh
b64unurl "0J_RgNC40LLQtdGCLCDQvNC40YAh"   # Привет, мир!
b64url ""                          # (пустой вывод)
```

## 🚦 Exit codes

| Код | Значение |
| --- | --- |
| `0` | успех |
| `1` | ошибка ввода/вывода |
| `2` | невалидный Base64, не-UTF-8 после декодирования или ошибка вызова |

При невалидном вводе сообщение уходит в stderr, а в stdout ничего не печатается.

## 🧰 Разработка

```bash
python -m pytest -q     # или: make test
```

Тесты лежат в `tests/` и покрывают happy path, отсутствующий паддинг, недопустимые символы, не-UTF-8 байты, пустую строку и работу со stdin.

## 📄 Лицензия

MIT. См. [LICENSE](LICENSE).
