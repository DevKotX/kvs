# إعدادات افتراضية
PYTHON ?= python3
VENV   := .venv

# تحديد مسارات التنفيذ حسب النظام
ifeq ($(OS),Windows_NT)
	VENV_PYTHON := $(VENV)/Scripts/python.exe
	VENV_PIP    := $(VENV)/Scripts/pip.exe
	ACTIVATE_HINT := $(VENV)\Scripts\Activate.bat
else
	VENV_PYTHON := $(VENV)/bin/python
	VENV_PIP    := $(VENV)/bin/pip
	ACTIVATE_HINT := source $(VENV)/bin/activate
endif

.PHONY: help venv install freeze run clean reset
.ONESHELL:

help:

venv:
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install --upgrade pip

install: venv
	@if [ -f requirements.txt ]; then \
		$(VENV_PIP) install -r requirements.txt; \
	else \
		echo "error"; \
	fi

freeze:
	$(VENV_PIP) freeze > requirements.txt

clean:
ifeq ($(OS),Windows_NT)
	@if exist $(VENV) rmdir /s /q $(VENV)
else
	rm -rf $(VENV)
endif

reset: clean install
