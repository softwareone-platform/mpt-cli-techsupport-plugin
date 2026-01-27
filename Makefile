.PHONY: bash build check check-all down format review run shell test help

DC = docker compose -f compose.yaml

help:
	@echo "Available commands:"
	@echo "  make bash             - Open a bash shell in the app container."
	@echo "  make build            - Build images."
	@echo "  make check            - Check code quality with ruff."
	@echo "  make check-all        - Run checks and tests."
	@echo "  make format           - Format code."
	@echo "  make test             - Run tests."
	@echo "  make help             - Display this help message."

bash:
	  $(DC) run --rm -it app bash -c "uv pip install -e . && exec bash"

build:
	  $(DC) build

check:
	  $(DC) run --rm app bash -c "ruff format --check . && ruff check . && uv lock --check"

check-all: check test

format:
	  $(DC) run --rm app bash -c "ruff check --select I --fix . && ruff format ."

test:
	  $(DC) run --rm app pytest $(if $(args),$(args),.)
