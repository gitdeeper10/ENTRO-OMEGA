# ENTRO-OMEGA (E-LAB-10) Makefile

.PHONY: install test clean build deploy docs help

help:
	@echo "ENTRO-OMEGA (E-LAB-10) Commands:"
	@echo "  make install   - Install package"
	@echo "  make test      - Run unit tests"
	@echo "  make coverage  - Run tests with coverage"
	@echo "  make clean     - Remove build artifacts"
	@echo "  make build     - Build PyPI package"
	@echo "  make deploy    - Upload to PyPI"
	@echo "  make format    - Format code with black"
	@echo "  make run       - Run simulation"

install:
	pip install -e .[dev]
	pre-commit install

test:
	pytest tests/ -v

coverage:
	pytest tests/ -v --cov=entro_omega --cov-report=html

clean:
	rm -rf build/ dist/ *.egg-info/ .pytest_cache/ .coverage htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true

build: clean
	python -m build

deploy:
	twine upload dist/*

format:
	black entro_omega/ tests/
	isort entro_omega/ tests/

run:
	python bin/run_simulation.py --steps 1000 --theta_base 0.55 --gamma 0.40

all: clean install test build
