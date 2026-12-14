# SPDX-License-Identifier: MIT
.PHONY: all check data pdf bundle
PYTHON ?= python3

all: check pdf

check:
	$(PYTHON) -B verification/check.py

data:
	$(PYTHON) -B verification/check.py --write-data

pdf:
	$(PYTHON) -B verification/build.py

bundle: check
	$(PYTHON) -B verification/build.py --bundle
