# kvs development tasks
ifeq ($(OS),Windows_NT)
    PYTHON ?= python
    VENV_PYTHON := .venv/Scripts/python.exe
else
    PYTHON ?= python3
    VENV_PYTHON := .venv/bin/python
endif

.PHONY: help install test build run clean reset

help:
	@echo "make install          create .venv and install kvs for development"
	@echo "make test             run the tests"
	@echo "make build            build the wheel and sdist"
	@echo "make clean            remove build files"
	@echo "make reset            remove .venv and install again"

$(VENV_PYTHON): requirements.txt pyproject.toml
	$(PYTHON) -m venv .venv
	$(VENV_PYTHON) -m pip install --upgrade pip
	$(VENV_PYTHON) -m pip install -r requirements.txt
	$(VENV_PYTHON) -c "import os; os.utime('$(VENV_PYTHON)')"

install: $(VENV_PYTHON)

test: install
	$(VENV_PYTHON) -m pytest -v

build: install
	$(VENV_PYTHON) -m build

clean:
	$(PYTHON) -c "import shutil, glob; [shutil.rmtree(p, True) for p in ['build', 'dist', '.pytest_cache'] + glob.glob('*.egg-info')]"

reset: clean
	$(PYTHON) -c "import shutil; shutil.rmtree('.venv', True)"
	$(MAKE) install
