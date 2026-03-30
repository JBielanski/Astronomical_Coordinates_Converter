#!/usr/bin/env python3
"""
Astronomical Coordinate Converter

A tool for converting astronomical coordinates between decimal and sexagesimal formats.

Supports:
- Right Ascension (RA): decimal ⟷ hours, minutes, seconds
- Declination (Dec): decimal ⟷ degrees, minutes, seconds

Usage:
  # Launch GTK GUI
  python3 coordinate_converter_main.py --gui

  # Use CLI
  python3 coordinate_converter_main.py --ra-hms 12 34 56.7
  python3 coordinate_converter_main.py --dec-decimal -45.5

  # Run tests
  python3 coordinate_converter_main.py --test
"""

import sys
import os
import argparse
import importlib
from pathlib import Path

# Suppress GTK accessibility bus warnings (non-critical)
# NO_AT_BRIDGE=1 disables the accessibility bridge completely
os.environ['NO_AT_BRIDGE'] = '1'

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Astronomical Coordinate Converter",
        add_help=True
    )

    # Create mode selection group
    mode_group = parser.add_argument_group('Mode')
    mode_parser = mode_group.add_mutually_exclusive_group(required=False)
    mode_parser.add_argument(
        "--gui",
        action="store_true",
        help="Launch GTK graphical user interface"
    )
    mode_parser.add_argument(
        "--test",
        action="store_true",
        help="Run unit tests"
    )

    # CLI argument group
    cli_group = parser.add_argument_group('Right Ascension (RA)')
    cli_group.add_argument(
        "--ra-hms",
        nargs=3,
        type=float,
        metavar=("HOURS", "MINUTES", "SECONDS"),
        help="Convert RA from hours, minutes, seconds to decimal degrees"
    )
    cli_group.add_argument(
        "--ra-decimal",
        type=float,
        metavar="DEGREES",
        help="Convert RA from decimal degrees to hours, minutes, seconds"
    )

    # Dec argument group
    dec_group = parser.add_argument_group('Declination (Dec)')
    dec_group.add_argument(
        "--dec-dms",
        nargs=3,
        type=float,
        metavar=("DEGREES", "MINUTES", "SECONDS"),
        help="Convert Dec from degrees, minutes, seconds to decimal degrees"
    )
    dec_group.add_argument(
        "--dec-decimal",
        type=float,
        metavar="DEGREES",
        help="Convert Dec from decimal degrees to degrees, minutes, seconds"
    )

    # CLI-specific arguments
    parser.add_argument(
        "-f", "--format",
        choices=["short", "long", "json"],
        default="short",
        help="Output format for CLI (default: short)"
    )

    args = parser.parse_args()

    # Determine if CLI args are provided
    cli_args_provided = any([args.ra_hms, args.ra_decimal, args.dec_dms, args.dec_decimal])

    # If no mode specified and no CLI args provided, show help
    if not args.gui and not args.test and not cli_args_provided:
        parser.print_help()
        return 1

    # Handle GUI mode
    if args.gui:
        try:
            from coordinate_converter_gui import CoordinateConverterGUI
            gui = CoordinateConverterGUI()
            gui.run()
            return 0
        except ImportError as e:
            print(f"Error: Could not import GTK GUI module: {e}", file=sys.stderr)
            print("Make sure PyGObject is installed: pip install PyGObject", file=sys.stderr)
            return 1
        except Exception as e:
            print(f"Error launching GUI: {e}", file=sys.stderr)
            return 1

    # Handle test mode
    if args.test:
        try:
            import unittest

            loader = unittest.TestLoader()

            # Load tests by module name so test mode works both from the
            # source tree and from a packaged .pyz archive.
            test_module = importlib.import_module("TEST.test_coordinate_converter")
            suite = loader.loadTestsFromModule(test_module)

            runner = unittest.TextTestRunner(verbosity=2)
            result = runner.run(suite)
            return 0 if result.wasSuccessful() else 1
        except Exception as e:
            print(f"Error running tests: {e}", file=sys.stderr)
            return 1

    # Handle CLI conversions
    if cli_args_provided:
        try:
            from coordinate_converter import CoordinateConverter
            converter = CoordinateConverter()
            results = {}

            # Convert RA if requested
            if args.ra_hms:
                hours, minutes, seconds = args.ra_hms
                decimal = converter.ra_to_decimal(hours, minutes, seconds)
                results['ra'] = {
                    'input': f"{int(hours):02d}h{int(minutes):02d}m{seconds:06.3f}s",
                    'output': f"{decimal:.6f}°",
                    'decimal': decimal
                }
            elif args.ra_decimal:
                hours, minutes, seconds = converter.decimal_to_ra(args.ra_decimal)
                formatted = converter.format_ra_string(hours, minutes, seconds)
                results['ra'] = {
                    'input': f"{args.ra_decimal:.6f}°",
                    'output': formatted,
                    'hms': (hours, minutes, seconds)
                }

            # Convert Dec if requested
            if args.dec_dms:
                degrees, minutes, seconds = args.dec_dms
                decimal = converter.dec_to_decimal(degrees, minutes, seconds)
                results['dec'] = {
                    'input': converter.format_dec_string(int(degrees), int(minutes), seconds),
                    'output': f"{decimal:+.6f}°",
                    'decimal': decimal
                }
            elif args.dec_decimal:
                degrees, minutes, seconds = converter.decimal_to_dec(args.dec_decimal)
                formatted = converter.format_dec_string(degrees, minutes, seconds)
                results['dec'] = {
                    'input': f"{args.dec_decimal:+.6f}°",
                    'output': formatted,
                    'dms': (degrees, minutes, seconds)
                }

            # Output results
            if not results:
                print("No conversions specified. Use --gui, --test, or provide coordinate arguments.", file=sys.stderr)
                return 1

            if args.format == "json":
                import json
                print(json.dumps(results, indent=2))
            elif args.format == "long":
                for coord_type, data in results.items():
                    print(f"\n{coord_type.upper()}:")
                    print(f"  Input:  {data['input']}")
                    print(f"  Output: {data['output']}")
            else:  # short format
                for coord_type, data in results.items():
                    print(f"{coord_type.upper()}: {data['input']} → {data['output']}")

            return 0

        except ValueError as e:
            print(f"Error: {str(e)}", file=sys.stderr)
            return 1
        except Exception as e:
            print(f"Unexpected error: {e}", file=sys.stderr)
            return 1

    # If we get here, no valid mode was selected
    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
