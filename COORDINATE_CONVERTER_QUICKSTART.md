# Coordinate Converter - Quick Start Guide

## Installation

```bash
# Install dependencies
pip install astropy

# For GUI (optional)
pip install PyGObject
```

## Launch Options

### 1. Launch GUI
```bash
python3 coordinate_converter_main.py --gui
```
- Click on "Convert RA" or "Convert Dec" buttons
- Select conversion direction (HMS↔Decimal or DMS↔Decimal)
- Enter values and see results instantly

### 2. Run Tests
```bash
python3 coordinate_converter_main.py --test
```

### 3. CLI Commands

#### Convert RA: HMS → Decimal
```bash
python3 coordinate_converter_main.py --ra-hms 12 34 56.7
# Output: RA: 12h34m56.700s → 188.736250°
```

#### Convert RA: Decimal → HMS
```bash
python3 coordinate_converter_main.py --ra-decimal 188.736
# Output: RA: 188.736000° → 12h34m56.640s
```

#### Convert Dec: DMS → Decimal
```bash
python3 coordinate_converter_main.py --dec-dms 45 30 15.5
# Output: DEC: +45d30m15.500s → +45.504306°
```

#### Convert Dec: Decimal → DMS
```bash
python3 coordinate_converter_main.py --dec-decimal -45.5
# Output: DEC: -45.500000° → -45d30m00.000s
```

#### Multiple Conversions
```bash
python3 coordinate_converter_main.py --ra-hms 6 45 8.9 --dec-dms -16 42 46
# RA: 06h45m08.900s → 101.287083°
# DEC: -16d42m46.000s → -16.712778°
```

## Output Formats

Add `-f` flag to change output format:

```bash
# Short (default)
python3 coordinate_converter_main.py --ra-hms 12 34 56 -f short

# Long format
python3 coordinate_converter_main.py --ra-hms 12 34 56 -f long

# JSON format
python3 coordinate_converter_main.py --ra-hms 12 34 56 -f json
```

## Python API

```python
from coordinate_converter import CoordinateConverter

converter = CoordinateConverter()

# Convert RA
ra_decimal = converter.ra_to_decimal(12, 34, 56.7)  # → 188.736111°
hours, mins, secs = converter.decimal_to_ra(188.736)  # → (12, 34, 56.639...)

# Convert Dec
dec_decimal = converter.dec_to_decimal(45, 30, 15.5)  # → +45.504306°
degs, mins, secs = converter.decimal_to_dec(-45.5)  # → (-45, 30, 0)

# Format output
ra_string = converter.format_ra_string(12, 34, 56.7)  # → "12h34m56.700s"
dec_string = converter.format_dec_string(45, 30, 15.5)  # → "+45d30m15.500s"

# Parse input
ra_h, ra_m, ra_s = converter.parse_ra_string("12:34:56.7")  # → (12, 34, 56.7)
dec_d, dec_m, dec_s = converter.parse_dec_string("-45d30m15.5s")  # → (-45, 30, 15.5)
```

## Real-World Examples

### Sirius (Alpha Canis Majoris)
```bash
python3 coordinate_converter_main.py --ra-hms 6 45 8.9 --dec-dms -16 42 46
# RA: 06h45m08.900s → 101.287083°
# DEC: -16d42m46.000s → -16.712778°
```

### Polaris (North Star)
```bash
python3 coordinate_converter_main.py --ra-hms 2 31 49 --dec-dms 89 15 51
# RA: 02h31m49.000s → 37.954167°
# DEC: +89d15m51.000s → +89.264167°
```

### Betelgeuse (Alpha Orionis)
```bash
python3 coordinate_converter_main.py --ra-hms 5 55 10.3 --dec-dms 7 24 25.4
# RA: 05h55m10.300s → 88.792917°
# DEC: +07d24m25.400s → +7.407056°
```

## GUI Features

- **Real-time Conversion**: Results update instantly
- **Error Messages**: Clear red errors for invalid input
- **Direction Toggle**: Easy switching between conversion directions
- **Copy-Paste Ready**: Click on results to select and copy
- **Clear All**: Reset all fields with one button

## Common Values Reference

### RA Reference Points
- 0h = 0° (right) on celestial equator
- 6h = 90° (north celestial pole direction)
- 12h = 180° (left)
- 18h = 270° (south celestial pole direction)

### Dec Reference Points
- -90° = South Celestial Pole
- 0° = Celestial Equator
- +90° = North Celestial Pole

## Troubleshooting

**"Module not found" error**
```bash
# Make sure dependencies are installed
pip install astropy
pip install PyGObject
```

**GUI won't launch**
```bash
# Ensure GTK is installed
# Ubuntu/Debian:
sudo apt-get install python3-gi gir1.2-gtk-3.0

# macOS with Homebrew:
brew install gtk+3 python-gobject3
```

**Test failures**
```bash
# Run tests with verbose output
python3 -m unittest TEST/test_coordinate_converter.py -v
```

## Input Validation

- **RA degrees**: 0-360 (or 0-24 hours)
- **RA minutes**: 0-59
- **RA seconds**: 0-59.999...
- **Dec degrees**: -90 to +90
- **Dec minutes**: 0-59
- **Dec seconds**: 0-59.999...

Invalid inputs trigger clear error messages.

## Performance

- **Single conversion**: < 1ms
- **GUI startup**: ~0.5-1 second
- **CLI startup**: ~0.1 second
- **Test suite**: ~0.004 seconds (29 tests)

## File Structure

```
.
├── coordinate_converter.py              # Core module
├── coordinate_converter_gui.py           # GTK GUI
├── coordinate_converter_cli.py           # CLI interface
├── coordinate_converter_main.py          # Main entry point
├── COORDINATE_CONVERTER_README.md        # Full documentation
├── COORDINATE_CONVERTER_SUMMARY.md       # Creation summary
├── COORDINATE_CONVERTER_QUICKSTART.md    # This file
└── TEST/
    └── test_coordinate_converter.py     # Unit tests
```

## Support

For detailed documentation, see [COORDINATE_CONVERTER_README.md](COORDINATE_CONVERTER_README.md)
For creation details, see [COORDINATE_CONVERTER_SUMMARY.md](COORDINATE_CONVERTER_SUMMARY.md)
