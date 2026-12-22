#!/bin/bash
# Usage: run.sh <label> <cp2k binary>
H=$(cd "$(dirname "$0")" && pwd); mkdir -p $H/$1; cd $H/$1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for k in part1 part2; do nice -n 10 mpirun --bind-to none -n 1 $2 -i ../$k.inp -o $k.out > $k.stderr 2>&1; echo "exit code $?" >> $k.stderr; done
rm -f *.wfn* *.rtpwfn* *.restart*
