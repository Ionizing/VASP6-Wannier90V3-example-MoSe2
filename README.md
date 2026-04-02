# MoSe2 Reproducible Workflow (VASP6 + Wannier90 v3)

This repository provides two clean, stage-separated workflows for monolayer MoSe2:

- [MoSe2-noSOC](MoSe2-noSOC/): non-SOC (plain) run
- [MoSe2-withSOC](MoSe2-withSOC/): SOC run (`vasp_ncl`)

Both contain only reproducible inputs/scripts plus sanitized reference results for comparison.

## Prerequisites

- From repository root:
  - non-SOC: `./vasp_std`
  - SOC: `./vasp_ncl`
- `mpirun`
- Python 3 with `numpy`, `matplotlib`
- Optional: `rsgrad` (auto-export `dft_band.txt` in band stage)

## Reproduce Non-SOC (Plain)

```bash
cd MoSe2-noSOC/01_scf && NPROCS=32 bash run.sh
cd ../02_band_dft && NPROCS=32 bash run.sh
cd ../03_wannier_lib && NPROCS=32 bash run.sh
cd ../04_compare && bash run.sh
```

Outputs to check:
- `03_wannier_lib/wannier90_band.dat`
- `04_compare/band_compare.png`
- `04_compare/band_compare_summary.txt`

Reference files:
- `MoSe2-noSOC/results_reference/04_compare/band_compare_ref.png`
- `MoSe2-noSOC/results_reference/04_compare/band_compare_summary_ref.txt`

## Reproduce SOC

```bash
cd MoSe2-withSOC/01_scf && NPROCS=32 bash run.sh
cd ../02_band_dft && NPROCS=32 bash run.sh
cd ../03_wannier_lib && NPROCS=32 bash run.sh
cd ../04_compare && bash run.sh
```

Outputs to check:
- `03_wannier_lib/wannier90_band.dat`
- `04_compare/band_compare_soc.png`
- `04_compare/band_compare_soc_summary.txt`

SOC tuning used in `03_wannier_lib/INCAR`:
- `dis_win_min=-8.0`, `dis_win_max=3.30`
- `dis_froz_min=-8.0`, `dis_froz_max=3.20`
- no `exclude_bands`

## Reference Results

| Case | E-fermi (eV) | Compared DFT bands | RMS all (eV) | RMS \|E-EF\|<3 (eV) | Max abs (eV) | DFT gap (eV) | Wannier gap (eV) |
|---|---:|---|---:|---:|---:|---:|---:|
| Non-SOC | -0.938600 | 3-13 | 0.000179 | 0.000180 | 0.002679 | 1.437516 | 1.437426 |
| SOC | -0.773100 | 5-26 | 0.000099 | 0.000118 | 0.004309 | 1.330203 | 1.330114 |

High-symmetry k-path ticks follow `G-M-K-G` with ratio `(G-M):(M-K):(K-G) = sqrt(3):1:2` using `wannier90_band.gnu`.

## New Reproduction Run (2026-04-02)

The source run directories used to copy these references were local scratch paths and are not included in this repository.

### Non-SOC Band Comparison

![Non-SOC Band Comparison](MoSe2-noSOC/results_reference/04_compare/band_compare_ref.png)

Summary (`MoSe2-noSOC/results_reference/04_compare/band_compare_summary_ref.txt`):

- `E-fermi = -0.938600 eV`
- `RMS(all) = 0.000097 eV`
- `RMS(|E-EF|<3) = 0.000086 eV`
- `Max abs mismatch = 0.002549 eV`

### SOC Band Comparison

![SOC Band Comparison](MoSe2-withSOC/results_reference/04_compare/band_compare_soc_ref.png)

Summary (`MoSe2-withSOC/results_reference/04_compare/band_compare_soc_summary_ref.txt`):

- `E-fermi = -0.769600 eV`
- `RMS(all) = 0.000099 eV`
- `RMS(|E-EF|<3) = 0.000118 eV`
- `Max abs mismatch = 0.004310 eV`

## Copied _ref Results In Packages

The fresh-run results were copied into package reference folders with `_ref` suffixes:

- Non-SOC: `MoSe2-noSOC/results_reference/`
- SOC: `MoSe2-withSOC/results_reference/`

Included per stage:

- `01_scf`: `OUTCAR_ref`, `vasplog_ref.txt`
- `02_band_dft`: `OUTCAR_ref`, `vasplog_ref.txt`, `dft_band_ref.txt`
- `03_wannier_lib`: `OUTCAR_ref`, `vasplog_ref.txt`, `wannier90_wout_ref.txt`, `wannier90_band_ref.dat`, `wannier90_band_ref.gnu`, `wannier90_win_ref.win`
- `04_compare`: band-comparison PNG and summary with `_ref` suffix

Sanitization policy:

- User-related information is removed from copied logs (`OUTCAR_ref`, `vasplog_ref.txt`, `wannier90_wout_ref.txt`).
- Absolute home paths are redacted.

## Repository Contents

This repository includes:

- `README.md`
- `MoSe2-noSOC/`
- `MoSe2-withSOC/`

## Attribution

- Co-authored-by: Codex <codex@openai.com>
