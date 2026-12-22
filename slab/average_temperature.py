#!/usr/bin/env python3
"""Average kinetic energy of the long slab runs with the statistical error from block averages.

Usage: average_temperature.py   (reads results/<build>/<run>/*.ener, writes slab/table.md)
The kinetic energy (column 3 of the .ener file) does not depend on any count. T = 2 E_kin / (3 N_free k_B) uses the 3 N_free
free coordinates. The first 10 % of every run are left out. Error: standard deviation of 40 block averages / sqrt(40).
"""
import glob, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
K_PER_HARTREE = 315775.0248
BLOCKS = 40
FREE = {"Ag144": 72, "Ag16": 8}

out = ["| slab | thermostat | build | degrees of freedom in CP2K | steps | T of the free atoms (K) | T printed by CP2K (K) |",
       "|---|---|---|---|---|---|---|"]
for system in FREE:
    for t in ("LANGEVIN", "CSVR", "NOSE"):
        for build in ("current_master", "pull_request"):
            d = f"{HERE}/results/{build}/{system}_{t}"
            files = glob.glob(d + "/*.ener*")
            if not files:
                out.append(f"| {system} | {t} | {build} | no result | | | |")
                continue
            data = np.loadtxt(files[0], usecols=(0, 2, 3))
            data = data[len(data)//10:]
            data = data[:len(data)//BLOCKS*BLOCKS]
            kelvin = 2*data[:, 1]*K_PER_HARTREE/(3*FREE[system])
            n = [l.split()[-1] for l in open(d + "/run.out", errors="replace") if "DOF| Degrees of freedom" in l]
            col = []
            for x in (kelvin, data[:, 2]):
                b = x.reshape(BLOCKS, -1).mean(axis=1)
                col.append(f"{b.mean():.2f} ± {b.std(ddof=1)/BLOCKS**.5:.2f}")
            out.append(f"| {system} | {t} | {build.replace('_', ' ')} | {n[0]} | {int(data[-1, 0])} | {col[0]} | {col[1]} |")
open(HERE + "/table.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
