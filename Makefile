.PHONY: all check pdf bundle
PYTHON ?= python3

all: check pdf

check:
	$(PYTHON) -B verification/check.py

pdf:
	$(PYTHON) -B verification/build.py

bundle: check
	$(PYTHON) -B verification/build.py --bundle
