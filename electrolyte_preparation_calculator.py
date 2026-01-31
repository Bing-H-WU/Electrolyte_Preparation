#!/usr/bin/env python3
"""Electrolyte preparation calculator (CLI, standard library only).

Example inputs:
- Final solution volume (mL): 50
- Number of components: 3
  1) Name: Fe-EDDHA
     Type: mediator
     MW (g/mol): 398.1
     Concentration (mM): 50
     Purity (%): 72
  2) Name: Nicotinamide
     Type: other
     MW (g/mol): 122.12
     Concentration (M): 1.0
     Purity (%): 100
  3) Name: KNO3
     Type: other
     MW (g/mol): 101.10
     Concentration (M): 1.0
     Purity (%): 99

Example output (format abbreviated):
------------------------------------------------------------
Final volume: 50.00 mL (0.05000 L)

Component            Type      Target conc    MW (g/mol)    Moles (mol)    Mass
Fe-EDDHA             mediator  50.000 mM      398.100       2.500e-03      1388.0 mg
Nicotinamide         other     1.000 M        122.120       5.000e-02      6.106 g
KNO3                 other     1.000 M        101.100       5.000e-02      5.106 g

Total mediator mass: 1388.0 mg
Total other mass: 11.212 g

Preparation steps:
1) Add ~80% of final solvent volume.
2) Add and dissolve all weighed components.
3) Bring to final volume.
4) Mix thoroughly.
------------------------------------------------------------
"""

from __future__ import annotations


def get_string(prompt: str) -> str:
    """Prompt for a non-empty string."""
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("  -> Please enter a non-empty value.")


def get_float(prompt: str, default: float | None = None, allow_zero: bool = True) -> float:
    """Prompt for float with optional default."""
    while True:
        raw = input(prompt).strip()
        if raw == "" and default is not None:
            val = float(default)
        else:
            try:
                val = float(raw)
            except ValueError:
                print("  -> Please enter a valid number.")
                continue
        if val < 0 or (val == 0 and not allow_zero):
            print("  -> Value must be positive." if not allow_zero else "  -> Value must be non-negative.")
            continue
        return val


def get_int(prompt: str) -> int:
    """Prompt for integer."""
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
        except ValueError:
            print("  -> Please enter a valid integer.")
            continue
        if val <= 0:
            print("  -> Value must be a positive integer.")
            continue
        return val


def compute_moles(conc_M: float, volume_L: float) -> float:
    """Moles = concentration (M) × volume (L)."""
    return conc_M * volume_L


def compute_mass_g(n_mol: float, mw_g_per_mol: float, purity_percent: float) -> float:
    """Mass in grams with purity correction."""
    return (n_mol * mw_g_per_mol) / (purity_percent / 100.0)


def print_table(rows: list[dict], volume_mL: float) -> None:
    """Print aligned output table and totals."""
    volume_L = volume_mL * 1e-3
    print("\n" + "-" * 60)
    print(f"Final volume: {volume_mL:.2f} mL ({volume_L:.5f} L)\n")

    header = (
        f"{'Component':<20} {'Type':<9} {'Target conc':<13} "
        f"{'MW (g/mol)':<12} {'Moles (mol)':<12} {'Mass':<10}"
    )
    print(header)
    print("-" * len(header))

    total_mediator_mg = 0.0
    total_other_g = 0.0

    for r in rows:
        if r["type"] == "mediator":
            mass_str = f"{r['mass_to_report']:.1f} mg"
            total_mediator_mg += r["mass_to_report"]
        else:
            mass_str = f"{r['mass_to_report']:.3f} g"
            total_other_g += r["mass_to_report"]

        print(
            f"{r['name']:<20} {r['type']:<9} {r['target_conc_str']:<13} "
            f"{r['mw']:<12.3f} {r['moles']:<12.3e} {mass_str:<10}"
        )

    print("\nTotal mediator mass: {:.1f} mg".format(total_mediator_mg))
    print("Total other mass: {:.3f} g".format(total_other_g))

    print("\nPreparation steps:")
    print("1) Add ~80% of final solvent volume.")
    print("2) Add and dissolve all weighed components.")
    print("3) Bring to final volume.")
    print("4) Mix thoroughly.")
    print("-" * 60)


def main() -> None:
    print("\nElectrolyte Preparation Calculator\n")

    volume_mL = get_float("Final solution volume (mL): ", allow_zero=False)
    n_components = get_int("Number of components: ")

    rows = []
    has_mediator = False
    volume_L = volume_mL * 1e-3

    for i in range(1, n_components + 1):
        print(f"\nComponent {i}")
        name = get_string("  Component name: ")
        ctype = get_string("  Component type (mediator/other): ").lower()
        if ctype not in {"mediator", "other"}:
            print("  -> Type must be 'mediator' or 'other'.")
            return

        if ctype == "mediator":
            conc_mM = get_float("  Target concentration (mM): ")
            conc_M = conc_mM * 1e-3
            target_conc_str = f"{conc_mM:.3f} mM"
            has_mediator = True
        else:
            conc_M = get_float("  Target concentration (M): ")
            conc_mM = conc_M * 1e3
            target_conc_str = f"{conc_M:.3f} M"

        mw = get_float("  Molecular weight (g/mol): ")
        purity = get_float("  Purity (%) [100]: ", default=100.0, allow_zero=False)
        if purity <= 0 or purity > 100:
            print("  -> Purity must be in (0, 100].")
            return

        n_mol = compute_moles(conc_M, volume_L)
        mass_g = compute_mass_g(n_mol, mw, purity)

        if ctype == "mediator":
            mass_to_report = mass_g * 1000.0  # g -> mg
        else:
            mass_to_report = mass_g

        rows.append(
            {
                "name": name,
                "type": ctype,
                "target_conc_str": target_conc_str,
                "mw": mw,
                "moles": n_mol,
                "mass_to_report": mass_to_report,
            }
        )

    if not has_mediator:
        print("\n[error] At least one component must be a mediator.")
        return

    print_table(rows, volume_mL)


if __name__ == "__main__":
    main()
