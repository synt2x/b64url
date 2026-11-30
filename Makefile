PYTHON ?= python3
PYTEST = $(PYTHON) -m pytest
PREFIX ?= $(HOME)/.local

.PHONY: help test run check install

help:
	@echo "Available targets:"
	@echo "  make test     Run the test suite"
	@echo "  make run      Show an encode/decode example"
	@echo "  make check    Byte-compile b64url.py"
	@echo "  make install  Install both commands to $(PREFIX)/bin"

test:
	$(PYTEST) -q

run:
	$(PYTHON) b64url.py "hello"
	@echo
	$(PYTHON) b64url.py decode aGVsbG8=

check:
	$(PYTHON) -m py_compile b64url.py

install:
	mkdir -p $(PREFIX)/bin
	cp b64url.py $(PREFIX)/bin/b64url
	chmod +x $(PREFIX)/bin/b64url
	ln -sf b64url $(PREFIX)/bin/b64unurl
	@echo "Installed to $(PREFIX)/bin/b64url and $(PREFIX)/bin/b64unurl"
