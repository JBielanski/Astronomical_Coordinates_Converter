"""
Astronomical Coordinate Converter Module

Converts astronomical coordinates between decimal format and:
- Right Ascension (RA): hours, minutes, seconds
- Declination (Dec): degrees, minutes, seconds

Uses AstroPy for calculations.
"""

from astropy.coordinates import Angle
import astropy.units as u
from typing import Tuple, Dict, Union


class CoordinateConverter:
    """
    Converter for astronomical coordinates between decimal and sexagesimal formats.
    """

    @staticmethod
    def decimal_to_ra(decimal_degrees: float) -> Tuple[int, int, float]:
        """
        Convert decimal degrees (RA) to hours, minutes, seconds format.

        Args:
            decimal_degrees: Right Ascension in decimal degrees (0-360)

        Returns:
            Tuple of (hours, minutes, seconds)

        Raises:
            ValueError: If value is outside valid range
        """
        if not (0 <= decimal_degrees <= 360):
            raise ValueError(f"RA decimal value must be between 0 and 360, got {decimal_degrees}")

        # Convert degrees to hours (360 degrees = 24 hours)
        decimal_hours = decimal_degrees / 15.0

        angle = Angle(decimal_hours, unit=u.hourangle)
        hours, minutes, seconds = angle.hms

        return int(hours), int(minutes), float(seconds)

    @staticmethod
    def ra_to_decimal(hours: Union[int, float], minutes: Union[int, float], seconds: Union[int, float]) -> float:
        """
        Convert Right Ascension (hours, minutes, seconds) to decimal degrees.

        Args:
            hours: Hours (0-23)
            minutes: Minutes (0-59)
            seconds: Seconds (0-59.999...)

        Returns:
            Right Ascension in decimal degrees

        Raises:
            ValueError: If values are outside valid ranges
        """
        if not (0 <= hours <= 23):
            raise ValueError(f"RA hours must be between 0 and 23, got {hours}")
        if not (0 <= minutes <= 59):
            raise ValueError(f"RA minutes must be between 0 and 59, got {minutes}")
        if not (0 <= seconds < 60):
            raise ValueError(f"RA seconds must be between 0 and 60, got {seconds}")

        # Convert to hours first, then to angle
        total_hours = float(hours) + float(minutes) / 60.0 + float(seconds) / 3600.0
        angle = Angle(total_hours, unit=u.hourangle)
        # Convert to degrees
        return float(angle.degree)

    @staticmethod
    def decimal_to_dec(decimal_degrees: float) -> Tuple[int, int, float]:
        """
        Convert decimal degrees (Declination) to degrees, minutes, seconds format.

        Args:
            decimal_degrees: Declination in decimal degrees (-90 to +90)

        Returns:
            Tuple of (degrees, minutes, seconds)

        Raises:
            ValueError: If value is outside valid range
        """
        if not (-90 <= decimal_degrees <= 90):
            raise ValueError(f"Dec decimal value must be between -90 and 90, got {decimal_degrees}")

        angle = Angle(decimal_degrees, unit=u.degree)
        degrees, minutes, seconds = angle.dms

        # For negative angles, AstroPy returns negative components
        # Convert to format where only degrees is negative
        if degrees < 0:
            degrees = int(degrees)
            minutes = abs(int(minutes))
            seconds = abs(seconds)
        else:
            degrees = int(degrees)
            minutes = int(minutes)
            seconds = float(seconds)

        return degrees, minutes, seconds

    @staticmethod
    def dec_to_decimal(degrees: Union[int, float], minutes: Union[int, float], seconds: Union[int, float]) -> float:
        """
        Convert Declination (degrees, minutes, seconds) to decimal degrees.

        Args:
            degrees: Degrees (-90 to +90)
            minutes: Minutes (0-59)
            seconds: Seconds (0-59.999...)

        Returns:
            Declination in decimal degrees

        Raises:
            ValueError: If values are outside valid ranges
        """
        if not (-90 <= degrees <= 90):
            raise ValueError(f"Dec degrees must be between -90 and 90, got {degrees}")
        if not (0 <= minutes <= 59):
            raise ValueError(f"Dec minutes must be between 0 and 59, got {minutes}")
        if not (0 <= seconds < 60):
            raise ValueError(f"Dec seconds must be between 0 and 60, got {seconds}")

        # Handle negative declination
        sign = -1 if degrees < 0 else 1
        # Convert to decimal: abs(degrees) + minutes/60 + seconds/3600
        total_degrees = abs(float(degrees)) + float(minutes) / 60.0 + float(seconds) / 3600.0
        return total_degrees * sign

    @staticmethod
    def format_ra_string(hours: int, minutes: int, seconds: float) -> str:
        """
        Format RA components as a readable string.

        Args:
            hours: Hours component
            minutes: Minutes component
            seconds: Seconds component

        Returns:
            Formatted string like "12h34m56.7s"
        """
        return f"{int(hours):02d}h{int(minutes):02d}m{seconds:06.3f}s"

    @staticmethod
    def format_dec_string(degrees: int, minutes: int, seconds: float) -> str:
        """
        Format Declination components as a readable string.

        Args:
            degrees: Degrees component
            minutes: Minutes component
            seconds: Seconds component

        Returns:
            Formatted string like "+12d34m56.7s" or "-12d34m56.7s"
        """
        sign = '+' if degrees >= 0 else '-'
        return f"{sign}{abs(int(degrees)):02d}d{int(minutes):02d}m{seconds:06.3f}s"

    @staticmethod
    def parse_ra_string(ra_string: str) -> Tuple[float, float, float]:
        """
        Parse RA string in various formats.

        Supports formats like:
        - "12h34m56.7s"
        - "12:34:56.7"
        - "12 34 56.7"

        Args:
            ra_string: RA string to parse

        Returns:
            Tuple of (hours, minutes, seconds)
        """
        # Replace common separators with spaces
        ra_string = ra_string.replace('h', ' ').replace(':', ' ').replace('m', ' ').replace('s', '')
        parts = ra_string.split()

        if len(parts) < 2:
            raise ValueError(f"Invalid RA format: {ra_string}")

        try:
            hours = float(parts[0])
            minutes = float(parts[1])
            seconds = float(parts[2]) if len(parts) > 2 else 0.0
            return hours, minutes, seconds
        except ValueError as e:
            raise ValueError(f"Could not parse RA string: {ra_string}") from e

    @staticmethod
    def parse_dec_string(dec_string: str) -> Tuple[float, float, float]:
        """
        Parse Declination string in various formats.

        Supports formats like:
        - "+12d34m56.7s"
        - "-12:34:56.7"
        - "+12 34 56.7"

        Args:
            dec_string: Declination string to parse

        Returns:
            Tuple of (degrees, minutes, seconds)
        """
        # Extract sign
        sign = 1
        if dec_string.startswith('-'):
            sign = -1
            dec_string = dec_string[1:]
        elif dec_string.startswith('+'):
            dec_string = dec_string[1:]

        # Replace common separators with spaces
        dec_string = dec_string.replace('d', ' ').replace(':', ' ').replace('m', ' ').replace('s', '')
        parts = dec_string.split()

        if len(parts) < 2:
            raise ValueError(f"Invalid Dec format: {dec_string}")

        try:
            degrees = float(parts[0]) * sign
            minutes = float(parts[1])
            seconds = float(parts[2]) if len(parts) > 2 else 0.0
            return degrees, minutes, seconds
        except ValueError as e:
            raise ValueError(f"Could not parse Dec string: {dec_string}") from e
