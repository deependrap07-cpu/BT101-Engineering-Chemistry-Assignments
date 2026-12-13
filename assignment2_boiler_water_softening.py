#!/usr/bin/env python3
"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 2: Boiler Water Treatment and Softening
Unit II - Boiler Problems and Softening Methods
Faculty: Dr. Namita Saxena
Student: Deependra Pandey | Roll No.: RJIT26CSE041 | CSE-A | RJIT Tekanpur
"""


def calculate_lime_soda() -> None:
    """Calculate theoretical lime and soda requirements for water softening."""
    print("\n--- Lime-Soda Water Softening Calculator ---")
    try:
        volume_litres = float(input("Enter volume of water to be treated (in Litres): "))
        print("\nEnter quantities of dissolved hardness salts (in mg/L or ppm; enter 0 if absent):")
        ca_hco3_2 = float(input("  Ca(HCO3)2 (MW = 162): "))
        mg_hco3_2 = float(input("  Mg(HCO3)2 (MW = 146): "))
        caso4 = float(input("  CaSO4     (MW = 136): "))
        cacl2 = float(input("  CaCl2     (MW = 111): "))
        mgso4 = float(input("  MgSO4     (MW = 120): "))
        mgcl2 = float(input("  MgCl2     (MW = 95) : "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if volume_litres <= 0 or any(x < 0 for x in [ca_hco3_2, mg_hco3_2, caso4, cacl2, mgso4, mgcl2]):
        print("Volume must be positive and salt quantities cannot be negative.")
        return

    # Convert each salt to CaCO3 equivalent (mg/L as CaCO3)
    eq_ca_hco3_2 = ca_hco3_2 * (100 / 162)
    eq_mg_hco3_2 = mg_hco3_2 * (100 / 146)
    eq_caso4 = caso4 * (100 / 136)
    eq_cacl2 = cacl2 * (100 / 111)
    eq_mgso4 = mgso4 * (100 / 120)
    eq_mgcl2 = mgcl2 * (100 / 95)

    # Theoretical Lime Ca(OH)2 requirement (MW = 74):
    # Lime (mg/L) = (74/100) * [Ca(HCO3)2 + 2*Mg(HCO3)2 + MgSO4 + MgCl2] (as CaCO3 eq.)
    lime_mg_per_l = (74 / 100) * (eq_ca_hco3_2 + 2 * eq_mg_hco3_2 + eq_mgso4 + eq_mgcl2)

    # Theoretical Soda Na2CO3 requirement (MW = 106):
    # Soda (mg/L) = (106/100) * [CaSO4 + CaCl2 + MgSO4 + MgCl2] (as CaCO3 eq.)
    soda_mg_per_l = (106 / 100) * (eq_caso4 + eq_cacl2 + eq_mgso4 + eq_mgcl2)

    # Total quantities for the given volume of water
    lime_grams = (lime_mg_per_l * volume_litres) / 1000
    soda_grams = (soda_mg_per_l * volume_litres) / 1000
    total_grams = lime_grams + soda_grams

    print("\n--- Results ---")
    print(f"Water Volume Treated        : {volume_litres:,.2f} L")
    print(f"Theoretical Lime Required   : {lime_mg_per_l:.2f} mg/L  |  {lime_grams:.2f} g ({lime_grams / 1000:.4f} kg)")
    print(f"Theoretical Soda Required   : {soda_mg_per_l:.2f} mg/L  |  {soda_grams:.2f} g ({soda_grams / 1000:.4f} kg)")
    print(f"Total Chemical Requirement  : {total_grams:.2f} g ({total_grams / 1000:.4f} kg)")


SOFTENING_METHODS = {
    "1": {
        "name": "Lime-Soda Process",
        "principle": (
            "Soluble calcium and magnesium salts causing hardness are chemically converted into "
            "insoluble precipitates (CaCO3 and Mg(OH)2) by adding calculated amounts of slaked lime "
            "[Ca(OH)2] and soda ash [Na2CO3], followed by sedimentation and filtration."
        ),
        "advantages": [
            "Economical for treating large volumes of hard water.",
            "Also removes dissolved iron, manganese, and reduces pathogenic bacteria due to high pH.",
            "Hot lime-soda process reduces dissolved gases (CO2, O2) and operates faster.",
        ],
    },
    "2": {
        "name": "Zeolite (Permutit) Process",
        "principle": (
            "Hard water is passed through a bed of hydrated sodium aluminosilicate (Na2Ze). "
            "Ca2+ and Mg2+ ions in water are exchanged for Na+ ions of the zeolite, forming soft water. "
            "Exhausted zeolite is regenerated using a 10% NaCl (brine) solution."
        ),
        "advantages": [
            "Removes hardness almost completely (residual hardness ~10 ppm).",
            "Compact equipment, clean operation, and no sludge formation.",
            "Automatically adjusts to variations in raw water hardness.",
        ],
    },
    "3": {
        "name": "Ion Exchange (Demineralization) Process",
        "principle": (
            "Water is passed successively through cation-exchange resin (H+ form) and anion-exchange "
            "resin (OH- form). All cations are replaced by H+ ions and all anions by OH- ions, "
            "which combine to form pure demineralized water (H2O)."
        ),
        "advantages": [
            "Produces ultra-pure water (residual hardness < 2 ppm), ideal for high-pressure boilers.",
            "Can treat highly acidic or alkaline water.",
            "Resins can be regenerated easily using dilute HCl/H2SO4 and NaOH.",
        ],
    },
}


def compare_softening_methods() -> None:
    """Additional Task: Menu-driven explanation and comparison of softening methods."""
    while True:
        print("\n--- Water Softening Methods Menu ---")
        print("1. Lime-Soda Process")
        print("2. Zeolite Process")
        print("3. Ion Exchange Process")
        print("4. Compare All Three Methods")
        print("5. Back to Main Menu")

        sub = input("Enter your choice (1-5): ").strip()
        if sub in SOFTENING_METHODS:
            m = SOFTENING_METHODS[sub]
            print(f"\n=== {m['name']} ===")
            print(f"Working Principle:\n  {m['principle']}")
            print("Major Advantages:")
            for adv in m["advantages"]:
                print(f"  - {adv}")
        elif sub == "4":
            print("\n=== Comparison of Water Softening Methods ===")
            print(f"{'Parameter':<22} | {'Lime-Soda':<22} | {'Zeolite':<22} | {'Ion Exchange':<22}")
            print("-" * 96)
            rows = [
                ("Residual Hardness", "15-50 ppm", "~10 ppm", "0-2 ppm"),
                ("Boiler Suitability", "Low/Medium pressure", "Low/Medium pressure", "High-pressure boilers"),
                ("Sludge Formation", "Yes (disposal needed)", "No sludge", "No sludge"),
                ("Cost", "Low", "Moderate", "High"),
                ("Acidic/Turbid Water", "Can treat turbid water", "Not suitable", "Requires pre-treatment"),
            ]
            for param, ls, zeo, ie in rows:
                print(f"{param:<22} | {ls:<22} | {zeo:<22} | {ie:<22}")
        elif sub == "5":
            break
        else:
            print("Invalid choice. Please enter 1-5.")


def main() -> None:
    while True:
        print("\n========================================================")
        print("  Assignment 2: Boiler Water Treatment and Softening")
        print("========================================================")
        print("1. Calculate Lime & Soda Requirements")
        print("2. Explain & Compare Water Softening Methods")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            calculate_lime_soda()
        elif choice == "2":
            compare_softening_methods()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
