#!/usr/bin/env python3
"""Reference number of degrees of freedom from a trajectory, without any assumption on the fixed atoms.

A rigid motion t + w x r of all atoms has the momentum t.P + w.L with the total momentum P and the total angular
momentum L. P(t) and L(t) are calculated from the positions and velocities of an NVE run (momenta.inp). The number of
combinations of the six components of (P, L) that stay constant during the run is the number of conserved momenta.
Combinations that move no free atom (rotation of two atoms about their axis) are not counted.
Usage: count_conserved_momenta.py <folder results/..._1ranks>   writes reference.json
"""
import gzip, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MASS = {"Ag": 107.8682, "O": 15.9994, "H": 1.00794, "N": 14.0067}
# Largest variation of a constant momentum, relative to its thermal size. In all cases the variations are either below
# 2E-6 (rounding of the printed velocities) or above 1E-3 (not conserved). The first version of this script had 3E-3 here,
# which took the slow vibration of a single free atom between fixed atoms for a constant.
CONSTANT = 3.0E-5


def read_xyz(path):
    lines = (open(path) if os.path.exists(path) else gzip.open(path + ".gz", "rt")).read().split("\n")
    n = int(lines[0])
    frames = [lines[i + 2:i + 2 + n] for i in range(0, len(lines) - n - 1, n + 2)]
    names = [l.split()[0] for l in frames[0]]
    return names, np.array([[[float(x) for x in l.split()[1:4]] for l in f] for f in frames])


def analyse(folder, case):
    names, r = read_xyz(folder + "/momenta-pos-1.xyz")
    _, v = read_xyz(folder + "/momenta-vel-1.xyz")
    n = min(len(r), len(v))
    r, v = r[:n], v[:n]
    m = np.array([MASS[x] for x in names])
    free = np.ones((len(names), 3), bool)
    for f in case["fixed"]:
        if len(f) == 3:
            continue  # restraint: the atom can move
        for a in f[1]:
            for c in f[0]:
                free[a - 1, "XYZ".index(c)] = False
    r = r - r[0, case["fixed"][0][1][0] - 1 if case["fixed"] else 0]
    P = np.einsum("a,tac->tc", m, v)
    L = np.einsum("a,tac->tc", m, np.cross(r, v))
    scale_p = np.sqrt(np.einsum("a,tac->", m**2, v**2)/n/3)
    scale_l = np.sqrt(np.einsum("a,tac->", m**2, np.cross(r, v)**2)/n/3)
    scale_l = scale_l or 1.0  # L = 0 at all times if all atoms move along one line through the origin
    G = np.hstack([P/scale_p, L/scale_l])
    _, s, vt = np.linalg.svd((G - G.mean(axis=0))/np.sqrt(n))
    constant = vt[s < CONSTANT].T/np.array([scale_p]*3 + [scale_l]*3)[:, None]
    # displacements of the free coordinates in these motions, at the last frame
    D = []
    for a in range(len(names)):
        x, y, z = r[-1, a]
        M = np.array([[1, 0, 0, 0, z, -y], [0, 1, 0, -z, 0, x], [0, 0, 1, y, -x, 0]], float)
        D += [M[c] for c in range(3) if free[a, c]]
    sv = np.linalg.svd(np.array(D) @ (constant/np.linalg.norm(constant, axis=0)), compute_uv=False) if constant.size and D else np.array([])
    conserved = int((sv > 1.0E-3).sum())
    constraints = 0
    if case.get("rigid_water"):
        constraints = 3*(len(names)//3)
    return dict(conserved=conserved, degrees_of_freedom=int(free.sum()) - constraints - conserved,
                variation=[float("%.2e" % x) for x in s], displacement=[float("%.2e" % x) for x in sv])


if __name__ == "__main__":
    out = {}
    for case in json.load(open(HERE + "/cases.json")):
        try:
            out[case["name"]] = analyse(os.path.join(sys.argv[1], case["name"]), case)
        except Exception as e:
            out[case["name"]] = dict(error=repr(e))
        print(case["name"], out[case["name"]])
    json.dump(out, open(HERE + "/reference.json", "w"), indent=1)
