#!/usr/bin/env python3
"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 4: Polymer Classification and Identification
Unit IV - Polymer and Polymerization
Faculty: Dr. Namita Saxena
Student: Deependra Pandey | Roll No.: RJIT26CSE041 | CSE-A | RJIT Tekanpur
"""

POLYMERS = {
    "pvc": {
        "name": "PVC (Polyvinyl Chloride)",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Vinyl chloride (CH2=CH-Cl)",
        "properties": "Rigid or flexible (with plasticizers), flame-retardant, chemical- and water-resistant, good electrical insulator.",
        "applications": "Pipes and fittings, electrical cable insulation, window frames, raincoats, flooring sheets.",
    },
    "pmma": {
        "name": "PMMA (Polymethyl Methacrylate / Plexiglass)",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Methyl methacrylate (CH2=C(CH3)-COOCH3)",
        "properties": "High optical clarity (transparent like glass), shatter-resistant, UV- and weather-resistant, lightweight.",
        "applications": "Aircraft windows, optical lenses, automotive tail lights, signboards, dental prosthetics.",
    },
    "teflon": {
        "name": "Teflon (PTFE - Polytetrafluoroethylene)",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Tetrafluoroethylene (CF2=CF2)",
        "properties": "Extremely low friction (non-stick), high thermal stability, chemically inert, excellent electrical insulator.",
        "applications": "Non-stick cookware coatings, gaskets, seals, chemical-resistant linings, wire insulation.",
    },
    "nylon-6": {
        "name": "Nylon-6",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Caprolactam (C6H11NO)",
        "properties": "High tensile strength, abrasion-resistant, elastic, tough, resistant to oils and solvents.",
        "applications": "Tire cords, ropes, fishing nets, gears, bearings, textile fabrics.",
    },
    "nylon-6,6": {
        "name": "Nylon-6,6",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Hexamethylenediamine + Adipic acid",
        "properties": "High melting point, high mechanical strength, rigid, wear- and abrasion-resistant.",
        "applications": "Textile fibers, bristles for brushes, mechanical gears, automotive components, carpets.",
    },
    "polyester": {
        "name": "Polyester (PET / Terylene)",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Ethylene glycol + Terephthalic acid",
        "properties": "Crease-resistant, strong, lightweight, moisture- and chemical-resistant.",
        "applications": "Beverage bottles, textile fabrics, photographic films, conveyor belts, safety belts.",
    },
    "phenol-formaldehyde resin": {
        "name": "Phenol-Formaldehyde Resin (Bakelite)",
        "type": "Thermosetting",
        "biodegradable": False,
        "monomers": "Phenol + Formaldehyde",
        "properties": "Hard, rigid, infusible, heat- and scratch-resistant, excellent electrical insulator.",
        "applications": "Electrical switches and plugs, saucepan handles, radio/TV cabinets, adhesives, laminates.",
    },
    "urea-formaldehyde resin": {
        "name": "Urea-Formaldehyde Resin",
        "type": "Thermosetting",
        "biodegradable": False,
        "monomers": "Urea + Formaldehyde",
        "properties": "Hard, colorless/light-colored, good tensile strength, resistant to oils and weak acids.",
        "applications": "Plywood and particleboard adhesives, unbreakable crockery, electrical fittings, decorative laminates.",
    },
    "buna-n": {
        "name": "Buna-N (Nitrile Rubber)",
        "type": "Thermoplastic Elastomer / Synthetic Rubber (vulcanized behaves as thermoset)",
        "biodegradable": False,
        "monomers": "1,3-Butadiene + Acrylonitrile",
        "properties": "Excellent resistance to petrol, lubricating oils, and organic solvents; good abrasion resistance.",
        "applications": "Oil seals, fuel hoses, tank linings, conveyor belts, protective gloves.",
    },
    "buna-s": {
        "name": "Buna-S (Styrene-Butadiene Rubber / SBR)",
        "type": "Thermoplastic Elastomer / Synthetic Rubber (vulcanized behaves as thermoset)",
        "biodegradable": False,
        "monomers": "1,3-Butadiene + Styrene",
        "properties": "High abrasion resistance, good load-bearing capacity, flexible, ages well.",
        "applications": "Automobile tires, footwear soles, cable insulation, floor tiles, gaskets.",
    },
    # Additional Task: Biodegradable Polymers
    "pla": {
        "name": "PLA (Polylactic Acid)",
        "type": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "Lactic acid (2-hydroxypropanoic acid)",
        "properties": "Derived from renewable starch/corn, biocompatible, compostable, good mechanical strength.",
        "applications": "Biodegradable packaging, disposable tableware, 3D printing filaments, surgical sutures.",
    },
    "phbv": {
        "name": "PHBV (Poly-beta-hydroxybutyrate-co-beta-hydroxyvalerate)",
        "type": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "3-Hydroxybutanoic acid + 3-Hydroxypentanoic acid",
        "properties": "Non-toxic, biocompatible, degrades naturally by bacterial action, flexible.",
        "applications": "Controlled drug-release capsules, orthopedic devices, specialty biodegradable packaging.",
    },
    "pga": {
        "name": "PGA (Polyglycolic Acid)",
        "type": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "Glycolic acid",
        "properties": "High crystallinity, high tensile strength, hydrolytically degradable in the body.",
        "applications": "Absorbable surgical sutures, tissue engineering scaffolds, biomedical implants.",
    },
}

ALIASES = {
    "bakelite": "phenol-formaldehyde resin",
    "phenol formaldehyde": "phenol-formaldehyde resin",
    "phenol-formaldehyde": "phenol-formaldehyde resin",
    "urea formaldehyde": "urea-formaldehyde resin",
    "urea-formaldehyde": "urea-formaldehyde resin",
    "ptfe": "teflon",
    "nylon 6": "nylon-6",
    "nylon 6,6": "nylon-6,6",
    "nylon 66": "nylon-6,6",
    "pet": "polyester",
    "terylene": "polyester",
    "sbr": "buna-s",
    "nitrile rubber": "buna-n",
}


def display_polymer(info: dict) -> None:
    print("\n----------------------------------------------------")
    print(f"Polymer Name  : {info['name']}")
    print(f"Classification: {info['type']}")
    print(f"Biodegradable : {'Yes' if info['biodegradable'] else 'No'}")
    print(f"Monomer(s)    : {info['monomers']}")
    print(f"Properties    : {info['properties']}")
    print(f"Applications  : {info['applications']}")
    print("----------------------------------------------------")


def search_polymer() -> None:
    print("\nAvailable polymers:")
    for key, info in POLYMERS.items():
        print(f"  - {info['name']}")
    query = input("\nEnter polymer name: ").strip().lower()
    key = ALIASES.get(query, query)
    if key in POLYMERS:
        display_polymer(POLYMERS[key])
    else:
        # Partial match fallback
        matches = [info for k, info in POLYMERS.items() if query in k or query in info["name"].lower()]
        if len(matches) == 1:
            display_polymer(matches[0])
        elif len(matches) > 1:
            print("Multiple matches found:")
            for m in matches:
                display_polymer(m)
        else:
            print(f"Polymer '{query}' not found in the database.")


def list_by_biodegradability() -> None:
    """Additional Task: Identify biodegradable polymers separately."""
    print("\n=== Biodegradable Polymers ===")
    for info in POLYMERS.values():
        if info["biodegradable"]:
            print(f"  - {info['name']} | Monomers: {info['monomers']}")

    print("\n=== Non-Biodegradable Polymers ===")
    for info in POLYMERS.values():
        if not info["biodegradable"]:
            print(f"  - {info['name']} ({info['type']})")


def list_by_thermal_type() -> None:
    print("\n=== Thermoplastic Polymers ===")
    for info in POLYMERS.values():
        if "Thermoplastic" in info["type"] and "Elastomer" not in info["type"]:
            print(f"  - {info['name']}")

    print("\n=== Thermosetting Polymers ===")
    for info in POLYMERS.values():
        if "Thermosetting" in info["type"]:
            print(f"  - {info['name']}")

    print("\n=== Synthetic Rubbers / Elastomers ===")
    for info in POLYMERS.values():
        if "Elastomer" in info["type"]:
            print(f"  - {info['name']}")


def main() -> None:
    while True:
        print("\n========================================================")
        print("  Assignment 4: Polymer Identification System")
        print("========================================================")
        print("1. Search & Identify a Polymer")
        print("2. List Polymers by Type (Thermoplastic / Thermosetting)")
        print("3. Identify Biodegradable vs. Non-Biodegradable Polymers")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1":
            search_polymer()
        elif choice == "2":
            list_by_thermal_type()
        elif choice == "3":
            list_by_biodegradability()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
