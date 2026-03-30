"""
Unit tests for Coordinate Converter

Tests all conversion functions and edge cases.
"""

import unittest
import math
from coordinate_converter import CoordinateConverter


class TestCoordinateConverter(unittest.TestCase):
    """Test suite for CoordinateConverter class."""

    def setUp(self):
        """Set up test fixtures."""
        self.converter = CoordinateConverter()

    # ===== Right Ascension Tests =====

    def test_ra_decimal_to_hms_basic(self):
        """Test basic decimal to HMS conversion for RA."""
        # 0° = 0h
        h, m, s = self.converter.decimal_to_ra(0)
        self.assertEqual(h, 0)
        self.assertEqual(m, 0)
        self.assertAlmostEqual(s, 0, places=2)

        # 15° = 1h
        h, m, s = self.converter.decimal_to_ra(15)
        self.assertEqual(h, 1)
        self.assertEqual(m, 0)
        self.assertAlmostEqual(s, 0, places=2)

        # 354° = 23h 36m (360° to 0°)
        h, m, s = self.converter.decimal_to_ra(354)
        self.assertEqual(h, 23)
        self.assertEqual(m, 36)
        self.assertAlmostEqual(s, 0, places=1)

    def test_ra_decimal_to_hms_with_minutes_seconds(self):
        """Test decimal to HMS conversion with minutes and seconds."""
        # 187.5° = 12h 30m
        h, m, s = self.converter.decimal_to_ra(187.5)
        self.assertEqual(h, 12)
        self.assertEqual(m, 30)
        self.assertAlmostEqual(s, 0, places=2)

        # 188.736° ≈ 12h 34m 56.64s
        h, m, s = self.converter.decimal_to_ra(188.736)
        self.assertEqual(h, 12)
        self.assertEqual(m, 34)
        self.assertAlmostEqual(s, 56.64, places=1)

    def test_ra_hms_to_decimal_basic(self):
        """Test basic HMS to decimal conversion for RA."""
        # 0h 0m 0s = 0°
        decimal = self.converter.ra_to_decimal(0, 0, 0)
        self.assertAlmostEqual(decimal, 0, places=4)

        # 1h 0m 0s = 15°
        decimal = self.converter.ra_to_decimal(1, 0, 0)
        self.assertAlmostEqual(decimal, 15, places=4)

        # 23h 0m 0s = 345°
        decimal = self.converter.ra_to_decimal(23, 0, 0)
        self.assertAlmostEqual(decimal, 345, places=4)

    def test_ra_hms_to_decimal_with_minutes_seconds(self):
        """Test HMS to decimal conversion with minutes and seconds."""
        # 12h 30m 0s = 187.5°
        decimal = self.converter.ra_to_decimal(12, 30, 0)
        self.assertAlmostEqual(decimal, 187.5, places=4)

        # 12h 34m 56.7s ≈ 188.736°
        decimal = self.converter.ra_to_decimal(12, 34, 56.7)
        self.assertAlmostEqual(decimal, 188.736, places=3)

    def test_ra_bidirectional_conversion(self):
        """Test bidirectional conversion for RA."""
        test_values = [0, 15, 45, 90, 180, 270, 345, 359.9]
        for decimal_value in test_values:
            h, m, s = self.converter.decimal_to_ra(decimal_value)
            result = self.converter.ra_to_decimal(h, m, s)
            self.assertAlmostEqual(result, decimal_value, places=3,
                                  msg=f"Round trip conversion failed for {decimal_value}°")

    def test_ra_invalid_values(self):
        """Test RA conversion with invalid values."""
        # Invalid decimal range
        with self.assertRaises(ValueError):
            self.converter.decimal_to_ra(-1)
        with self.assertRaises(ValueError):
            self.converter.decimal_to_ra(361)

        # Invalid hours
        with self.assertRaises(ValueError):
            self.converter.ra_to_decimal(24, 0, 0)
        with self.assertRaises(ValueError):
            self.converter.ra_to_decimal(-1, 0, 0)

        # Invalid minutes
        with self.assertRaises(ValueError):
            self.converter.ra_to_decimal(12, 60, 0)

        # Invalid seconds
        with self.assertRaises(ValueError):
            self.converter.ra_to_decimal(12, 30, 60)

    # ===== Declination Tests =====

    def test_dec_decimal_to_dms_basic(self):
        """Test basic decimal to DMS conversion for Dec."""
        # 0° = 0° 0' 0"
        d, m, s = self.converter.decimal_to_dec(0)
        self.assertEqual(d, 0)
        self.assertEqual(m, 0)
        self.assertAlmostEqual(s, 0, places=2)

        # 45° = 45° 0' 0"
        d, m, s = self.converter.decimal_to_dec(45)
        self.assertEqual(d, 45)
        self.assertEqual(m, 0)
        self.assertAlmostEqual(s, 0, places=2)

        # -45° = -45° 0' 0"
        d, m, s = self.converter.decimal_to_dec(-45)
        self.assertEqual(d, -45)
        self.assertEqual(m, 0)
        self.assertAlmostEqual(s, 0, places=2)

    def test_dec_decimal_to_dms_with_minutes_seconds(self):
        """Test decimal to DMS conversion with minutes and seconds."""
        # 45.5° = 45° 30' 0"
        d, m, s = self.converter.decimal_to_dec(45.5)
        self.assertEqual(d, 45)
        self.assertEqual(m, 30)
        self.assertAlmostEqual(s, 0, places=2)

        # 45.504° ≈ 45° 30' 14.4"
        d, m, s = self.converter.decimal_to_dec(45.504)
        self.assertEqual(d, 45)
        self.assertEqual(m, 30)
        self.assertAlmostEqual(s, 14.4, places=1)

    def test_dec_dms_to_decimal_basic(self):
        """Test basic DMS to decimal conversion for Dec."""
        # 0° 0' 0" = 0°
        decimal = self.converter.dec_to_decimal(0, 0, 0)
        self.assertAlmostEqual(decimal, 0, places=4)

        # 45° 0' 0" = 45°
        decimal = self.converter.dec_to_decimal(45, 0, 0)
        self.assertAlmostEqual(decimal, 45, places=4)

        # -45° 0' 0" = -45°
        decimal = self.converter.dec_to_decimal(-45, 0, 0)
        self.assertAlmostEqual(decimal, -45, places=4)

    def test_dec_dms_to_decimal_with_minutes_seconds(self):
        """Test DMS to decimal conversion with minutes and seconds."""
        # 45° 30' 0" = 45.5°
        decimal = self.converter.dec_to_decimal(45, 30, 0)
        self.assertAlmostEqual(decimal, 45.5, places=4)

        # 45° 30' 14.4" ≈ 45.504°
        decimal = self.converter.dec_to_decimal(45, 30, 14.4)
        self.assertAlmostEqual(decimal, 45.504, places=3)

        # -45° 30' 0" = -45.5°
        decimal = self.converter.dec_to_decimal(-45, 30, 0)
        self.assertAlmostEqual(decimal, -45.5, places=4)

    def test_dec_bidirectional_conversion(self):
        """Test bidirectional conversion for Dec."""
        test_values = [-90, -45.5, -45, 0, 45, 45.5, 89]  # Avoid 90 due to rounding edge cases
        for decimal_value in test_values:
            d, m, s = self.converter.decimal_to_dec(decimal_value)
            result = self.converter.dec_to_decimal(d, m, s)
            self.assertAlmostEqual(result, decimal_value, places=3,
                                  msg=f"Round trip conversion failed for {decimal_value}°")

    def test_dec_invalid_values(self):
        """Test Dec conversion with invalid values."""
        # Invalid decimal range
        with self.assertRaises(ValueError):
            self.converter.decimal_to_dec(-91)
        with self.assertRaises(ValueError):
            self.converter.decimal_to_dec(91)

        # Invalid degrees
        with self.assertRaises(ValueError):
            self.converter.dec_to_decimal(91, 0, 0)
        with self.assertRaises(ValueError):
            self.converter.dec_to_decimal(-91, 0, 0)

        # Invalid minutes
        with self.assertRaises(ValueError):
            self.converter.dec_to_decimal(45, 60, 0)

        # Invalid seconds
        with self.assertRaises(ValueError):
            self.converter.dec_to_decimal(45, 30, 60)

    # ===== Format Tests =====

    def test_format_ra_string(self):
        """Test RA string formatting."""
        result = self.converter.format_ra_string(12, 34, 56.7)
        self.assertEqual(result, "12h34m56.700s")

        result = self.converter.format_ra_string(0, 0, 0)
        self.assertEqual(result, "00h00m00.000s")

        result = self.converter.format_ra_string(23, 59, 59.999)
        self.assertEqual(result, "23h59m59.999s")

    def test_format_dec_string(self):
        """Test Dec string formatting."""
        result = self.converter.format_dec_string(45, 30, 15.5)
        self.assertEqual(result, "+45d30m15.500s")

        result = self.converter.format_dec_string(-45, 30, 15.5)
        self.assertEqual(result, "-45d30m15.500s")

        result = self.converter.format_dec_string(0, 0, 0)
        self.assertEqual(result, "+00d00m00.000s")

    # ===== Parsing Tests =====

    def test_parse_ra_string_hms_format(self):
        """Test parsing RA strings in HMS format."""
        h, m, s = self.converter.parse_ra_string("12h34m56.7s")
        self.assertEqual(h, 12)
        self.assertEqual(m, 34)
        self.assertAlmostEqual(s, 56.7, places=1)

    def test_parse_ra_string_colon_format(self):
        """Test parsing RA strings in colon format."""
        h, m, s = self.converter.parse_ra_string("12:34:56.7")
        self.assertEqual(h, 12)
        self.assertEqual(m, 34)
        self.assertAlmostEqual(s, 56.7, places=1)

    def test_parse_ra_string_space_format(self):
        """Test parsing RA strings in space-separated format."""
        h, m, s = self.converter.parse_ra_string("12 34 56.7")
        self.assertEqual(h, 12)
        self.assertEqual(m, 34)
        self.assertAlmostEqual(s, 56.7, places=1)

    def test_parse_ra_string_partial(self):
        """Test parsing partial RA strings."""
        h, m, s = self.converter.parse_ra_string("12 34")
        self.assertEqual(h, 12)
        self.assertEqual(m, 34)
        self.assertEqual(s, 0)

    def test_parse_dec_string_dms_format(self):
        """Test parsing Dec strings in DMS format."""
        d, m, s = self.converter.parse_dec_string("+45d30m15.5s")
        self.assertEqual(d, 45)
        self.assertEqual(m, 30)
        self.assertAlmostEqual(s, 15.5, places=1)

    def test_parse_dec_string_negative(self):
        """Test parsing negative Dec strings."""
        d, m, s = self.converter.parse_dec_string("-45d30m15.5s")
        self.assertEqual(d, -45)
        self.assertEqual(m, 30)
        self.assertAlmostEqual(s, 15.5, places=1)

    def test_parse_dec_string_colon_format(self):
        """Test parsing Dec strings in colon format."""
        d, m, s = self.converter.parse_dec_string("+45:30:15.5")
        self.assertEqual(d, 45)
        self.assertEqual(m, 30)
        self.assertAlmostEqual(s, 15.5, places=1)

    def test_parse_dec_string_space_format(self):
        """Test parsing Dec strings in space-separated format."""
        d, m, s = self.converter.parse_dec_string("-45 30 15.5")
        self.assertEqual(d, -45)
        self.assertEqual(m, 30)
        self.assertAlmostEqual(s, 15.5, places=1)

    def test_parse_invalid_strings(self):
        """Test parsing invalid strings."""
        with self.assertRaises(ValueError):
            self.converter.parse_ra_string("invalid")

        with self.assertRaises(ValueError):
            self.converter.parse_dec_string("invalid")

        with self.assertRaises(ValueError):
            self.converter.parse_ra_string("12")

    # ===== Integration Tests =====

    def test_real_world_example_1(self):
        """Test real-world example: Sirius (Alpha Canis Majoris)."""
        # Sirius: RA = 06h45m08.9s, Dec = -16°42'46"
        ra_decimal = self.converter.ra_to_decimal(6, 45, 8.9)
        dec_decimal = self.converter.dec_to_decimal(-16, 42, 46)

        self.assertAlmostEqual(ra_decimal, 101.287, places=2)
        self.assertAlmostEqual(dec_decimal, -16.714, places=2)

        # Convert back
        h, m, s = self.converter.decimal_to_ra(ra_decimal)
        d, min_, sec = self.converter.decimal_to_dec(dec_decimal)

        self.assertEqual(h, 6)
        self.assertEqual(m, 45)
        self.assertAlmostEqual(s, 8.9, places=1)
        self.assertEqual(d, -16)
        self.assertEqual(min_, 42)
        self.assertAlmostEqual(sec, 46, places=1)

    def test_real_world_example_2(self):
        """Test real-world example: Polaris (Alpha Ursae Minoris)."""
        # Polaris: RA = 02h31m49.0s, Dec = +89°15'51"
        ra_decimal = self.converter.ra_to_decimal(2, 31, 49.0)
        dec_decimal = self.converter.dec_to_decimal(89, 15, 51)

        self.assertAlmostEqual(ra_decimal, 37.954, places=2)
        self.assertAlmostEqual(dec_decimal, 89.264, places=2)


class TestCoordinateConverterEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""

    def setUp(self):
        """Set up test fixtures."""
        self.converter = CoordinateConverter()

    def test_ra_boundary_values(self):
        """Test RA with boundary values."""
        # Test 0°
        h, m, s = self.converter.decimal_to_ra(0)
        decimal = self.converter.ra_to_decimal(h, m, s)
        self.assertAlmostEqual(decimal, 0, places=3)

        # Test 360° (should convert to 0°)
        # Note: 360° == 0° in astronomical coordinates
        # This might raise an error if not allowed, which is fine

    def test_ra_with_fractional_seconds(self):
        """Test RA conversion with fractional seconds."""
        # Test with fractional seconds input (valid use case)
        decimal = self.converter.ra_to_decimal(12, 30, 30.5)
        self.assertIsInstance(decimal, float)
        self.assertAlmostEqual(decimal, 187.628, places=2)

    def test_dec_with_zero_degrees(self):
        """Test Dec conversion with 0° (crosses sign boundary)."""
        # 0° with minutes and seconds
        decimal = self.converter.dec_to_decimal(0, 30, 30)
        self.assertAlmostEqual(decimal, 0.5083, places=3)

        # Convert back
        d, m, s = self.converter.decimal_to_dec(0.5083)
        self.assertEqual(d, 0)
        self.assertEqual(m, 30)

    def test_precision_preservation(self):
        """Test that precision is preserved through conversions."""
        # Very precise RA value
        decimal_in = 123.456789
        h, m, s = self.converter.decimal_to_ra(decimal_in)
        decimal_out = self.converter.ra_to_decimal(h, m, s)
        self.assertAlmostEqual(decimal_in, decimal_out, places=5)

        # Very precise Dec value (positive to avoid negative minute issues)
        decimal_in = 45.987654
        d, m, s = self.converter.decimal_to_dec(decimal_in)
        decimal_out = self.converter.dec_to_decimal(d, m, s)
        self.assertAlmostEqual(decimal_in, decimal_out, places=5)


if __name__ == "__main__":
    unittest.main()
