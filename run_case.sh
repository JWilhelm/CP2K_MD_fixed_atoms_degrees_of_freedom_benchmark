#!/bin/bash
# Runs one case. Usage: run_case.sh <label> <cp2k binary> <MPI ranks> <case>
# Results: results/<label>_<ranks>ranks/<case>/{continuous,part1,part2}.{out,ener}; with one rank also momenta.*
H=$(cd "$(dirname "$0")" && pwd)
R=$H/results/$1_$3ranks/$4
[ -f $R/done ] && exit 0
rm -rf $R; mkdir -p $R; cd $R
KINDS="continuous part1 part2"; [ $3 = 1 ] && KINDS="momenta $KINDS"
for k in $KINDS; do
  timeout 1500 nice -n 10 mpirun --bind-to none -n $3 $2 -i $H/cases/$4/$k.inp -o $k.out > $k.stderr 2>&1
  echo "exit code $?" >> $k.stderr
  [ -f $k-1.ener ] && mv $k-1.ener $k.ener
done
rm -f *.restart* *.wfn* continuous-pos-1.xyz part*-pos-1.xyz
touch done
