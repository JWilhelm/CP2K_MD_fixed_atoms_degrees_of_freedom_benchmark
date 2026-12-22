#!/usr/bin/env python3
"""Long NVT runs of silver (100) slabs with fixed bottom layers, 300 K.

LANGEVIN acts on every free coordinate separately and uses no number of degrees of freedom: its average kinetic energy
is the reference. CSVR and NOSE with REGION GLOBAL use the number of degrees of freedom counted by CP2K.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from make_inputs import AG_FF, ag_slab, fist

for name, n, layers, nfixed, steps in (("Ag144", 6, 4, 72, 1000000), ("Ag16", 2, 4, 8, 2000000)):
    atoms, side = ag_slab(n, layers)
    for t in ("LANGEVIN", "CSVR", "NOSE"):
        md = f"    ENSEMBLE {'LANGEVIN' if t == 'LANGEVIN' else 'NVT'}\n    STEPS {steps}\n    TEMPERATURE 300\n    TIMESTEP 5.0\n"
        if t == "LANGEVIN":
            md += "    &LANGEVIN\n      GAMMA 0.002\n    &END LANGEVIN\n"
        else:
            md += (f"    &THERMOSTAT\n      REGION GLOBAL\n      TYPE {t}\n      &{t}\n        TIMECON 200\n"
                   f"      &END {t}\n    &END THERMOSTAT\n")
        coord = "".join("      %s %.8f %.8f %.8f\n" % a for a in atoms)
        text = f"""&GLOBAL
  PRINT_LEVEL LOW
  PROJECT {name}_{t}
  RUN_TYPE MD
&END GLOBAL

&MOTION
  &CONSTRAINT
    &FIXED_ATOMS
      LIST 1..{nfixed}
    &END FIXED_ATOMS
  &END CONSTRAINT
  &MD
{md}    &PRINT
      &ENERGY
        &EACH
          MD 10
        &END EACH
      &END ENERGY
      &PROGRAM_RUN_INFO
        &EACH
          MD 100000
        &END EACH
      &END PROGRAM_RUN_INFO
    &END PRINT
  &END MD
  &PRINT
    &RESTART OFF
    &END RESTART
    &RESTART_HISTORY OFF
    &END RESTART_HISTORY
    &TRAJECTORY OFF
    &END TRAJECTORY
  &END PRINT
&END MOTION

&FORCE_EVAL
{fist(AG_FF, False, "XYZ")}  &SUBSYS
    &CELL
      ABC {side:.6f} {side:.6f} 30.0
    &END CELL
    &COORD
{coord}    &END COORD
  &END SUBSYS
&END FORCE_EVAL
"""
        open(os.path.join(HERE, f"{name}_{t}.inp"), "w").write(text)
