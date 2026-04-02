from __future__ import annotations

from pathlib import Path
import re

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
DFT_OUTCAR = ROOT / "02_band_dft" / "OUTCAR"
DFT_TXT = ROOT / "02_band_dft" / "dft_band.txt"
W90_BAND = ROOT / "03_wannier_lib" / "wannier90_band.dat"
W90_GNU = ROOT / "03_wannier_lib" / "wannier90_band.gnu"
OUT_PNG = ROOT / "04_compare" / "band_compare_soc.png"
OUT_TXT = ROOT / "04_compare" / "band_compare_soc_summary.txt"


def read_fermi(outcar: Path) -> float:
    for line in outcar.read_text().splitlines():
        if "E-fermi" in line:
            return float(line.split()[2])
    raise RuntimeError("E-fermi not found")


def read_dft_txt(path: Path) -> tuple[np.ndarray, np.ndarray]:
    data = np.loadtxt(path, comments="#")
    x = data[:, 0] * (2.0 * np.pi)
    bands = data[:, 1:]
    return x, bands


def read_wannier_bands(path: Path) -> tuple[np.ndarray, np.ndarray]:
    blocks = []
    current = []
    for line in path.read_text().splitlines():
        s = line.strip()
        if s:
            current.append([float(x) for x in s.split()])
            continue
        if current:
            blocks.append(np.array(current))
            current = []
    if current:
        blocks.append(np.array(current))
    if not blocks:
        raise RuntimeError("No band blocks found in wannier90_band.dat")
    x = blocks[0][:, 0]
    bands = np.column_stack([blk[:, 1] for blk in blocks])
    return x, bands


def interp_columns(x_src: np.ndarray, y_src: np.ndarray, x_dst: np.ndarray) -> np.ndarray:
    out = np.zeros((len(x_dst), y_src.shape[1]))
    for i in range(y_src.shape[1]):
        out[:, i] = np.interp(x_dst, x_src, y_src[:, i])
    return out


def read_kpath_ticks(gnu_path: Path, x: np.ndarray) -> tuple[list[str], list[float]]:
    if gnu_path.exists():
        text = gnu_path.read_text()
        m = re.search(r"set xtics \((.*)\)", text)
        if m:
            pairs = re.findall(r'"([^"]+)"\s*([-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?)', m.group(1))
            if len(pairs) >= 2:
                return [p[0] for p in pairs], [float(p[1]) for p in pairs]

    npts = len(x)
    i_m = int(round((npts - 1) / 3))
    i_k = int(round(2 * (npts - 1) / 3))
    return ["G", "M", "K", "G"], [x[0], x[i_m], x[i_k], x[-1]]


def select_best_dft_slice(
    dft_interp_all: np.ndarray, w90_sorted: np.ndarray, num_wann: int
) -> tuple[int, np.ndarray, np.ndarray]:
    n_bands = dft_interp_all.shape[1]
    if n_bands < num_wann:
        raise RuntimeError(f"Need at least {num_wann} DFT bands, got {n_bands}")

    best_start = -1
    best_rms = None
    best_dft_sorted = None
    best_delta = None

    for start in range(0, n_bands - num_wann + 1):
        dft_slice = dft_interp_all[:, start : start + num_wann]
        dft_sorted = np.sort(dft_slice, axis=1)
        delta = w90_sorted - dft_sorted
        rms = float(np.sqrt(np.mean(delta ** 2)))
        if (best_rms is None) or (rms < best_rms):
            best_rms = rms
            best_start = start
            best_dft_sorted = dft_sorted
            best_delta = delta

    return best_start, best_dft_sorted, best_delta


def main() -> None:
    ef = read_fermi(DFT_OUTCAR)
    dft_x, dft_bands = read_dft_txt(DFT_TXT)
    w90_x, w90_bands = read_wannier_bands(W90_BAND)

    dft_interp_all = interp_columns(dft_x, dft_bands, w90_x)
    w90_rel = w90_bands - ef

    w90_sorted = np.sort(w90_rel, axis=1)
    num_wann = w90_sorted.shape[1]
    start, dft_sorted, delta = select_best_dft_slice(dft_interp_all, w90_sorted, num_wann)
    stop = start + num_wann

    rms_all = float(np.sqrt(np.mean(delta**2)))
    win = (dft_sorted > -3.0) & (dft_sorted < 3.0)
    rms_near = float(np.sqrt(np.mean(delta[win] ** 2))) if np.any(win) else float("nan")
    max_abs = float(np.max(np.abs(delta)))
    gamma_max = float(np.max(np.abs(delta[0])))

    labels, label_x = read_kpath_ticks(W90_GNU, w90_x)

    fig, ax = plt.subplots(figsize=(8, 6), dpi=180)
    for i in range(dft_sorted.shape[1]):
        ax.plot(w90_x, dft_sorted[:, i], color="0.65", lw=1.0)
        ax.plot(w90_x, w90_sorted[:, i], color="#c7332e", lw=1.0, alpha=0.9)
    for xpos in label_x:
        ax.axvline(x=xpos, color="0.8", lw=0.8)
    ax.axhline(y=0.0, color="0.25", lw=0.8, ls="--")
    ax.set_xticks(label_x, labels)
    ax.set_xlim(w90_x[0], w90_x[-1])
    ax.set_ylim(-6.5, 6.0)
    ax.set_ylabel("Energy - E$_F$ (eV)")
    ax.set_title("MoSe$_2$ SOC: DFT (gray) vs Wannier (red)")
    fig.tight_layout()
    fig.savefig(OUT_PNG)

    dft_vbm = float(np.max(dft_sorted[dft_sorted <= 0.0]))
    dft_cbm = float(np.min(dft_sorted[dft_sorted > 0.0]))
    w90_vbm = float(np.max(w90_sorted[w90_sorted <= 0.0]))
    w90_cbm = float(np.min(w90_sorted[w90_sorted > 0.0]))

    lines = [
        f"Band-run E-fermi used for alignment = {ef:.6f} eV",
        f"Compared DFT bands {start + 1}-{stop} against {num_wann} Wannier bands",
        f"RMS mismatch over all points = {rms_all:.6f} eV",
        f"RMS mismatch for |E-EF| < 3 eV = {rms_near:.6f} eV",
        f"Gamma-point max mismatch = {gamma_max:.6f} eV",
        f"Maximum absolute mismatch = {max_abs:.6f} eV",
        f"DFT gap estimate = {dft_cbm - dft_vbm:.6f} eV",
        f"Wannier gap estimate = {w90_cbm - w90_vbm:.6f} eV",
    ]
    OUT_TXT.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
