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

python -m scripts.log_analyzer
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
pytest
```