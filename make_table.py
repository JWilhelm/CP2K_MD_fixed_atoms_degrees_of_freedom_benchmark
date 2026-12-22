#!/usr/bin/env python3
"""Compares both builds with the reference (reference.json) and writes table_all_cases.md.

A case is right with a build if, on 1 and 2 MPI ranks,
 - no run stops (exception: REGION MASSIVE, CP2K does not allow it with fixed atoms; only the count is compared),
 - the printed degrees of freedom are the reference, in the run from scratch and after the restart,
 - the temperature printed at the restart is the one of the last step before the restart,
 - the restarted run has the same temperature after 20 steps as the continuous run.
Runs without fixed atoms (group "unchanged") are compared differently: all energy files (time, kinetic energy,
temperature, potential energy, conserved quantity) of the two builds must be identical to the last printed digit.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
cases = json.load(open(HERE + "/cases.json"))
reference = json.load(open(HERE + "/reference.json"))


def text(path):
    return open(path, errors="replace").read() if os.path.exists(path) else ""


def dof(out):
    m = re.search(r"DOF\| Degrees of freedom +(-?\d+)", out)
    return int(m.group(1)) if m else None


def temperature(ener):
    lines = [l.split() for l in ener.split("\n") if l and not l.startswith("#")]
    return float(lines[-1][3]) if lines else None


def initial_temperature(out):
    m = re.findall(r"MD_VEL\| Initial temperature \[K\] +(\S+)", out)
    try:
        return float(m[-1])
    except (IndexError, ValueError):
        return None


def same(a, b, tol):
    return a is not None and b is not None and abs(a - b) <= tol*max(abs(a), abs(b), 1.0)


def evaluate(label, ranks, case, ref):
    d = f"{HERE}/results/{label}_{ranks}ranks/{case['name']}/"
    out = {k: text(d + k + ".out") for k in ("continuous", "part1", "part2")}
    ener = {k: temperature(text(d + k + ".ener")) for k in out}
    stops = [k for k in out if "exit code 0" not in text(d + k + ".stderr")]
    n1, n2 = dof(out["continuous"]), dof(out["part2"])
    tol = 1.0E-3 if case["system"] == "Ag6N2" else 1.0E-6
    problems = []
    if case.get("region") == "MASSIVE" and case["fixed"]:
        if "Massive thermostats with constraints" not in out["continuous"]:
            problems.append("no message for MASSIVE")
        if n1 != ref:
            problems.append("count")
        return n1, "not allowed", ener, problems
    if stops:
        problems.append("stops: " + ", ".join(stops))
    if n1 != ref or (n2 is not None and n2 != ref):
        problems.append("count")
    if not stops:
        if case.get("constraint_init"):
            if not same(initial_temperature(out["part2"]), case["temperature"], tol):
                problems.append("temperature after CONSTRAINT_INIT")
        else:
            if not same(initial_temperature(out["part2"]), ener["part1"], tol):
                problems.append("temperature at restart")
            if not same(ener["part2"], ener["continuous"], tol):
                problems.append("temperature after 20 steps")
    return n1, n2, ener, problems


def energy_file(label, ranks, name, kind):
    lines = text(f"{HERE}/results/{label}_{ranks}ranks/{name}/{kind}.ener").split("\n")
    return [l.split()[:-1] for l in lines if l and not l.startswith("#")]  # without the last column, the wall time


rows, wrong = [], {"current_master": [], "pull_request": []}
rows_unchanged, different = [], []
for case in cases:
    name, ref = case["name"], reference[case["name"]]
    if "error" in ref:
        raise SystemExit(f"no reference for {name}: {ref['error']}")
    if case["group"] == "unchanged":
        files = [(r, k) for r in (1, 2) for k in ("continuous", "part1", "part2")]
        a = [energy_file("current_master", r, name, k) for r, k in files]
        b = [energy_file("pull_request", r, name, k) for r, k in files]
        identical = all(a) and a == b
        if not identical:
            different.append(name)
        n = [dof(text(f"{HERE}/results/{l}_1ranks/{name}/continuous.out")) for l in ("current_master", "pull_request")]
        rows_unchanged.append([name, str(n[0]), str(n[1]), "yes" if identical else "NO", str(ref["degrees_of_freedom"])])
        continue
    n_ref = ref["degrees_of_freedom"]
    if case.get("region") in ("MOLECULE", "MASSIVE"):
        # one thermostat for each molecule or coordinate: no momentum of the whole system is conserved
        n_ref += ref["conserved"]
    row = [name, str(n_ref)]
    for label in wrong:
        res = [evaluate(label, r, case, n_ref) for r in (1, 2)]
        problems = sorted(set(res[0][3] + res[1][3]))
        if res[0][:2] != res[1][:2]:
            problems.append("1 and 2 ranks differ")
        n1, n2 = res[0][:2]
        row += [str(n1), "-" if n2 is None else str(n2), "; ".join(problems) or "right"]
        if problems:
            wrong[label].append(name)
    rows.append(row)

with open(HERE + "/table_all_cases.md", "w") as f:
    f.write("# Degrees of freedom: all test cases\n\nReference: from the conserved momenta of an NVE trajectory "
            "(count_conserved_momenta.py). start / restart: degrees of freedom printed by CP2K in the run from scratch and "
            "in the restarted run.\n\n## Runs with fixed atoms\n\n"
            f"Wrong with the current CP2K master: {len(wrong['current_master'])} of {len(rows)}. "
            f"Wrong with this pull request: {len(wrong['pull_request'])} of {len(rows)}.\n\n"
            "| case | reference | current CP2K master: start | restart | result | this pull request: start | restart | result |\n"
            "|---|---|---|---|---|---|---|---|\n")
    f.write("".join("| " + " | ".join(r) + " |\n" for r in rows))
    f.write("\n## Runs that this pull request does not change (nothing fixed, or an atom held by a restraint)\n\n"
            f"Energy files different between the two builds: {len(different)} of {len(rows_unchanged)}.\n\n"
            "| case | current CP2K master | this pull request | energy files identical | reference |\n|---|---|---|---|---|\n")
    f.write("".join("| " + " | ".join(r) + " |\n" for r in rows_unchanged))
print(open(HERE + "/table_all_cases.md").read())
