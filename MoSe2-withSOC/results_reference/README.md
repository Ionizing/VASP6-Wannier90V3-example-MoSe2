# SOC Reference Results

This folder stores sanitized reference outputs for the SOC reproducible package.
The layout is flattened (no `new_run_ref/`).

## Included Stage Outputs

- `01_scf/`: `OUTCAR_ref`, `vasplog_ref.txt`
- `02_band_dft/`: `OUTCAR_ref`, `vasplog_ref.txt`, `dft_band_ref.txt`
- `03_wannier_lib/`: `OUTCAR_ref`, `vasplog_ref.txt`, `wannier90_wout_ref.txt`, `wannier90_band_ref.dat`, `wannier90_band_ref.gnu`, `wannier90_win_ref.win`
- `04_compare/`: `band_compare_soc_ref.png`, `band_compare_soc_summary_ref.txt`

## Sanitization

- User-related information is redacted from copied text logs.
- Absolute home-directory paths are redacted.
