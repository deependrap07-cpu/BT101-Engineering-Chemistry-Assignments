#!/usr/bin/env python3
"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 8: IR Functional Group Identification
Faculty: Dr. Namita Saxena
Student: Deependra Pandey | Roll No.: RJIT26CSE041 | CSE-A | RJIT Tekanpur
"""

# Dictionary of IR absorption wavenumber ranges (cm^-1) and probable functional groups
IR_FUNCTIONAL_GROUPS = [
    {"min": 3200, "max": 3600, "group": "O-H", "details": "Hydroxyl (Alcohols / Phenols stretching)"},
    {"min": 3300, "max": 3500, "group": "N-H", "details": "Amine / Amide stretching"},
    {"min": 3000, "max": 3100, "group": "=C-H", "details": "Alkene / Aromatic C-H stretching"},
    {"min": 2850, "max": 3000, "group": "C-H", "details": "Alkane C-H stretching"},
    {"min": 2100, "max": 2260, "group": "C#C / C#N", "details": "Alkyne or Nitrile triple bond stretching"},
    {"min": 1680, "max": 1750, "group": "C=O", "details": "Carbonyl (Aldehyde / Ketone / Carboxylic acid / Ester, ~1700 cm^-1)"},
    {"min": 1620, "max": 1680, "group": "C=C", "details": "Alkene stretching"},
    {"min": 1450, "max": 1600, "group": "C=C (Aromatic)", "details": "Aromatic ring stretching"},
    {"min": 1050, "max": 1300, "group": "C-O", "details": "Alcohol / Ether / Ester stretching"},
]


def identify_peak() -> None:
    """Identify probable functional group(s) for a given IR peak wavenumber."""
    try:
        peak = float(input("\nEnter IR absorption peak wavenumber (cm^-1): "))
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return

    if peak <= 0:
        print("Wavenumber must be a positive number.")
        return

    matches = [entry for entry in IR_FUNCTIONAL_GROUPS if entry["min"] <= peak <= entry["max"]]

    print(f"\n--- Identification for {peak:.1f} cm^-1 ---")
    if matches:
        for m in matches:
            print(f"  Functional Group : {m['group']} ({m['min']}-{m['max']} cm^-1)")
            print(f"  Description      : {m['details']}")
    else:
        print("  No matching major functional group found in the reference range (fingerprint or out-of-range region).")


def display_reference_table() -> None:
    """Display all stored IR absorption wavenumber ranges."""
    print("\n=== IR Spectroscopy Reference Table ===")
    print(f"{'Wavenumber Range (cm^-1)':<26} | {'Functional Group':<16} | {'Description'}")
    print("-" * 88)
    for entry in IR_FUNCTIONAL_GROUPS:
        rng = f"{entry['min']}-{entry['max']}"
        print(f"{rng:<26} | {entry['group']:<16} | {entry['details']}")


def main() -> None:
    while True:
        print("\n===========================================================")
        print("  Assignment 8: IR Functional Group Identification")
        print("===========================================================")
        print("1. Identify Functional Group from IR Peak Value")
        print("2. View IR Wavenumber Reference Table")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            identify_peak()
        elif choice == "2":
            display_reference_table()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
