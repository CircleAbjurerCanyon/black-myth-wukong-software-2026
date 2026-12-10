.PHONY: test run install

install:
	pip install -e .

test:
	PYTHONPATH=src python -m unittest discover -s tests -v

run:
	python -m black_myth_wukong_software_2026 --list
# amyx-0caa
