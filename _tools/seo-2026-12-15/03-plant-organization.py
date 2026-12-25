#!/usr/bin/env python3
"""Plant each publisher-identity branch and watch it fire.

The 11-16 rule: a report that says a check was added is not evidence that it
runs. The 12-08 rule: the plant that proves a check works is itself a check,
so it matches the FAIL category header rather than a bare substring, because a
key name can also appear in a coverage note. The 12-14 rule: plants belong on
a copy outside the mounted folder, never in the tree, because the device
shell's time limit makes SIGKILL routine and a `finally` cannot survive it.

    python3 03-plant-organization.py <copy-dir> [branch ...]
"""
import subprocess
import sys
import os

BASE = "https://blog.dugong.live/"
EMPLOYEE_PRIYA = ('        {\n          "@id": "%s#priya-singh"\n        },\n'
                  % BASE)

# name -> (file, search, replace, expected fail key)
PLANTS = {
    "legalname_absent": (
        "index.html",
        '      "legalName": "Dugong AI Inc.",\n',
        '',
        "organization_without_legalname"),
    "legalname_wrong": (
        "index.html",
        '"legalName": "Dugong AI Inc."',
        '"legalName": "Dugong Incorporated"',
        "organization_without_legalname"),
    "canon_ambiguous": (
        "index.html",
        '      "knowsAbout": [\n',
        '      "knowsAboutX": [\n',
        "organization_without_legalname"),
    "worksfor_dropped": (
        "index.html",
        EMPLOYEE_PRIYA,
        '',
        "worksfor_not_reciprocated"),
    "employee_unresolved": (
        "index.html",
        '"@id": "%s#aanya-rao"\n        }\n      ],' % BASE,
        '"@id": "%s#nobody-at-all"\n        }\n      ],' % BASE,
        "organization_employee_unresolved"),
}


def run(root):
    p = subprocess.run([sys.executable, "_tools/seo-check.py", "--quiet"],
                       cwd=root, capture_output=True, text=True, timeout=300)
    return p.stdout + p.stderr


def plant(root, name):
    fn, old, new, key = PLANTS[name]
    path = os.path.join(root, fn)
    before = open(path, encoding="utf-8").read()
    if before.count(old) < 1:
        print("  %-20s PLANT DID NOT LAND (search text absent)" % name)
        return False
    after = before.replace(old, new, 1)
    assert after != before
    try:
        open(path, "w", encoding="utf-8").write(after)
        # 12-04: assert the plant landed before believing a PASS.
        now = open(path, encoding="utf-8").read()
        assert now == after, "plant did not reach disk"
        out = run(root)
        header = "\n  %s (" % key
        fired = header in out
        print("  %-20s %s  expected %s"
              % (name, "FIRES" if fired else "SILENT - CHECK HAS A HOLE", key))
        if not fired:
            print("   ", out.strip().splitlines()[-1][:160])
        return fired
    finally:
        open(path, "w", encoding="utf-8").write(before)
        assert open(path, encoding="utf-8").read() == before, "restore failed"


def main(root, which):
    names = which or list(PLANTS)
    ok = all(plant(root, n) for n in names)
    print("plants:", "all fired" if ok else "AT LEAST ONE DID NOT FIRE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2:]))
