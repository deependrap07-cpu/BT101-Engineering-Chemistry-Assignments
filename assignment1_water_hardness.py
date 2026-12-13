#!/usr/bin/env python3
"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 1: Water Analysis and Hardness Calculation
Unit I - Water Chemistry
Faculty: Dr. Namita Saxena
Student: Deependra Pandey | Roll No.: RJIT26CSE041 | CSE-A | RJIT Tekanpur
"""


def classify_hardness(hardness_ppm: float) -> str:
    """Return standard water hardness category based on ppm (mg/L) as CaCO3."""
    if hardness_ppm < 60:
        return "Soft Water"
    elif hardness_ppm <= 120:
        return "Moderately Hard Water"
    elif hardness_ppm <= 180:
        return "Hard Water"
    else:
        return "Very Hard Water"


def calculate_edta_hardness() -> None:
    """Calculate total hardness (mg/L as CaCO3) from EDTA titration data."""
    print("\n--- Total Hardness Calculation (EDTA Titration) ---")
    try:
        sample_volume = float(input("Enter volume of water sample S (mL): "))
        edta_volume = float(input("Enter volume of EDTA consumed V (mL): "))
        edta_molarity = float(input("Enter molarity of EDTA M (mol/L): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if sample_volume <= 0 or edta_volume < 0 or edta_molarity <= 0:
        print("Sample volume and EDTA molarity must be positive; EDTA volume cannot be negative.")
        return

    # Formula: Hardness (mg/L as CaCO3) = (V * M * 100000) / S
    total_hardness = (edta_volume * edta_molarity * 100000) / sample_volume
    category = classify_hardness(total_hardness)

    print(f"\nTotal Hardness = {total_hardness:.2f} ppm (mg/L) as CaCO3")
    print(f"Water Hardness Category: {category}")


def calculate_hardness_percentage() -> None:
    """Additional Task: Calculate percentage contribution of temporary and permanent hardness."""
    print("\n--- Temporary & Permanent Hardness Percentage Contribution ---")
    try:
        temp_hardness = float(input("Enter Temporary Hardness (ppm as CaCO3): "))
        perm_hardness = float(input("Enter Permanent Hardness (ppm as CaCO3): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if temp_hardness < 0 or perm_hardness < 0:
        print("Hardness values cannot be negative.")
        return

    total = temp_hardness + perm_hardness
    if total == 0:
        print("Total hardness is 0 ppm (pure/soft water).")
        return

    temp_pct = (temp_hardness / total) * 100
    perm_pct = (perm_hardness / total) * 100

    print(f"\nTotal Hardness       : {total:.2f} ppm as CaCO3")
    print(f"Temporary Hardness   : {temp_hardness:.2f} ppm ({temp_pct:.2f}%)")
    print(f"Permanent Hardness   : {perm_hardness:.2f} ppm ({perm_pct:.2f}%)")
    print(f"Water Category       : {classify_hardness(total)}")


def main() -> None:
    while True:
        print("\n====================================================")
        print("  Assignment 1: Water Quality Analysis Program")
        print("====================================================")
        print("1. Calculate Total Hardness using EDTA Titration")
        print("2. Calculate % Contribution of Temporary & Permanent Hardness")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            calculate_edta_hardness()
        elif choice == "2":
            calculate_hardness_percentage()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
