#!/bin/bash
# All cases with one build. Usage: run_all.sh <label> <cp2k binary> <MPI ranks> <cases at the same time>
H=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ls $H/cases | xargs -P $4 -I{} $H/run_case.sh $1 $2 $3 {}
echo "ALL DONE $1 $3 $(date)"
