# Electrolyte_Preparation

CLI + notebook tool to calculate how much of each solute to weigh for a target electrolyte volume.

## Files
- `electrolyte_preparation_calculator.py` — command‑line tool (standard library only)
- `Electrolyre_Preparation.ipynb` — Jupyter notebook version (interactive prompt)

## How to run (CLI)
```
python3 electrolyte_preparation_calculator.py
```

## How to run (Notebook)
Open `Electrolyre_Preparation.ipynb` in Jupyter and run the code cell. It will prompt for inputs.

## Inputs
- Final solution volume (mL)
- Number of components
- For each component:
  - Name
  - Type: mediator or other
  - Molecular weight (g/mol)
  - Concentration (mM for mediator, M for others)
  - Purity (%)

## Outputs
- Table with moles and mass for each component
  - Mediator mass in **mg**
  - Other components in **g**
- Total solute mass (mediators in mg, others in g)
- Simple preparation steps

---
If you want extensions (CSV export, templates, or saved recipes), open an issue or request.
