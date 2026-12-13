#!/usr/bin/env python3
"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 6: Wavelength to Frequency Conversion (IR Spectroscopy)
Faculty: Dr. Namita Saxena
Student: Deependra Pandey | Roll No.: RJIT26CSE041 | CSE-A | RJIT Tekanpur
"""

SPEED_OF_LIGHT = 3.0e8  # Speed of light c in m/s


def main() -> None:
    print("===========================================================")
    print("  Assignment 6: Wavelength to Frequency & Wavenumber (IR)")
    print("===========================================================")

    try:
        wavelength_um = float(input("Enter wavelength in micrometres (um): "))
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return

    if wavelength_um <= 0:
        print("Wavelength must be a positive number.")
        return

    # Convert micrometres to metres and centimetres
    wavelength_m = wavelength_um * 1e-6
    wavelength_cm = wavelength_um * 1e-4

    # Formulae:
    # Frequency:  v = c / lambda
    # Wavenumber: v_bar = 1 / lambda
    frequency_hz = SPEED_OF_LIGHT / wavelength_m
    wavenumber_cm_inv = 1.0 / wavelength_cm
    wavenumber_m_inv = 1.0 / wavelength_m

    print("\n--- Conversion Results ---")
    print(f"Wavelength (lambda) : {wavelength_um} um ({wavelength_m:.4e} m)")
    print(f"Frequency (v)       : {frequency_hz:.4e} Hz")
    print(f"Wavenumber (v_bar)  : {wavenumber_cm_inv:.2f} cm^-1 ({wavenumber_m_inv:.4e} m^-1)")


if __name__ == "__main__":
    main()
