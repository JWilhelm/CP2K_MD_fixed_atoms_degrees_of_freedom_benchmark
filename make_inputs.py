#!/usr/bin/env python3
"""Writes all inputs of the test set (molecular dynamics with fixed atoms) and the list cases.json.

The set is fixed here, before any run. Every case has four inputs in cases/<case>/:
  momenta.inp     NVE, start velocities written in the input: gives the reference (see count_conserved_momenta.py)
  continuous.inp  20 steps with the ensemble of the case, velocities drawn by CP2K
  part1.inp       the first 10 steps
  part2.inp       continues part1 for 10 steps with &EXT_RESTART
"""
import json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
A_AG = 4.10  # lattice constant of the silver cluster in Angstrom


def ag14():
    corners = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    faces = [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
    return [("Ag",) + tuple(A_AG*x + 1.0 for x in p) for p in corners + faces]


def ag_slab(n, layers):
    """fcc (100) slab, n x n surface cell, square lattice of nearest neighbours"""
    d = 4.0863/2**0.5
    return [("Ag", d*(i + 0.5*(l % 2)), d*(j + 0.5*(l % 2)), 1.0 + l*4.0863/2)
            for l in range(layers) for i in range(n) for j in range(n)], d*n


def water(n):
    """n x n x n molecules on a cubic lattice (3.1 Angstrom), orientations drawn with a fixed seed"""
    rng = random.Random(2992)
    atoms = []
    for i in range(n):
        for j in range(n):
            for k in range(n):
                o = [3.1*i + 1.5, 3.1*j + 1.5, 3.1*k + 1.5]
                while True:
                    u = [rng.gauss(0, 1) for _ in range(3)]
                    v = [rng.gauss(0, 1) for _ in range(3)]
                    nu = sum(x*x for x in u)**.5
                    u = [x/nu for x in u]
                    uv = sum(x*y for x, y in zip(u, v))
                    v = [y - uv*x for x, y in zip(u, v)]
                    nv = sum(x*x for x in v)**.5
                    if nv > 0.2:
                        break
                v = [x/nv for x in v]
                c, s = -0.3338068592, 0.9426414911  # angle H-O-H of 109.5 degrees
                atoms += [("O", *o), ("H", *(a + 1.0*b for a, b in zip(o, u))),
                          ("H", *(a + c*b + s*d for a, b, d in zip(o, u, v)))]
    return atoms


AG_FF = """      &NONBONDED
        &LENNARD-JONES
          ATOMS Ag Ag
          EPSILON [K_e] 2294.7
          SIGMA 2.6326
          RCUT 8.0
        &END LENNARD-JONES
      &END NONBONDED
      &CHARGE
        ATOM Ag
        CHARGE 0.0
      &END CHARGE"""

WATER_FF = """      &BEND
        ATOMS H O H
        K 0.12
        THETA0 1.911
      &END BEND
      &BOND
        ATOMS O H
        K 0.47
        R0 1.89
      &END BOND
      &CHARGE
        ATOM O
        CHARGE -0.82
      &END CHARGE
      &CHARGE
        ATOM H
        CHARGE 0.41
      &END CHARGE
      &NONBONDED
        &LENNARD-JONES
          ATOMS O O
          EPSILON [K_e] 78.2
          SIGMA 3.166
          RCUT 6.0
        &END LENNARD-JONES
        &LENNARD-JONES
          ATOMS O H
          EPSILON 0.0
          SIGMA 3.0
          RCUT 6.0
        &END LENNARD-JONES
        &LENNARD-JONES
          ATOMS H H
          EPSILON 0.0
          SIGMA 3.0
          RCUT 6.0
        &END LENNARD-JONES
      &END NONBONDED"""

XTB = """  METHOD QS
  &DFT
    &QS
      METHOD xTB
      &XTB
        GFN_TYPE 1
        CHECK_ATOMIC_CHARGES F
        DO_EWALD F
      &END XTB
    &END QS
    &POISSON
      PERIODIC NONE
      POISSON_SOLVER MT
    &END POISSON
    &SCF
      ADDED_MOS 10
      EPS_SCF 1.0E-6
      MAX_SCF 1000
      SCF_GUESS MOPAC
      &MIXING
        ALPHA 0.05
        METHOD BROYDEN_MIXING
        NBROYDEN 15
      &END MIXING
      &SMEAR ON
        ELECTRONIC_TEMPERATURE 5000
        METHOD FERMI_DIRAC
      &END SMEAR
      &PRINT
        &RESTART OFF
        &END RESTART
      &END PRINT
    &END SCF
  &END DFT
"""


def fist(ff, charges, periodic):
    ewald = "        EWALD_TYPE NONE\n"
    if charges and periodic != "NONE":
        ewald = "        ALPHA 0.5\n        EWALD_TYPE EWALD\n        GMAX 15\n"
    return (f"  METHOD FIST\n  &MM\n    &FORCEFIELD\n{ff}\n      &SPLINE\n        EMAX_SPLINE 100.0\n      &END SPLINE\n"
            f"    &END FORCEFIELD\n    &POISSON\n      PERIODIC {periodic if charges else 'NONE'}\n"
            f"      &EWALD\n{ewald}      &END EWALD\n    &END POISSON\n  &END MM\n")


def fixed_section(fixed):
    s = ""
    for comp, atoms, *k in fixed:
        s += f"    &FIXED_ATOMS\n      COMPONENTS_TO_FIX {comp}\n      LIST {' '.join(map(str, atoms))}\n"
        if k:
            s += f"      &RESTRAINT\n        K {k[0]}\n      &END RESTRAINT\n"
        s += "    &END FIXED_ATOMS\n"
    return s


MASS = {"Ag": 107.8682, "O": 15.9994, "H": 1.00794, "N": 14.0067}


def velocities(atoms, temperature):
    """Maxwell velocities in atomic units, fixed seed, set to zero by CP2K along fixed components"""
    rng = random.Random(6)
    kt = temperature/315775.0248
    return [[rng.gauss(0, 1)*(kt/(MASS[a[0]]*1822.888486))**.5 for _ in range(3)] for a in atoms]


def write_input(case, kind):
    c = case
    steps = {"momenta": c["steps_momenta"], "continuous": 20, "part1": 10, "part2": 10}[kind]
    md = f"  &MD\n    ENSEMBLE {'NVE' if kind == 'momenta' else c['ensemble']}\n    STEPS {steps}\n"
    md += f"    TEMPERATURE {c['temperature']}\n    TIMESTEP {c['timestep']}\n"
    if c["ensemble"] == "NVT" and kind != "momenta":
        md += f"    &THERMOSTAT\n      REGION {c['region']}\n      TYPE {c['thermostat']}\n"
        md += f"      &{c['thermostat']}\n        TIMECON 100\n      &END {c['thermostat']}\n    &END THERMOSTAT\n"
    if kind == "momenta":
        md += "    &PRINT\n      &PROGRAM_RUN_INFO OFF\n      &END PROGRAM_RUN_INFO\n    &END PRINT\n"
    md += "  &END MD\n"
    cons = fixed_section(c["fixed"])
    if c.get("rigid_water"):
        cons += "    &G3X3\n      ATOMS 1 2 3\n      DISTANCES 1.8897 1.8897 3.0859\n      MOLNAME WAT\n    &END G3X3\n"
    if c.get("constraint_init"):
        cons = "    CONSTRAINT_INIT T\n" + cons
    if cons:
        cons = "  &CONSTRAINT\n" + cons + "  &END CONSTRAINT\n"
    each = 5 if kind == "momenta" else 1000000
    prints = ("  &PRINT\n    &RESTART\n      BACKUP_COPIES 0\n      &EACH\n        MD 10\n      &END EACH\n    &END RESTART\n"
              "    &RESTART_HISTORY OFF\n    &END RESTART_HISTORY\n"
              f"    &TRAJECTORY\n      &EACH\n        MD {each}\n      &END EACH\n    &END TRAJECTORY\n"
              f"    &VELOCITIES {'ON' if kind == 'momenta' else 'OFF'}\n      &EACH\n        MD {each}\n      &END EACH\n    &END VELOCITIES\n"
              "  &END PRINT\n")
    if kind == "momenta":
        prints = prints.replace("    &RESTART\n", "    &RESTART OFF\n")
    coord = "".join(f"      {a[0]} {a[1]:.8f} {a[2]:.8f} {a[3]:.8f}" + (" WAT" if c["system"].startswith("water") else "") + "\n"
                    for a in c["atoms"])
    vel = ""
    if kind == "momenta":
        vel = "    &VELOCITY\n" + "".join("      %.12f %.12f %.12f\n" % tuple(v)
                                          for v in velocities(c["atoms"], c["temperature"])) + "    &END VELOCITY\n"
    method = XTB if c["system"].startswith("Ag6N2") else fist(AG_FF if c["system"][:2] == "Ag" else WATER_FF,
                                                              c["system"][:2] != "Ag", c["periodic"])
    topology = ""
    if c["system"].startswith("water"):
        topology = "    &TOPOLOGY\n      CONNECTIVITY GENERATE\n    &END TOPOLOGY\n"
    text = f"&GLOBAL\n  PRINT_LEVEL LOW\n  PROJECT {kind}\n  RUN_TYPE MD\n&END GLOBAL\n\n"
    if kind == "part2":
        text += "&EXT_RESTART\n  RESTART_FILE_NAME part1-1.restart\n&END EXT_RESTART\n\n"
    text += f"&MOTION\n{cons}{md}{prints}&END MOTION\n\n&FORCE_EVAL\n{method}  &SUBSYS\n    &CELL\n"
    text += f"      ABC {' '.join('%.6f' % x for x in c['abc'])}\n      PERIODIC {c['periodic']}\n    &END CELL\n"
    text += f"    &COORD\n{coord}    &END COORD\n{vel}{topology}  &END SUBSYS\n&END FORCE_EVAL\n"
    d = os.path.join(HERE, "cases", c["name"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, kind + ".inp"), "w") as f:
        f.write(text)


cases = []


def add(name, system, atoms, abc, periodic, fixed, group, **kw):
    case = dict(name=name, system=system, atoms=atoms, abc=abc, periodic=periodic, fixed=fixed, group=group,
                ensemble="NVE", temperature=300, timestep=4.0, steps_momenta=1000)
    case.update(kw)
    cases.append(case)


LAYER = [1, 3, 5, 7, 9]  # bottom layer (z) of the cluster of 14 atoms
PATTERNS = {
    "1_atom": [("XYZ", [1])],
    "2_atoms": [("XYZ", [1, 8])],
    "3_atoms_on_a_line": [("XYZ", [1, 9, 7])],
    "3_atoms_not_on_a_line": [("XYZ", [1, 2, 3])],
    "10_atoms": [("XYZ", list(range(1, 11)))],
    "13_atoms_one_free": [("XYZ", list(range(1, 14)))],
    "X_of_1_atom": [("X", [1])],
    "Y_of_1_atom": [("Y", [1])],
    "Z_of_1_atom": [("Z", [1])],
    "XY_of_1_atom": [("XY", [1])],
    "XZ_of_1_atom": [("XZ", [1])],
    "YZ_of_1_atom": [("YZ", [1])],
    "Z_of_bottom_layer": [("Z", LAYER)],
    "XY_of_bottom_layer": [("XY", LAYER)],
    "XY_of_2_atoms_same_x_and_y": [("XY", [1, 2])],
    "XY_of_2_atoms_different_y": [("XY", [1, 4])],
    "X_of_1_atom_Y_of_another": [("X", [1]), ("Y", [8])],
    "1_atom_and_Z_of_another": [("XYZ", [2]), ("Z", [8])],
    "1_atom_and_XY_of_another_same_x_and_y": [("XYZ", [2]), ("XY", [1])],
    "Z_of_all_atoms": [("Z", list(range(1, 15)))],
}
BOX = {"NONE": [40.0, 40.0, 40.0], "XYZ": [8.2, 8.2, 8.2], "Z": [40.0, 40.0, 8.2], "XY": [8.2, 8.2, 40.0]}
for periodic in ("NONE", "XYZ", "Z", "XY"):
    for pattern, fixed in PATTERNS.items():
        if periodic in ("Z", "XY") and pattern not in (
                "1_atom", "2_atoms", "10_atoms", "Z_of_1_atom", "X_of_1_atom", "XY_of_1_atom",
                "Z_of_bottom_layer", "XY_of_2_atoms_same_x_and_y"):
            continue
        add(f"Ag14_periodic_{periodic}_fixed_{pattern}", "Ag14", ag14(), BOX[periodic], periodic, fixed, "fixed atoms")

# smallest systems
dimer = [("Ag", 1.0, 1.0, 1.0), ("Ag", 1.0, 1.0, 3.9)]
for periodic in ("NONE", "XYZ"):
    add(f"Ag2_periodic_{periodic}_fixed_1_atom", "Ag2", dimer, BOX[periodic], periodic, [("XYZ", [1])], "fixed atoms")
    add(f"Ag2_periodic_{periodic}_fixed_Z_of_1_atom", "Ag2", dimer, BOX[periodic], periodic, [("Z", [1])], "fixed atoms")
    add(f"Ag2_periodic_{periodic}_fixed_Z_of_2_atoms", "Ag2", [dimer[0], ("Ag", 3.9, 1.0, 1.0)], BOX[periodic], periodic,
        [("Z", [1, 2])], "fixed atoms")
chain = [("Ag", 20.0, 20.0, 5.0 + 2.9*i) for i in range(8)]
add("Ag8_chain_periodic_NONE_fixed_6_atoms", "Ag8", chain, BOX["NONE"], "NONE", [("XYZ", [1, 2, 3, 4, 5, 6])], "fixed atoms")

# added on 22 December 2026 after a review of the code: atoms that can move along one line only
add("Ag8_chain_periodic_NONE_fixed_XY_of_all_atoms", "Ag8", chain, BOX["NONE"], "NONE", [("XY", list(range(1, 9)))], "fixed atoms")
add("Ag8_chain_periodic_Z_fixed_XY_of_all_atoms", "Ag8", chain, [40.0, 40.0, 23.2], "Z", [("XY", list(range(1, 9)))], "fixed atoms")
add("Ag2_periodic_NONE_fixed_1_atom_and_XY_of_the_other", "Ag2", dimer, BOX["NONE"], "NONE", [("XYZ", [1]), ("XY", [2])],
    "fixed atoms")

# water: 8 molecules
W, L = water(2), 6.8
for periodic in ("NONE", "XYZ"):
    abc = [30.0]*3 if periodic == "NONE" else [L]*3
    w = dict(timestep=0.5, steps_momenta=4000)
    add(f"water8_periodic_{periodic}_fixed_O_of_1_molecule", "water8", W, abc, periodic, [("XYZ", [1])], "fixed atoms", **w)
    add(f"water8_periodic_{periodic}_fixed_1_molecule", "water8", W, abc, periodic, [("XYZ", [1, 2, 3])], "fixed atoms", **w)
    add(f"water8_periodic_{periodic}_fixed_Z_of_all_O", "water8", W, abc, periodic, [("Z", list(range(1, 25, 3)))], "fixed atoms", **w)
    add(f"water8_rigid_periodic_{periodic}_fixed_O_of_1_molecule", "water8", W, abc, periodic, [("XYZ", [1])], "fixed atoms",
        rigid_water=True, **w)

# the system of the issue, GFN1-xTB
Z = [4.5125991135, 7.1266470125, 9.8397010356, 12.4784725315, 15.1960816642, 17.8005774543, 20.1958598595, 21.3199675854]
issue = [("Ag" if i < 6 else "N", 5.0, 5.0, z) for i, z in enumerate(Z)]
for n in (1, 2, 6):
    add(f"Ag6N2_xTB_periodic_NONE_fixed_{n}_Ag", "Ag6N2", issue, [20.0, 20.0, 35.0], "NONE",
        [("XYZ", list(range(1, n + 1)))], "fixed atoms", timestep=0.5, steps_momenta=8000)
add("Ag6N2_xTB_periodic_NONE_fixed_6_Ag_CONSTRAINT_INIT", "Ag6N2", issue, [20.0, 20.0, 35.0], "NONE",
    [("XYZ", list(range(1, 7)))], "fixed atoms", timestep=0.5, steps_momenta=8000, constraint_init=True)

# thermostats
slab, side = ag_slab(2, 4)
for thermostat in ("NOSE", "CSVR"):
    for region in ("GLOBAL", "MOLECULE", "MASSIVE"):
        t = dict(ensemble="NVT", thermostat=thermostat, region=region)
        add(f"Ag16_slab_{thermostat}_{region}_fixed_2_bottom_layers", "Ag16", slab, [side, side, 25.0], "XYZ",
            [("XYZ", list(range(1, 9)))], "fixed atoms", **t)
        add(f"water8_{thermostat}_{region}_fixed_O_of_2_molecules", "water8", W, [L]*3, "XYZ", [("XYZ", [1, 4])],
            "fixed atoms", timestep=0.5, steps_momenta=4000, **t)
        add(f"Ag14_periodic_NONE_{thermostat}_{region}_fixed_1_atom", "Ag14", ag14(), BOX["NONE"], "NONE", [("XYZ", [1])],
            "fixed atoms", **t)

# not changed by the pull request: no fixed atoms, or atoms held by a spring (restraint)
for periodic in ("NONE", "XYZ", "Z", "XY"):
    add(f"Ag14_periodic_{periodic}_nothing_fixed", "Ag14", ag14(), BOX[periodic], periodic, [], "unchanged")
add("Ag8_chain_periodic_NONE_nothing_fixed", "Ag8", chain, BOX["NONE"], "NONE", [], "unchanged")
add("water8_periodic_NONE_nothing_fixed", "water8", W, [30.0]*3, "NONE", [], "unchanged", timestep=0.5, steps_momenta=4000)
add("water8_periodic_XYZ_nothing_fixed", "water8", W, [L]*3, "XYZ", [], "unchanged", timestep=0.5, steps_momenta=4000)
for periodic in ("NONE", "XYZ"):
    add(f"Ag14_periodic_{periodic}_restrained_1_atom", "Ag14", ag14(), BOX[periodic], periodic, [("XYZ", [1], 0.05)], "unchanged")

if __name__ == "__main__":
    for case in cases:
        for kind in ("momenta", "continuous", "part1", "part2"):
            write_input(case, kind)
    with open(os.path.join(HERE, "cases.json"), "w") as f:
        json.dump([{k: v for k, v in c.items() if k != "atoms"} | {"natom": len(c["atoms"])} for c in cases], f, indent=1)
    print(len(cases), "cases,", sum(c["group"] == "fixed atoms" for c in cases), "with fixed atoms")
