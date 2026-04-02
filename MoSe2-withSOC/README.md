# Reproducible MoSe2 Inputs (SOC, VASP6 + Wannier90v3)

This package is a clean, input-only workflow for monolayer MoSe2 SOC band interpolation.

## Layout

- `common/`: `POSCAR`, `POTCAR`
- `01_scf/`: SOC SCF input
- `02_band_dft/`: SOC NSCF high-symmetry DFT band path input
- `03_wannier_lib/`: SOC VASP library-mode Wannier input
- `04_compare/`: SOC DFT-vs-Wannier comparison script
- `results_reference/`: sanitized SOC reference metrics for comparison targets

## Prerequisites

- Run from repository root with binaries available:
  - `./vasp_ncl`
- `mpirun`
- Optional: `rsgrad` (for `dft_band.txt` export)
- Python 3 with `numpy` and `matplotlib`

## Run Order

```bash
cd 01_scf && bash run.sh
cd ../02_band_dft && bash run.sh
cd ../03_wannier_lib && bash run.sh
cd ../04_compare && bash run.sh
```

Use `NPROCS` to control MPI ranks (default `8`), for example:

```bash
NPROCS=32 bash run.sh
```

## Notes

- SOC uses `LNONCOLLINEAR = .TRUE.` and `LSORBIT = .TRUE.`.
- `03_wannier_lib/run.sh` uses `ulimit -s unlimited`.
- Tuned SOC Wannier windows for tight agreement:
  - `dis_win_min = -8.0`, `dis_win_max = 3.30`
  - `dis_froz_min = -8.0`, `dis_froz_max = 3.20`
  - no `exclude_bands`
- Compare step aligns Wannier energies with `E-fermi` from `02_band_dft/OUTCAR`.
- High-symmetry tick positions are parsed from `03_wannier_lib/wannier90_band.gnu`.
- `results_reference/` stores sanitized reference metrics and sanitized `_ref` logs for stage-by-stage verification.
- Fresh-run reference copies are provided directly under `results_reference/` with `_ref` suffixes.
- Sanitized log files include `01_scf/OUTCAR_ref` and `01_scf/vasplog_ref.txt`.
- Sanitized log files include `02_band_dft/OUTCAR_ref` and `02_band_dft/vasplog_ref.txt`.
- Sanitized log files include `03_wannier_lib/OUTCAR_ref`, `03_wannier_lib/vasplog_ref.txt`, and `03_wannier_lib/wannier90_wout_ref.txt`.
