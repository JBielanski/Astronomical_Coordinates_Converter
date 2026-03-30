"""
Command Line Interface for Coordinate Converter

Allows conversion of astronomical coordinates from the command line.
"""

import argparse
import sys
from coordinate_converter import CoordinateConverter


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Convert astronomical coordinates between decimal and sexagesimal formats",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert RA from HMS to decimal
  %(prog)s --ra-hms 12 34 56.7

  # Convert RA from decimal to HMS
  %(prog)s --ra-decimal 188.736

  # Convert Dec from DMS to decimal
  %(prog)s --dec-dms 45 30 15.5

  # Convert Dec from decimal to DMS
  %(prog)s --dec-decimal -45.504

  # Convert both coordinates
  %(prog)s --ra-hms 12 34 56.7 --dec-dms 45 30 15.5
        """
    )

    # RA argument group
    ra_group = parser.add_argument_group("Right Ascension (RA)")
    ra_input = ra_group.add_mutually_exclusive_group()
    ra_input.add_argument(
        "--ra-hms",
        nargs=3,
        type=float,
        metavar=("HOURS", "MINUTES", "SECONDS"),
        help="Convert RA from hours, minutes, seconds to decimal degrees"
    )
    ra_input.add_argument(
        "--ra-decimal",
        type=float,
        metavar="DEGREES",
        help="Convert RA from decimal degrees to hours, minutes, seconds"
    )

    # Dec argument group
    dec_group = parser.add_argument_group("Declination (Dec)")
    dec_input = dec_group.add_mutually_exclusive_group()
    dec_input.add_argument(
        "--dec-dms",
        nargs=3,
        type=float,
        metavar=("DEGREES", "MINUTES", "SECONDS"),
        help="Convert Dec from degrees, minutes, seconds to decimal degrees"
    )
    dec_input.add_argument(
        "--dec-decimal",
        type=float,
        metavar="DEGREES",
        help="Convert Dec from decimal degrees to degrees, minutes, seconds"
    )

    parser.add_argument(
        "-f", "--format",
        choices=["short", "long", "json"],
        default="short",
        help="Output format (default: short)"
    )

    args = parser.parse_args()

    # Check if at least one conversion is requested
    if not any([args.ra_hms, args.ra_decimal, args.dec_dms, args.dec_decimal]):
        parser.print_help()
        return 1

    converter = CoordinateConverter()
    results = {}

    try:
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
        print(f"Unexpected error: {str(e)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
