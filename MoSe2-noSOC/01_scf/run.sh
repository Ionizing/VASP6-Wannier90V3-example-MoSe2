#!/usr/bin/env bash
set -euo pipefail

NPROCS=${NPROCS:-8}

ln -sf ../common/POSCAR POSCAR
ln -sf ../common/POTCAR POTCAR

[ -x ../../vasp_std ] || { echo "Error: ../../vasp_std not found or not executable"; exit 1; }

export OMP_NUM_THREADS=1
mpirun -np "$NPROCS" ../../vasp_std > vasp.out 2>&1
