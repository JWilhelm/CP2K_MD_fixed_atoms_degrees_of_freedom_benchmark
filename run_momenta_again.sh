#!/bin/bash
# The NVE run of single cases again (longer). Usage: run_momenta_again.sh <cp2k binary> <case> ...
H=$(cd "$(dirname "$0")" && pwd); B=$1; shift
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for c in "$@"; do (cd $H/results/pull_request_1ranks/$c; rm -f momenta*; nice -n 10 mpirun --bind-to none -n 1 $B -i $H/cases/$c/momenta.inp -o momenta.out > momenta.stderr 2>&1; echo "exit code $?" >> momenta.stderr; mv momenta-1.ener momenta.ener) & done
wait
