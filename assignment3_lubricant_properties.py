#!/usr/bin/env python3
"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 3: Lubricants and Their Properties
Unit III - Lubricants and Lubrication
Faculty: Dr. Namita Saxena
Student: Deependra Pandey | Roll No.: RJIT26CSE041 | CSE-A | RJIT Tekanpur
"""

import math

# Standard ASTM D2270 reference table: Y (cSt at 100 C) -> (L, H)
ASTM_LH_TABLE = [
    (2.0, 7.994, 6.394),
    (3.0, 14.10, 11.69),
    (4.0, 21.62, 17.51),
    (5.0, 30.20, 24.01),
    (6.0, 40.63, 31.14),
    (7.0, 52.64, 38.94),
    (8.0, 66.53, 47.43),
    (9.0, 82.61, 56.63),
    (10.0, 101.37, 66.48),
    (12.0, 143.6, 88.24),
    (15.0, 218.2, 125.6),
    (20.0, 376.8, 198.7),
    (25.0, 577.4, 285.2),
    (30.0, 818.4, 385.5),
    (40.0, 1421.0, 623.9),
    (50.0, 2177.0, 913.6),
    (60.0, 3087.0, 1255.0),
    (70.0, 4151.0, 1648.0),
]


def get_l_h(y_100: float) -> tuple[float, float]:
    """Return ASTM D2270 L and H values for kinematic viscosity Y at 100 C (cSt)."""
    if y_100 > 70.0:
        l_val = 0.8353 * (y_100 ** 2) + 14.67 * y_100 - 216.0
        h_val = 0.1684 * (y_100 ** 2) + 11.85 * y_100 - 97.0
        return l_val, h_val

    if y_100 <= ASTM_LH_TABLE[0][0]:
        return ASTM_LH_TABLE[0][1], ASTM_LH_TABLE[0][2]

    for i in range(len(ASTM_LH_TABLE) - 1):
        y1, l1, h1 = ASTM_LH_TABLE[i]
        y2, l2, h2 = ASTM_LH_TABLE[i + 1]
        if y1 <= y_100 <= y2:
            frac = (y_100 - y1) / (y2 - y1)
            l_val = l1 + frac * (l2 - l1)
            h_val = h1 + frac * (h2 - h1)
            return l_val, h_val

    return ASTM_LH_TABLE[-1][1], ASTM_LH_TABLE[-1][2]


def calculate_vi(v40: float, v100: float) -> float:
    """Calculate Viscosity Index (VI) using standard ASTM D2270 procedure."""
    l_val, h_val = get_l_h(v100)
    if v40 >= h_val:
        return ((l_val - v40) / (l_val - h_val)) * 100.0
    else:
        n_val = (math.log10(h_val) - math.log10(v40)) / math.log10(v100)
        return ((10 ** n_val - 1.0) / 0.00715) + 100.0


def analyze_single_lubricant() -> None:
    """Analyze viscosity ratio, VI, flash/fire point, and cloud/pour point."""
    print("\n--- Lubricant Property Calculator ---")
    try:
        v40 = float(input("Enter kinematic viscosity at 40 C (cSt): "))
        v100 = float(input("Enter kinematic viscosity at 100 C (cSt): "))
        flash_pt = float(input("Enter Flash Point (C): "))
        fire_pt = float(input("Enter Fire Point (C): "))
        cloud_pt = float(input("Enter Cloud Point (C): "))
        pour_pt = float(input("Enter Pour Point (C): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if v40 <= 0 or v100 < 2.0:
        print("Viscosity at 40 C must be positive and viscosity at 100 C must be >= 2.0 cSt.")
        return

    viscosity_ratio = v40 / v100
    vi = calculate_vi(v40, v100)

    print("\n--- Lubricant Property Report ---")
    print(f"Kinematic Viscosity (40 C)  : {v40:.2f} cSt")
    print(f"Kinematic Viscosity (100 C) : {v100:.2f} cSt")
    print(f"Viscosity Ratio (V40/V100)  : {viscosity_ratio:.2f}")
    print(f"Viscosity Index (VI)        : {vi:.2f}")
    print(f"Flash Point                 : {flash_pt:.1f} C")
    print(f"Fire Point                  : {fire_pt:.1f} C")

    if fire_pt > flash_pt:
        print(f"Flash/Fire Check            : Valid (Fire point is {fire_pt - flash_pt:.1f} C higher than flash point).")
    else:
        print("Flash/Fire Check            : Warning! Fire point should be higher than flash point.")

    print(f"Cloud Point                 : {cloud_pt:.1f} C")
    print(f"Pour Point                  : {pour_pt:.1f} C")
    if cloud_pt >= pour_pt:
        print("Cloud/Pour Check            : Valid (Cloud point is higher than or equal to pour point).")
    else:
        print("Cloud/Pour Check            : Warning! Cloud point is normally higher than pour point.")


def compare_two_lubricants() -> None:
    """Additional Task: Compare two lubricants based on their Viscosity Index."""
    print("\n--- Compare Two Lubricants by Viscosity Index ---")
    try:
        name1 = input("Enter name of Lubricant 1: ").strip() or "Lubricant 1"
        v40_1 = float(input(f"  {name1} viscosity at 40 C (cSt): "))
        v100_1 = float(input(f"  {name1} viscosity at 100 C (cSt): "))

        name2 = input("Enter name of Lubricant 2: ").strip() or "Lubricant 2"
        v40_2 = float(input(f"  {name2} viscosity at 40 C (cSt): "))
        v100_2 = float(input(f"  {name2} viscosity at 100 C (cSt): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if min(v40_1, v40_2) <= 0 or min(v100_1, v100_2) < 2.0:
        print("Viscosity at 40 C must be positive and at 100 C must be >= 2.0 cSt.")
        return

    vi1 = calculate_vi(v40_1, v100_1)
    vi2 = calculate_vi(v40_2, v100_2)

    print(f"\n{name1} Viscosity Index (VI) : {vi1:.2f}")
    print(f"{name2} Viscosity Index (VI) : {vi2:.2f}")

    if vi1 > vi2:
        print(f"Result: {name1} has a higher Viscosity Index (more stable viscosity over temperature changes).")
    elif vi2 > vi1:
        print(f"Result: {name2} has a higher Viscosity Index (more stable viscosity over temperature changes).")
    else:
        print("Result: Both lubricants have the same Viscosity Index.")


def main() -> None:
    while True:
        print("\n========================================================")
        print("  Assignment 3: Lubricant Property Calculator")
        print("========================================================")
        print("1. Calculate Properties of a Lubricating Oil")
        print("2. Compare Two Lubricants by Viscosity Index (VI)")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            analyze_single_lubricant()
        elif choice == "2":
            compare_two_lubricants()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
