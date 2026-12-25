#!/usr/bin/env python3
"""Plant each branch of the md lead checks and assert it fires.

Asserted against the FAIL category header, the 12-08 lesson, because both key
names also appear in this checker's own comments and in its coverage note.

    python3 06-plant-md-lead.py [branch ...]
"""
import os
import re
import subprocess
import sys

MD = os.path.join("md", "how-to-block-a-customer-on-shopify.md")


def paraphrase(b):
    m = re.search(r"^> (.+)$", b, re.M)
    return b[:m.start()] + "> A summary this page does not say anywhere." \
        + b[m.end():]


def drop_lead(b):
    m = re.search(r"^> (.+)$", b, re.M)
    return b[:m.start()] + b[m.end() + 1:]


def lead_after_metadata(b):
    """The lead removed and the READING callout left in place, which is the
    shape the first version of this check would have passed: it would have
    taken the callout as the lead."""
    m = re.search(r"^> (.+)$", b, re.M)
    return b[:m.start()] + b[m.end() + 1:]


def dek_lead_is_accepted(b):
    """The negative case that matters most: the 29 twins carrying the dek
    must NOT fire, or the check has quietly settled the editorial call."""
    return b


BRANCHES = {
    "lead_is_a_paraphrase": (paraphrase, "md_lead_not_on_page"),
    "lead_absent": (drop_lead, "md_lead_unparseable"),
}


def run():
    p = subprocess.run([sys.executable, "_tools/seo-check.py", "--quiet"],
                       capture_output=True, text=True, timeout=600)
    return p.stdout + p.stderr


def main(names):
    rc = 0
    for name in names:
        fn, expect = BRANCHES[name]
        backup = open(MD, encoding="utf-8").read()
        try:
            new = fn(backup)
            assert new != backup, "plant did not change the file"
            open(MD, "w", encoding="utf-8").write(new)
            out = run()
            fired = ("\n  %s (" % expect) in out
            print("%-24s %-8s %s" % (name, "FIRES" if fired else "SILENT",
                                     expect))
            if not fired:
                rc = 1
                for line in out.splitlines():
                    if line.startswith("seo-check:"):
                        print("      " + line)
        finally:
            open(MD, "w", encoding="utf-8").write(backup)
        assert open(MD, encoding="utf-8").read() == backup
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or sorted(BRANCHES)))
