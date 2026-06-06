.PHONY: install test lint format clean run docker-build docker-run

install:
	pip install -r requirements.txt
	pip install -e .

test:
	pytest -v

lint:
	mypy src/
	flake8 src/ tests/

format:
	black src/ tests/
	isort src/ tests/

clean:
	rm -rf __pycache__ .pytest_cache .mypy_cache .cache
	find . -name "*.pyc" -delete
	find . -name "*.db" -delete

run:
	python -m src.server

docker-build:
	docker build -t vegetable-price-mcp-server .

docker-run:
	docker run -it --rm vegetable-price-mcp-server
