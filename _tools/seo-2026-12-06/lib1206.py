"""Shared JSON-LD text surgery for the 2026-12-06 pass.

The writers edit the ld+json blocks as text rather than reserialising them,
because a reserialise would rewrite every byte of a 110-node graph and no
later diff could show what the pass actually changed. The scanners below skip
string contents, so a brace or bracket inside a description cannot confuse
them.
"""
import json, re, os


def blocks(html):
    """(start, end) of every ld+json block's JSON text."""
    out = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',
                         html, re.S):
        out.append((m.start(1), m.end(1)))
    return out


def _walk(text, start, open_c, close_c):
    """End index (exclusive) of the bracket pair opening at `start`."""
    depth = 0
    in_s = esc = False
    i = start
    while i < len(text):
        c = text[i]
        if in_s:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == '"':
                in_s = False
        elif c == '"':
            in_s = True
        elif c == open_c:
            depth += 1
        elif c == close_c:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise ValueError('unbalanced %s at %d' % (open_c, start))


def array_span(text, key, frm=0):
    """(start_of_'[', end_after_']') for "<key>": [ ... ]."""
    m = re.compile(r'"%s"\s*:\s*\[' % re.escape(key)).search(text, frm)
    if not m:
        return None
    lb = text.index('[', m.start())
    return lb, _walk(text, lb, '[', ']')


def object_spans(text, start, end):
    """Spans of the objects sitting at depth 1 inside text[start:end]."""
    out = []
    in_s = esc = False
    depth = 0
    i = start
    opened = None
    while i < end:
        c = text[i]
        if in_s:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == '"':
                in_s = False
        elif c == '"':
            in_s = True
        elif c == '{':
            if depth == 0:
                opened = i
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                out.append((opened, i + 1))
        i += 1
    return out


_VALUE = r'("%s"\s*:\s*)("(?:[^"\\]|\\.)*"|-?\d+(?:\.\d+)?|true|false|null)'


def set_scalar(obj, field, value):
    """Set a scalar field inside one object's text. Returns (text, changed)."""
    m = re.compile(_VALUE % re.escape(field), re.S).search(obj)
    if not m:
        return obj, False
    new = m.group(1) + json.dumps(value, ensure_ascii=False)
    if obj[m.start():m.end()] == new:
        return obj, False
    return obj[:m.start()] + new + obj[m.end():], True


def graph_nodes(html):
    out = []
    for s, e in blocks(html):
        try:
            g = json.loads(html[s:e])
        except Exception:
            continue
        seq = g.get('@graph') if isinstance(g, dict) and '@graph' in g else (
            [g] if isinstance(g, dict) else g)
        for n in seq or []:
            if isinstance(n, dict):
                out.append(n)
    return out


def page_node_id(root, slug):
    """The @id of the node that *is* the page `slug`, as that page defines it."""
    path = os.path.join(root, slug)
    if not os.path.exists(path):
        return None
    html = open(path, encoding='utf-8').read()
    want = 'https://blog.dugong.live/' + slug + '#'
    for n in graph_nodes(html):
        if n.get('@type') in ('WebPage', 'ProfilePage', 'CollectionPage'):
            nid = n.get('@id') or ''
            if nid.startswith(want):
                return nid
    return None


def article_node(root, slug):
    path = os.path.join(root, slug)
    if not os.path.exists(path):
        return None
    html = open(path, encoding='utf-8').read()
    want = 'https://blog.dugong.live/' + slug + '#article'
    for n in graph_nodes(html):
        if n.get('@id') == want:
            return n
    return None
