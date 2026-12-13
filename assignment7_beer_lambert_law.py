#!/usr/bin/env python3
"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 7: Beer-Lambert Law Calculator (UV Spectroscopy)
Faculty: Dr. Namita Saxena
Student: Deependra Pandey | Roll No.: RJIT26CSE041 | CSE-A | RJIT Tekanpur
"""


def main() -> None:
    print("===========================================================")
    print("  Assignment 7: Beer-Lambert Law Calculator (UV)")
    print("===========================================================")
    print("Formula: A = epsilon * c * l  ==>  c = A / (epsilon * l)\n")

    try:
        absorbance = float(input("Enter Absorbance (A): "))
        molar_absorptivity = float(input("Enter Molar Absorptivity epsilon (L mol^-1 cm^-1): "))
        path_length = float(input("Enter Path Length l (cm): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if absorbance < 0:
        print("Absorbance cannot be negative.")
        return
    if molar_absorptivity <= 0 or path_length <= 0:
        print("Molar absorptivity and path length must be positive values.")
        return

    concentration = absorbance / (molar_absorptivity * path_length)

    print("\n--- Result ---")
    print(f"Absorbance (A)              : {absorbance}")
    print(f"Molar Absorptivity (epsilon): {molar_absorptivity} L mol^-1 cm^-1")
    print(f"Path Length (l)             : {path_length} cm")
    print(f"Calculated Concentration (c): {concentration:.6e} mol/L (M)")


if __name__ == "__main__":
    main()
