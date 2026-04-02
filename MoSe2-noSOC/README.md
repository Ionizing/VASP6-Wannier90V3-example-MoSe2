# Reproducible MoSe2 Inputs (Non-SOC, VASP6 + Wannier90v3)

This package is a clean, input-only workflow for monolayer MoSe2 band interpolation.

## Layout

- `common/`: `POSCAR`, `POTCAR`
- `01_scf/`: SCF input
- `02_band_dft/`: NSCF high-symmetry DFT band path input
- `03_wannier_lib/`: VASP library-mode Wannier input
- `04_compare/`: DFT-vs-Wannier comparison script
- `results_reference/`: sanitized reference outputs for reader-side comparison

## Prerequisites

- Run from repository root with binaries available:
  - `./vasp_std`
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

- `03_wannier_lib/run.sh` uses `ulimit -s unlimited`.
- Compare step aligns Wannier energies with `E-fermi` from `02_band_dft/OUTCAR`.
- High-symmetry tick positions are parsed from `03_wannier_lib/wannier90_band.gnu`.
- `results_reference/` includes comparison artifacts and sanitized `_ref` logs for stage-by-stage verification.
- Fresh-run reference copies are provided directly under `results_reference/` with `_ref` suffixes.
- Sanitized log files include `01_scf/OUTCAR_ref` and `01_scf/vasplog_ref.txt`.
- Sanitized log files include `02_band_dft/OUTCAR_ref` and `02_band_dft/vasplog_ref.txt`.
- Sanitized log files include `03_wannier_lib/OUTCAR_ref`, `03_wannier_lib/vasplog_ref.txt`, and `03_wannier_lib/wannier90_wout_ref.txt`.
