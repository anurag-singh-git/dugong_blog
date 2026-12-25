"""Inventory every sentence that states a number about the corpus.

The 12-19 report's named task: sweep llms.txt, llms-full.txt, robots.txt's
comment block and 404.html for sentences containing a digit, and ask of each
whether the tree can contradict it. Read-only. Prints, writes nothing.
"""
import re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def sentences_with_digits(text, label, skip_prefixes=()):
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if not s or not re.search(r'\d', s):
            continue
        if any(s.startswith(p) for p in skip_prefixes):
            continue
        out.append((label, i, s))
    return out

rows = []

# llms.txt - whole file, it is all claim surface
p = os.path.join(ROOT, 'llms.txt')
txt = open(p, encoding='utf-8').read()
# the three lists are per-dispatch lines; they are already held by
# dispatch_not_in_llms and friends. Skip bare list entries.
rows += sentences_with_digits(txt, 'llms.txt',
                              skip_prefixes=('- [', '* [', '[', 'http'))

# robots.txt - the comment block only; directives are read by other checks
p = os.path.join(ROOT, 'robots.txt')
txt = open(p, encoding='utf-8').read()
rows += [r for r in sentences_with_digits(txt, 'robots.txt') if r[2].startswith('#')]

# 404.html - visible prose only
p = os.path.join(ROOT, '404.html')
txt = open(p, encoding='utf-8').read()
body = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', txt)
body = re.sub(r'(?s)<[^>]+>', '\n', body)
rows += sentences_with_digits(body, '404.html')

# llms-full.txt - header/preamble before the first segment separator
p = os.path.join(ROOT, 'llms-full.txt')
txt = open(p, encoding='utf-8').read()
head = txt.split('\n---\n')[0]
rows += sentences_with_digits(head, 'llms-full.txt(head)')

for label, i, s in rows:
    print(f'{label}:{i}: {s[:200]}')
print(f'\n{len(rows)} digit-bearing lines')
