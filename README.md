# CP2K: degrees of freedom of molecular dynamics with fixed atoms

Inputs, outputs and scripts for CP2K issue 2992.

## What is wrong

The temperature is T = 2 E_kin / (f k_B) with the kinetic energy E_kin and the number of degrees of freedom f. CP2K subtracts the translations (3) and rotations (up to 3) of the whole system from this number, because their momentum is conserved. With `&CONSTRAINT &FIXED_ATOMS` most of these momenta are not conserved: the fixed atoms hold the system. The current CP2K master subtracts them all the same. The number is then too small, the printed temperature is too high, and a thermostat with `REGION GLOBAL` makes the free atoms too cold. With two free atoms the number is 0 or 1 instead of 5 or 6; if it is 0 although the atoms move, a run continued with `&EXT_RESTART` aborts.

## Test set

`make_inputs.py` writes all inputs (`cases/`) and the list `cases.json`. The set was fixed before the runs: a silver cluster (14 atoms, Lennard-Jones) with twenty different sets of fixed atoms and fixed components in periodic and non-periodic cells, silver dimers, a silver chain, a silver slab, water (8 flexible or rigid molecules), and the six silver atoms with N2 of the issue (GFN1-xTB), with NVE, Nose-Hoover and CSVR thermostats and the regions GLOBAL, MOLECULE and MASSIVE. Three cases with atoms that move along one line only were added after a review of the code; no case was removed. The slab runs in `slab/` are separate. Large output files are compressed; in `slab/results/*/*/run.out` the lines of the single steps are left out.

Each case has four runs: `momenta` (NVE, start velocities in the input), `continuous` (20 steps), `part1` (10 steps) and `part2` (10 more steps from the restart file), with 1 and 2 MPI ranks (`momenta` only with 1).

## Reference

`count_conserved_momenta.py` needs no assumption on the fixed atoms. It calculates the total momentum and the total angular momentum along the NVE trajectory and counts how many combinations of the six components stay constant. The reference is the number of free coordinates minus distance constraints minus this number. With `REGION MOLECULE` or `MASSIVE` every molecule or coordinate has its own thermostat, no momentum of the whole system is conserved, and nothing is subtracted. The limit between constant and not constant was moved from 3E-3 to 3E-5 after the first look at the data, because the higher value took the slow vibration of a single free atom for a constant; the script explains it. The NVE runs of Ag6N2 were lengthened from 400 to 8000 steps, because the atoms start on one line and one momentum had hardly changed after 400 steps in the case with two fixed atoms.

`slab/` holds a second test: long NVT runs of a silver slab with two fixed bottom layers. The Langevin thermostat acts on every free coordinate and uses no number of degrees of freedom, so its average kinetic energy is the reference for Nose-Hoover and CSVR.

## Results

- `table_all_cases.md`: all cases, both versions of CP2K
- `slab/table.md`: average temperatures with statistical errors

With fixed atoms (96 cases): wrong in 90 with the current CP2K master and in 0 with the pull request. In 84 of the 90 the number of degrees of freedom is wrong; in 9 of these the restart aborts, because the number is zero or negative. In the other 6 (`REGION MOLECULE`) the number is right, but the temperature printed at the restart is not the one of the last step before. The 6 cases that are right with both versions have `REGION MASSIVE`: CP2K stops there with the message "Massive thermostats with constraints are impossible!", which the pull request does not change; only the number is compared.

Without fixed atoms, or with atoms held by a restraint (9 cases): all energies and temperatures of the two versions are identical to the last printed digit. The table shows that the number differs from the reference in five of these cases also without fixed atoms or with a restraint (cells periodic in one or two directions, a chain of atoms on one line, restraints). The pull request does not touch them.

Slab with 72 fixed and 72 free atoms at 300 K: the free atoms are 1.4 % too cold with a global thermostat and the current CP2K master (3 of 216 degrees of freedom), with 8 fixed and 8 free atoms 12.5 %.

`side_check_ehrenfest/`: Ehrenfest dynamics, the run type of the issue, for H8 with PBE and six fixed atoms, continued with the propagated wavefunctions. The current CP2K master has 0 degrees of freedom (right: 6), starts at 0 K instead of 300 K and aborts at the restart with the CPASSERT in `initialize_velocities`. With the pull request the number is 6, the run starts at 300 K, and the restart begins with the temperature of the last step before it (323.639060 K). This case is not among the 96.

## Run it again

```
python3 make_inputs.py
./run_all.sh pull_request   <cp2k.psmp with the pull request> 1 4
./run_all.sh pull_request   <cp2k.psmp with the pull request> 2 2
./run_all.sh current_master <cp2k.psmp of the CP2K master>    1 4
./run_all.sh current_master <cp2k.psmp of the CP2K master>    2 2
python3 count_conserved_momenta.py results/pull_request_1ranks
python3 make_table.py
python3 slab/make_slab_inputs.py; slab/run_slabs.sh <CP2K master> <pull request>; python3 slab/average_temperature.py
```

## Versions

CP2K master of 22 December 2026 (commit 45d27ec) without and with the pull request (applied to commit aba92eb989; the two commits differ in no file of `src/motion`), GCC 14.3, Open MPI, release build. Account name and scratch path of the cluster are replaced by `user` and `/scratch/...` in all files (`neutral_paths.py`).
