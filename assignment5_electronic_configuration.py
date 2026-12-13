#!/usr/bin/env python3
"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 5: Periodic Properties and Electronic Configuration
Unit VII - Periodic Properties
Faculty: Dr. Namita Saxena
Student: Deependra Pandey | Roll No.: RJIT26CSE041 | CSE-A | RJIT Tekanpur
"""

# Aufbau filling order: (principal quantum number n, subshell label, max electrons)
AUFBAU_ORDER = [
    (1, "s", 2),
    (2, "s", 2), (2, "p", 6),
    (3, "s", 2), (3, "p", 6),
    (4, "s", 2), (3, "d", 10), (4, "p", 6),
    (5, "s", 2), (4, "d", 10), (5, "p", 6),
    (6, "s", 2), (4, "f", 14), (5, "d", 10), (6, "p", 6),
    (7, "s", 2), (5, "f", 14), (6, "d", 10), (7, "p", 6),
]

FIRST_20_ELEMENTS = [
    (1, "H", "Hydrogen"),
    (2, "He", "Helium"),
    (3, "Li", "Lithium"),
    (4, "Be", "Beryllium"),
    (5, "B", "Boron"),
    (6, "C", "Carbon"),
    (7, "N", "Nitrogen"),
    (8, "O", "Oxygen"),
    (9, "F", "Fluorine"),
    (10, "Ne", "Neon"),
    (11, "Na", "Sodium"),
    (12, "Mg", "Magnesium"),
    (13, "Al", "Aluminium"),
    (14, "Si", "Silicon"),
    (15, "P", "Phosphorus"),
    (16, "S", "Sulfur"),
    (17, "Cl", "Chlorine"),
    (18, "Ar", "Argon"),
    (19, "K", "Potassium"),
    (20, "Ca", "Calcium"),
]


def aufbau_configuration(z: int) -> tuple[str, int, str, int, str]:
    """
    Compute Aufbau electronic configuration, period, block, valence electrons,
    and element classification for atomic number z (1-118).
    """
    remaining = z
    filled = []
    for n, subshell, capacity in AUFBAU_ORDER:
        if remaining <= 0:
            break
        electrons = min(remaining, capacity)
        filled.append((n, subshell, electrons))
        remaining -= electrons

    config_str = " ".join(f"{n}{sub}{e}" for n, sub, e in filled)
    period = max(n for n, _, _ in filled)
    last_n, last_sub, last_e = filled[-1]
    block = last_sub

    # Special case: Helium (Z=2) is in s-block by Aufbau but placed in Group 18 (noble gas)
    if z == 2:
        valence_electrons = 2
        classification = "Noble Gas (s-block)"
    elif block in ("s", "p"):
        valence_electrons = sum(e for n, _, e in filled if n == period)
        if valence_electrons == 8:
            classification = "Representative Element (Noble Gas)"
        else:
            classification = "Representative Element"
    elif block == "d":
        # Valence electrons for d-block = ns + (n-1)d electrons
        valence_electrons = sum(e for n, sub, e in filled if (n == period and sub == "s") or (n == period - 1 and sub == "d"))
        classification = "Transition Element"
    else:  # f-block
        valence_electrons = sum(e for n, sub, e in filled if n == period and sub == "s")
        classification = "Inner-Transition Element"

    return config_str, period, block, valence_electrons, classification


def analyze_atomic_number() -> None:
    """Accept an atomic number and display electronic configuration and periodic properties."""
    try:
        z = int(input("\nEnter Atomic Number (1-118): "))
    except ValueError:
        print("Invalid input. Please enter an integer between 1 and 118.")
        return

    if not (1 <= z <= 118):
        print("Atomic number must be between 1 and 118.")
        return

    config, period, block, valence, classification = aufbau_configuration(z)
    print("\n--- Electronic Configuration & Periodic Properties ---")
    print(f"Atomic Number (Z)        : {z}")
    print(f"Electronic Configuration : {config}")
    print(f"Period                   : {period}")
    print(f"Block                    : {block}-block")
    print(f"Valence Electrons        : {valence}")
    print(f"Classification           : {classification}")

    # Note well-known half-filled / fully-filled stability exceptions
    exceptions = {
        24: "1s2 2s2 2p6 3s2 3p6 4s1 3d5 (Chromium - half-filled 3d5 stability)",
        29: "1s2 2s2 2p6 3s2 3p6 4s1 3d10 (Copper - fully-filled 3d10 stability)",
    }
    if z in exceptions:
        print(f"Note (Observed Exception): {exceptions[z]}")


def display_first_20_database() -> None:
    """Additional Task: Display database of the first 20 elements."""
    print("\n=== Database of First 20 Elements ===")
    print(f"{'Z':<4} | {'Symbol':<6} | {'Element':<12} | {'Valence e-':<10} | {'Electronic Configuration'}")
    print("-" * 78)
    for z, sym, name in FIRST_20_ELEMENTS:
        config, _, _, valence, _ = aufbau_configuration(z)
        print(f"{z:<4} | {sym:<6} | {name:<12} | {valence:<10} | {config}")


def main() -> None:
    while True:
        print("\n================================================================")
        print("  Assignment 5: Electronic Configuration & Periodic Properties")
        print("================================================================")
        print("1. Find Electronic Configuration & Periodic Properties by Atomic Number")
        print("2. Display Database of First 20 Elements")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            analyze_atomic_number()
        elif choice == "2":
            display_first_20_database()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
