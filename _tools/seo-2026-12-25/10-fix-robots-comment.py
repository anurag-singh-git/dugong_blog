"""robots.txt's header comment states something the served commit contradicts.

Lines 10-12 have said since 2026-10-21:

    # 2026-10-21: _qa_tmp/ and _to_delete/ were untracked on 2026-10-19 and are
    # no longer in the served commit, so their rules are now belt and braces
    # against a future run committing them again.

A future run did commit them. `git ls-files` reports 254 tracked files under
_qa_tmp/, _to_delete/ and _tools/, and the work tree is now clean and level
with origin/main, so all 254 are in the served commit. The rules are not belt
and braces; they are the only thing keeping those paths out of a crawler.

This is the same failure this file already records for 2026-10-24, when the
_tools/README.md wording "claimed the opposite and would have led a later run
to commit something here believing it was unreachable". A false comment about
what is published is worse than no comment, because the next run reads it.

Rewritten to state what is true on 2026-12-25 and to not depend on anything
being deleted later: whichever way the owner settles the junk files, the
sentence stays true, and robots_comment_served_claim holds it.

Idempotent: compares against the replacement, not against a `in text` test
(the 11-24 lesson). Refuses to write unless every line outside the replaced
block is byte-identical.

Usage: python3 10-fix-robots-comment.py [path-to-robots.txt]
"""
import sys, os, hashlib

OLD = """# 2026-10-21: _qa_tmp/ and _to_delete/ were untracked on 2026-10-19 and are
# no longer in the served commit, so their rules are now belt and braces
# against a future run committing them again. The __deltest.tmp rule was
# removed because that file is gone from the repository and from disk."""

NEW = """# 2026-12-25: _qa_tmp/, _to_delete/ and _tools/ ARE in the served commit, 254
# files of them. The 2026-10-21 note here said the first two were untracked and
# that their rules were therefore belt and braces; a later run committed them
# and the note was not revisited. The Disallow rules below are the only thing
# keeping these paths out of a crawler, so do not remove them on the reasoning
# that nothing is there. The __deltest.tmp rule was removed because that file
# is gone from the repository and from disk."""

path = sys.argv[1] if len(sys.argv) > 1 else "robots.txt"
text = open(path, encoding="utf-8").read()

if NEW in text:
    print("0 written: already current")
    sys.exit(0)
if OLD not in text:
    print("REFUSED: the 2026-10-21 block is not present verbatim; read it first")
    sys.exit(1)

out = text.replace(OLD, NEW, 1)

# Nothing outside the replaced block may move.
before = text.replace(OLD, "\x00")
after = out.replace(NEW, "\x00")
if before != after:
    print("REFUSED: text outside the replaced block would change")
    sys.exit(1)

open(path, "w", encoding="utf-8").write(out)
print("1 written: robots.txt header comment, 4 lines to 7")
