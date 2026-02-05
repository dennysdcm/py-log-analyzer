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

## Install package in Editable mode

```sh
pip install -e .
pip show log-analyzer
log analyzer
```

## Profile current program

```sh
python -m cProfile -o profile_before.out -m log_analyzer.cli ./app.log
python -m pstats profile_before.out

```