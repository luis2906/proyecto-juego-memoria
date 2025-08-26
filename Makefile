VENV=.venv
PYTHON=$(VENV)/bin/python
PIP=$(VENV)/bin/pip

.PHONY: venv run freeze clean build-exe

venv:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

run: venv
	$(PYTHON) selector.py

freeze: venv
	$(PIP) freeze > requirements.txt

clean:
	rm -rf $(VENV) dist build __pycache__ *.spec

build-exe: venv
	$(VENV)/bin/pyinstaller --onefile --windowed selector.py

run-exe: build-exe
	./dist/selector