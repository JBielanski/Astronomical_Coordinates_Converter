"""
Coordinate Converter GUI using GTK3

A graphical user interface for converting astronomical coordinates
between decimal and sexagesimal formats.
"""

import sys
import os

# Suppress accessibility bus warnings (non-critical)
# NO_AT_BRIDGE=1 disables the accessibility bridge completely
os.environ['NO_AT_BRIDGE'] = '1'

try:
    import gi
    gi.require_version('Gtk', '3.0')
    from gi.repository import Gtk, Gdk
except ModuleNotFoundError:
    print(
        "Error: GTK Python bindings (gi / PyGObject) are not available.\n"
        "Install them with:\n"
        "  sudo apt-get install python3-gi python3-gi-cairo gir1.2-gtk-3.0\n"
        "\n"
        "If you are using a virtual environment, recreate it with system packages:\n"
        "  python3 -m venv --system-site-packages .venv",
        file=sys.stderr,
    )
    sys.exit(1)
from coordinate_converter import CoordinateConverter


class CoordinateConverterGUI:
    """GTK GUI for coordinate conversion."""

    def __init__(self):
        """Initialize the GUI."""
        self.converter = CoordinateConverter()
        self.builder = Gtk.Builder()
        self.window = None
        self.setup_ui()

    def setup_ui(self):
        """Create the GTK user interface."""
        self.window = Gtk.Window(type=Gtk.WindowType.TOPLEVEL)
        self.window.set_title("Astronomical Coordinate Converter")
        self.window.set_default_size(600, 500)
        self.window.set_border_width(10)
        self.window.connect("destroy", Gtk.main_quit)

        # Main container
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        self.window.add(main_box)

        # Title
        title = Gtk.Label(label="")
        title.set_markup("<b>Astronomical Coordinate Converter</b>")
        title.set_halign(Gtk.Align.CENTER)
        main_box.pack_start(title, False, False, 0)

        # Separator
        main_box.pack_start(Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL), False, False, 0)

        # ===== RIGHT ASCENSION SECTION =====
        ra_frame = Gtk.Frame(label="Right Ascension (RA)")
        ra_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        ra_box.set_margin_top(10)
        ra_box.set_margin_bottom(10)
        ra_box.set_margin_start(10)
        ra_box.set_margin_end(10)
        ra_frame.add(ra_box)

        # Conversion direction for RA
        ra_direction_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        ra_direction_label = Gtk.Label(label="Convert:", xalign=0)
        self.ra_to_decimal_radio = Gtk.RadioButton(label="HMS → Decimal")
        self.ra_to_sex_radio = Gtk.RadioButton(label="Decimal → HMS", group=self.ra_to_decimal_radio)
        self.ra_to_decimal_radio.set_active(True)
        self.ra_to_decimal_radio.connect("toggled", self.on_ra_direction_changed)
        ra_direction_box.pack_start(ra_direction_label, False, False, 0)
        ra_direction_box.pack_start(self.ra_to_decimal_radio, False, False, 0)
        ra_direction_box.pack_start(self.ra_to_sex_radio, False, False, 0)
        ra_box.pack_start(ra_direction_box, False, False, 0)

        # RA Input fields
        self.ra_input_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        ra_input_label = Gtk.Label(label="Input:", xalign=0)
        ra_input_label.set_size_request(60, -1)
        self.ra_hour_entry = Gtk.Entry()
        self.ra_hour_entry.set_placeholder_text("Hours")
        self.ra_hour_entry.set_width_chars(8)
        self.ra_min_entry = Gtk.Entry()
        self.ra_min_entry.set_placeholder_text("Minutes")
        self.ra_min_entry.set_width_chars(8)
        self.ra_sec_entry = Gtk.Entry()
        self.ra_sec_entry.set_placeholder_text("Seconds")
        self.ra_sec_entry.set_width_chars(10)
        self.ra_input_box.pack_start(ra_input_label, False, False, 0)
        self.ra_input_box.pack_start(self.ra_hour_entry, False, False, 0)
        self.ra_input_box.pack_start(self.ra_min_entry, False, False, 0)
        self.ra_input_box.pack_start(self.ra_sec_entry, False, False, 0)
        ra_box.pack_start(self.ra_input_box, False, False, 0)

        # RA Decimal input
        self.ra_decimal_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        ra_decimal_label = Gtk.Label(label="Decimal:", xalign=0)
        ra_decimal_label.set_size_request(60, -1)
        self.ra_decimal_entry = Gtk.Entry()
        self.ra_decimal_entry.set_placeholder_text("Degrees (0-360)")
        self.ra_decimal_box.pack_start(ra_decimal_label, False, False, 0)
        self.ra_decimal_box.pack_start(self.ra_decimal_entry, False, False, 0)
        ra_box.pack_start(self.ra_decimal_box, False, False, 0)

        # RA Convert button
        ra_button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        ra_convert_btn = Gtk.Button(label="Convert RA")
        ra_convert_btn.connect("clicked", self.on_ra_convert)
        ra_button_box.pack_start(ra_convert_btn, False, False, 0)
        ra_box.pack_start(ra_button_box, False, False, 0)

        # RA Output
        ra_output_label = Gtk.Label(label="Result:", xalign=0)
        self.ra_output = Gtk.Label(label="---", xalign=0)
        self.ra_output.set_selectable(True)
        ra_box.pack_start(ra_output_label, False, False, 0)
        ra_box.pack_start(self.ra_output, False, False, 0)

        main_box.pack_start(ra_frame, False, False, 0)

        # Separator
        main_box.pack_start(Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL), False, False, 0)

        # ===== DECLINATION SECTION =====
        dec_frame = Gtk.Frame(label="Declination (Dec)")
        dec_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        dec_box.set_margin_top(10)
        dec_box.set_margin_bottom(10)
        dec_box.set_margin_start(10)
        dec_box.set_margin_end(10)
        dec_frame.add(dec_box)

        # Conversion direction for Dec
        dec_direction_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        dec_direction_label = Gtk.Label(label="Convert:", xalign=0)
        self.dec_to_decimal_radio = Gtk.RadioButton(label="DMS → Decimal")
        self.dec_to_sex_radio = Gtk.RadioButton(label="Decimal → DMS", group=self.dec_to_decimal_radio)
        self.dec_to_decimal_radio.set_active(True)
        self.dec_to_decimal_radio.connect("toggled", self.on_dec_direction_changed)
        dec_direction_box.pack_start(dec_direction_label, False, False, 0)
        dec_direction_box.pack_start(self.dec_to_decimal_radio, False, False, 0)
        dec_direction_box.pack_start(self.dec_to_sex_radio, False, False, 0)
        dec_box.pack_start(dec_direction_box, False, False, 0)

        # Dec Input fields
        self.dec_input_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        dec_input_label = Gtk.Label(label="Input:", xalign=0)
        dec_input_label.set_size_request(60, -1)
        self.dec_deg_entry = Gtk.Entry()
        self.dec_deg_entry.set_placeholder_text("Degrees")
        self.dec_deg_entry.set_width_chars(8)
        self.dec_min_entry = Gtk.Entry()
        self.dec_min_entry.set_placeholder_text("Minutes")
        self.dec_min_entry.set_width_chars(8)
        self.dec_sec_entry = Gtk.Entry()
        self.dec_sec_entry.set_placeholder_text("Seconds")
        self.dec_sec_entry.set_width_chars(10)
        self.dec_input_box.pack_start(dec_input_label, False, False, 0)
        self.dec_input_box.pack_start(self.dec_deg_entry, False, False, 0)
        self.dec_input_box.pack_start(self.dec_min_entry, False, False, 0)
        self.dec_input_box.pack_start(self.dec_sec_entry, False, False, 0)
        dec_box.pack_start(self.dec_input_box, False, False, 0)

        # Dec Decimal input
        self.dec_decimal_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        dec_decimal_label = Gtk.Label(label="Decimal:", xalign=0)
        dec_decimal_label.set_size_request(60, -1)
        self.dec_decimal_entry = Gtk.Entry()
        self.dec_decimal_entry.set_placeholder_text("Degrees (-90 to +90)")
        self.dec_decimal_box.pack_start(dec_decimal_label, False, False, 0)
        self.dec_decimal_box.pack_start(self.dec_decimal_entry, False, False, 0)
        dec_box.pack_start(self.dec_decimal_box, False, False, 0)

        # Dec Convert button
        dec_button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        dec_convert_btn = Gtk.Button(label="Convert Dec")
        dec_convert_btn.connect("clicked", self.on_dec_convert)
        dec_button_box.pack_start(dec_convert_btn, False, False, 0)
        dec_box.pack_start(dec_button_box, False, False, 0)

        # Dec Output
        dec_output_label = Gtk.Label(label="Result:", xalign=0)
        self.dec_output = Gtk.Label(label="---", xalign=0)
        self.dec_output.set_selectable(True)
        dec_box.pack_start(dec_output_label, False, False, 0)
        dec_box.pack_start(self.dec_output, False, False, 0)

        main_box.pack_start(dec_frame, False, False, 0)

        # Clear button at bottom
        clear_button = Gtk.Button(label="Clear All")
        clear_button.connect("clicked", self.on_clear_all)
        main_box.pack_end(clear_button, False, False, 0)

        self.window.show_all()
        
        # Hide decimal input boxes initially (HMS→Decimal and DMS→Decimal are defaults)
        self.ra_decimal_box.hide()
        self.dec_decimal_box.hide()

    def on_ra_direction_changed(self, widget):
        """Handle RA conversion direction change."""
        if self.ra_to_decimal_radio.get_active():
            # HMS to Decimal
            self.ra_input_box.show()
            self.ra_decimal_box.hide()
        else:
            # Decimal to HMS
            self.ra_input_box.hide()
            self.ra_decimal_box.show()

    def on_dec_direction_changed(self, widget):
        """Handle Dec conversion direction change."""
        if self.dec_to_decimal_radio.get_active():
            # DMS to Decimal
            self.dec_input_box.show()
            self.dec_decimal_box.hide()
        else:
            # Decimal to DMS
            self.dec_input_box.hide()
            self.dec_decimal_box.show()

    def on_ra_convert(self, widget):
        """Convert RA coordinates."""
        try:
            if self.ra_to_decimal_radio.get_active():
                # HMS to Decimal
                hours = float(self.ra_hour_entry.get_text())
                minutes = float(self.ra_min_entry.get_text())
                seconds = float(self.ra_sec_entry.get_text())
                result = self.converter.ra_to_decimal(hours, minutes, seconds)
                self.ra_output.set_text(f"{result:.6f}°")
            else:
                # Decimal to HMS
                decimal = float(self.ra_decimal_entry.get_text())
                hours, minutes, seconds = self.converter.decimal_to_ra(decimal)
                result = self.converter.format_ra_string(hours, minutes, seconds)
                self.ra_output.set_text(result)
        except ValueError as e:
            self.ra_output.set_markup(f"<span color='red'>Error: {str(e)}</span>")
        except Exception as e:
            self.ra_output.set_markup(f"<span color='red'>Error: {str(e)}</span>")

    def on_dec_convert(self, widget):
        """Convert Dec coordinates."""
        try:
            if self.dec_to_decimal_radio.get_active():
                # DMS to Decimal
                degrees = float(self.dec_deg_entry.get_text())
                minutes = float(self.dec_min_entry.get_text())
                seconds = float(self.dec_sec_entry.get_text())
                result = self.converter.dec_to_decimal(degrees, minutes, seconds)
                self.dec_output.set_text(f"{result:+.6f}°")
            else:
                # Decimal to DMS
                decimal = float(self.dec_decimal_entry.get_text())
                degrees, minutes, seconds = self.converter.decimal_to_dec(decimal)
                result = self.converter.format_dec_string(degrees, minutes, seconds)
                self.dec_output.set_text(result)
        except ValueError as e:
            self.dec_output.set_markup(f"<span color='red'>Error: {str(e)}</span>")
        except Exception as e:
            self.dec_output.set_markup(f"<span color='red'>Error: {str(e)}</span>")

    def on_clear_all(self, widget):
        """Clear all input fields and results."""
        self.ra_hour_entry.set_text("")
        self.ra_min_entry.set_text("")
        self.ra_sec_entry.set_text("")
        self.ra_decimal_entry.set_text("")
        self.ra_output.set_text("---")

        self.dec_deg_entry.set_text("")
        self.dec_min_entry.set_text("")
        self.dec_sec_entry.set_text("")
        self.dec_decimal_entry.set_text("")
        self.dec_output.set_text("---")

    def run(self):
        """Start the GTK main loop."""
        Gtk.main()


def main():
    """Entry point for the GUI."""
    app = CoordinateConverterGUI()
    app.run()


if __name__ == "__main__":
    main()
