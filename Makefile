.PHONY: install demo test
VENV := .venv
PYTHON := $(VENV)/bin/python
install:
	python3 -m venv $(VENV) && $(VENV)/bin/pip install -r requirements.txt pytest
demo: install
	$(PYTHON) -m ik solve --x 0.3 --y 0.4
test: install
	$(PYTHON) -m pytest tests/ -v
