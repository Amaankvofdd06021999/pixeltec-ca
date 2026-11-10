PYTHON ?= python3
PORT ?= 8080

.PHONY: build check serve artwork package

build:
	$(PYTHON) src/build.py

check: build
	$(PYTHON) src/check.py

serve: build
	$(PYTHON) -m http.server $(PORT) --directory dist

artwork:
	$(PYTHON) src/export_artwork.py

package: check artwork
	$(PYTHON) src/package_download.py
