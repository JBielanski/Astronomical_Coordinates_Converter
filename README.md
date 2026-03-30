# Astronomical Coordinate Converter

A standalone Python application for converting astronomical coordinates between
decimal and sexagesimal formats.

Supports:
- **Right Ascension (RA)**: decimal degrees ↔ hours / minutes / seconds (HMS)
- **Declination (Dec)**: decimal degrees ↔ degrees / minutes / seconds (DMS)

## Application Preview

### GTK GUI

![Astronomical Coordinate Converter GTK GUI Case 01](Astronomical_Coordinates_Converter/Images/coordinates_converter_gui_01.jpg)
![Astronomical Coordinate Converter GTK GUI Case 02](Astronomical_Coordinates_Converter/Images/coordinates_converter_gui_02.jpg)
### CLI

![Astronomical Coordinate Converter CLI Help](Astronomical_Coordinates_Converter/Images/coordinates_converter_cli_help.jpg)
![Astronomical Coordinate Converter CLI Usage](Astronomical_Coordinates_Converter/Images/coordinates_converter_cli_conversion.jpg)
---

## Directory Structure

```
COORDINATES_CONVERTER/
├── coordinate_converter.py       # Core conversion library (AstroPy-based)
├── coordinate_converter_cli.py   # Command-line interface
├── coordinate_converter_gui.py   # GTK3 graphical interface
├── coordinate_converter_main.py  # Unified entry point (GUI + CLI + tests)
├── __init__.py                   # Package initialiser
├── __main__.py                   # python -m entry point
├── Makefile                      # Build, test, and packaging targets
├── README.md                     # This file
└── TEST/
    └── test_coordinate_converter.py  # Unit test suite (40+ tests)
```

---

## Requirements

| Dependency  | Purpose                        | Install                        |
|-------------|--------------------------------|--------------------------------|
| Python 3.7+ | Runtime                        | —                              |
| AstroPy     | Coordinate calculations        | `pip install astropy`          |
| PyGObject   | GTK3 GUI *(optional)*          | `pip install PyGObject`        |
| PyInstaller | Standalone executable *(build)*| `pip install pyinstaller`      |

On Ubuntu / Debian, GTK system libraries may also be needed:

```bash
sudo apt-get install libgtk-3-0 python3-gi
```

---

## Quick Start

### Build a standalone executable

```bash
make          # installs deps and builds the executable
# Output: dist/coordinate_converter
```

### Run the GUI

```bash
python3 coordinate_converter_main.py --gui
# or after building:
./dist/coordinate_converter --gui
```

### Run CLI conversions

```bash
# HMS → decimal
python3 coordinate_converter_main.py --ra-hms 12 34 56.7
# RA: 12h34m56.700s → 188.736111°

# decimal → HMS
python3 coordinate_converter_main.py --ra-decimal 188.736
# RA: 188.736000° → 12h34m56.639s

# DMS → decimal
python3 coordinate_converter_main.py --dec-dms 45 30 15.5
# DEC: +45d30m15.500s → +45.504306°

# decimal → DMS
python3 coordinate_converter_main.py --dec-decimal -45.5
# DEC: -45.500000° → -45d30m00.000s

# Both coordinates at once
python3 coordinate_converter_main.py --ra-hms 6 45 8.9 --dec-dms -16 42 46

# JSON output
python3 coordinate_converter_main.py --ra-hms 12 34 56.7 -f json

# Long (verbose) output
python3 coordinate_converter_main.py --dec-decimal -45.5 -f long
```

### Run as a Python module

```bash
python3 -m COORDINATES_CONVERTER --gui
```

### Run tests

```bash
make test
# or
python3 -m unittest TEST/test_coordinate_converter.py -v
```

---

## Makefile Targets

| Target           | Description                                       |
|------------------|---------------------------------------------------|
| `make` / `make build` | Build standalone executable with PyInstaller |
| `make test`      | Run the full unit-test suite                      |
| `make install-deps` | Install all Python dependencies               |
| `make venv`      | Create a local `.venv` virtual environment        |
| `make dist`      | Build executable **and** create a `.tar.gz` archive |
| `make clean`     | Remove all build artefacts                        |
| `make help`      | Show available targets                            |

---

## Programmatic API

```python
from coordinate_converter import CoordinateConverter

c = CoordinateConverter()

# RA: HMS → decimal
ra_dec = c.ra_to_decimal(12, 34, 56.7)        # 188.736111°

# RA: decimal → HMS
h, m, s = c.decimal_to_ra(188.736)
print(c.format_ra_string(h, m, s))            # "12h34m56.639s"

# Dec: DMS → decimal
dec_dec = c.dec_to_decimal(45, 30, 15.5)      # 45.504306°

# Dec: decimal → DMS
d, m, s = c.decimal_to_dec(-45.5)
print(c.format_dec_string(d, m, s))           # "-45d30m00.000s"

# Parse strings
h, m, s = c.parse_ra_string("12:34:56.7")
d, m, s = c.parse_dec_string("-45d30m15.5s")
```

---

## Test Suite

```bash
make test
```

The suite covers:

- Bidirectional round-trip conversion (RA and Dec)
- Boundary values: 0°, ±90°, 360°
- Fractional seconds precision
- Negative declination handling
- String parsing (HMS / DMS / colon / space formats)
- Input validation and `ValueError` raising
- Real-world objects: Sirius, Polaris

---

## License

See [LICENSE](LICENSE) in the project root.
