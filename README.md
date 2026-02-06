# Py-Course

## Create a workspace

```sh
python -m venv .venv
```

## Activate workspace

```sh
source .env/Scripts/activate
```

## Run Locally

```sh
python app/main.py
```

## Format code

```sh
black .
```

## Check lint

```sh
ruff check
```

## Run tests

```sh
pytest -v
```
## Run code coverage

```sh
pytest --cov=log_analyzer --cov-report=html
pytest --cov=log_analyzer --cov-report=term-missing
pytest --cov=log_analyzer --cov-fail-under=80
```

## Install package in Editable mode

```sh
pip install -e .
pip show log-analyzer
log-analyzer
```

## Build distribution

```sh
pip install build
python -m build
```

Test installing build artifact

```sh
pip uninstall log-analyzer -y
pip install dist/log_analyzer-0.1.1-py3-none-any.whl

python -c "import log_analyzer; print(log_analyzer)"
pytest
```

## Run log-analyzer command

```sh
LOG_LEVEL=DEBUG log-analyzer app.log --show-info
```

## Profile current program

```sh
python -m cProfile -o profile_before.out -m log_analyzer.cli ./app.log
python -m pstats profile_before.out

```

## CI Best Practice

```sh
pip install -r requirements.txt
pip install -e .
pytest
```