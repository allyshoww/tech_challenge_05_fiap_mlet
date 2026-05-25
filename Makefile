.PHONY: install test lint train serve data clean

install:
	pip install -e ".[dev]"

test:
	pytest tests/ -x --cov=src --cov-report=term-missing --cov-fail-under=60

lint:
	ruff check src/ tests/ evaluation/
	mypy src/ --ignore-missing-imports

train:
	python -m src.models.train

serve:
	uvicorn src.serving.app:app --host 0.0.0.0 --port 8000 --reload

data:
	dvc repro

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
