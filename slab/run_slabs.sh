#!/bin/bash
# All slab runs, four at the same time, one core each.
# Usage: run_slabs.sh <binary of the current CP2K master> <binary with the pull request>
export H=$(cd "$(dirname "$0")" && pwd) current_master=$1 pull_request=$2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
run() {
  n=$(basename $2 .inp); mkdir -p $H/results/$1/$n; cd $H/results/$1/$n
  nice -n 10 mpirun --bind-to none -n 1 ${!1} -i $2 -o run.out > run.stderr 2>&1
}
export -f run
for i in $H/Ag144*.inp $H/Ag16*.inp; do echo "current_master $i"; echo "pull_request $i"; done | xargs -P 4 -L 1 bash -c 'run "$@"' _
