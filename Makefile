# Makefile for Astronomical Coordinate Converter
#
# Build methods (choose one):
#   make build          - zipapp  : stdlib .pyz bundle (no extra deps, needs Python+astropy on target)
#   make build-shiv     - shiv    : self-contained .pyz with bundled deps (pip install shiv)
#   make build-nuitka   - nuitka  : compiled native binary              (pip install nuitka)
#
# Other targets:
#   make test           - Run unit tests
#   make install-deps   - Install runtime Python dependencies
#   make install-shiv   - Install shiv build tool
#   make install-nuitka - Install nuitka build tool
#   make venv           - Create a local .venv virtual environment
#   make dist           - Build (zipapp) + create .tar.gz archive
#   make clean          - Remove build artefacts
#   make help           - Show this help

PYTHON        ?= python3
PACKAGE_NAME  := coordinate_converter
MAIN_SCRIPT   := coordinate_converter_main.py
DIST_DIR      := dist
BUILD_DIR     := build
ZIPAPP_SRC_DIR := $(BUILD_DIR)/zipapp_src
VENV_DIR      := .venv
TEST_DIR      := TEST

.PHONY: all build build-shiv build-nuitka test \
        install-deps install-shiv install-nuitka \
        venv dist clean help

# Default target
all: build

# ── Help ─────────────────────────────────────────────────────────────────────
help:
	@echo ""
	@echo "Astronomical Coordinate Converter — build targets"
	@echo ""
	@echo "  make / make build    Build .pyz bundle via zipapp (stdlib, no extra deps)"
	@echo "  make build-shiv      Build self-contained .pyz via shiv (pip install shiv)"
	@echo "  make build-nuitka    Compile native binary via nuitka (pip install nuitka)"
	@echo "  make test            Run unit test suite"
	@echo "  make install-deps    Install runtime Python packages (astropy, PyGObject)"
	@echo "  make install-shiv    Install shiv build tool"
	@echo "  make install-nuitka  Install nuitka build tool"
	@echo "  make venv            Create local .venv virtual environment"
	@echo "  make dist            Build (zipapp) + package into a .tar.gz archive"
	@echo "  make clean           Remove all build artefacts"
	@echo "  make help            Show this message"
	@echo ""

# ── Virtual environment ───────────────────────────────────────────────────────
# --system-site-packages gives the venv access to system-installed gi (PyGObject/GTK)
venv:
	$(PYTHON) -m venv --system-site-packages $(VENV_DIR)
	$(VENV_DIR)/bin/pip install --upgrade pip
	@echo ""
	@echo "Virtual environment created at $(VENV_DIR)/"
	@echo "Activate with:  source $(VENV_DIR)/bin/activate"
	@echo ""

# ── Dependencies ─────────────────────────────────────────────────────────────
# On Debian/Ubuntu, PyGObject (gi) must come from apt — pip install PyGObject
# is unreliable when GTK native libraries are managed by the system.
install-deps:
	@echo "Installing system GTK/GObject libraries (requires sudo)..."
	sudo apt-get install -y python3-gi python3-gi-cairo gir1.2-gtk-3.0 libgirepository1.0-dev
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install astropy
	@echo "Runtime dependencies installed."

install-shiv:
	$(PYTHON) -m pip install shiv
	@echo "shiv installed."

install-nuitka:
	$(PYTHON) -m pip install nuitka
	@echo "nuitka installed."

# ── Build: zipapp (stdlib, no extra tools needed) ────────────────────────────
# Creates dist/coordinate_converter.pyz — requires Python + astropy on the target system.
# Run with:  python3 dist/coordinate_converter.pyz --gui
build: $(MAIN_SCRIPT)
	rm -rf $(ZIPAPP_SRC_DIR)
	mkdir -p $(DIST_DIR) $(ZIPAPP_SRC_DIR)/$(TEST_DIR)
	cp __main__.py __init__.py coordinate_converter.py coordinate_converter_cli.py coordinate_converter_gui.py coordinate_converter_main.py $(ZIPAPP_SRC_DIR)/
	cp $(TEST_DIR)/test_coordinate_converter.py $(ZIPAPP_SRC_DIR)/$(TEST_DIR)/
	$(PYTHON) -m zipapp $(ZIPAPP_SRC_DIR) \
		--python "/usr/bin/env python3" \
		--output $(DIST_DIR)/$(PACKAGE_NAME).pyz \
		--compress
	chmod +x $(DIST_DIR)/$(PACKAGE_NAME).pyz
	@echo ""
	@echo "Bundle ready: $(DIST_DIR)/$(PACKAGE_NAME).pyz"
	@echo "Run with:     python3 $(DIST_DIR)/$(PACKAGE_NAME).pyz --gui"
	@echo ""

# ── Build: shiv (self-contained .pyz with bundled deps) ──────────────────────
# Creates dist/coordinate_converter — self-contained, only Python interpreter needed.
# Run with:  ./dist/coordinate_converter --gui
build-shiv: $(MAIN_SCRIPT)
	mkdir -p $(DIST_DIR)
	$(PYTHON) -m shiv \
		--python "/usr/bin/env python3" \
		--compressed \
		--entry-point $(MAIN_MODULE) \
		--output-file $(DIST_DIR)/$(PACKAGE_NAME) \
		astropy
	chmod +x $(DIST_DIR)/$(PACKAGE_NAME)
	@echo ""
	@echo "Bundle ready: $(DIST_DIR)/$(PACKAGE_NAME)"
	@echo "Run with:     ./$(DIST_DIR)/$(PACKAGE_NAME) --gui"
	@echo ""

# ── Build: nuitka (compiled native binary) ───────────────────────────────────
# Creates dist/coordinate_converter — fully compiled, no Python required on target.
# Run with:  ./dist/coordinate_converter --gui
build-nuitka: $(MAIN_SCRIPT)
	mkdir -p $(DIST_DIR)
	$(PYTHON) -m nuitka \
		--onefile \
		--output-filename=$(PACKAGE_NAME) \
		--output-dir=$(DIST_DIR) \
		--follow-imports \
		--include-package=astropy \
		--assume-yes-for-downloads \
		$(MAIN_SCRIPT)
	@echo ""
	@echo "Binary ready: $(DIST_DIR)/$(PACKAGE_NAME)"
	@echo "Run with:     ./$(DIST_DIR)/$(PACKAGE_NAME) --gui"
	@echo ""

# ── Tests ─────────────────────────────────────────────────────────────────────
test:
	$(PYTHON) -m unittest discover \
		--start-directory $(TEST_DIR) \
		--pattern "test_*.py" \
		--verbose

# ── Distribution archive ──────────────────────────────────────────────────────
dist: build
	tar -czf $(DIST_DIR)/$(PACKAGE_NAME).tar.gz \
		-C $(DIST_DIR) $(PACKAGE_NAME).pyz
	@echo "Distribution archive: $(DIST_DIR)/$(PACKAGE_NAME).tar.gz"

# ── Clean ─────────────────────────────────────────────────────────────────────
clean:
	rm -rf $(DIST_DIR) $(BUILD_DIR) *.spec $(PACKAGE_NAME).build $(PACKAGE_NAME).dist
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -name "*.pyc" -delete
	@echo "Build artefacts removed."
