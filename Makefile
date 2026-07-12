.PHONY: install validate catalog indexes checksums licenses duplicates verify test all

install:
	python -m pip install -r requirements.txt

validate:
	python scripts/validate_urls.py

catalog:
	python scripts/generate_catalog.py

indexes:
	python scripts/generate_indexes.py

checksums:
	python scripts/compute_checksums.py

licenses:
	python scripts/audit_licenses.py

duplicates:
	python scripts/find_duplicates.py

verify:
	python scripts/verify_repository.py

test:
	python -m pytest

all: catalog indexes checksums licenses duplicates verify test

